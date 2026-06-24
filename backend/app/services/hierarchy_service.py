"""
Hierarchy Service — core graph processing logic.

Handles validation, deduplication, multi-parent resolution,
graph construction, cycle detection, tree building, and summary generation.
"""

from __future__ import annotations

import re
from collections import defaultdict
from typing import Any

# Regex: single uppercase letter -> single uppercase letter
_EDGE_RE = re.compile(r"^([A-Z])->([A-Z])$")


# ──────────────────────────── Validation ────────────────────────────


def validate_edge(raw: str) -> tuple[str, str] | None:
    """Return (parent, child) if *raw* is a valid edge, else None."""
    trimmed = raw.strip()
    m = _EDGE_RE.match(trimmed)
    if m is None:
        return None
    parent, child = m.group(1), m.group(2)
    # Self-loops are invalid
    if parent == child:
        return None
    return parent, child


def partition_edges(
    data: list[str],
) -> tuple[list[tuple[str, str]], list[str], list[str]]:
    """
    Split raw input into valid edges, invalid entries, and duplicate edges.

    Returns:
        valid_edges  – unique edges in order of first appearance
        invalid_entries – original strings that failed validation
        duplicate_edges – edge strings that appeared more than once (listed once)
    """
    valid_edges: list[tuple[str, str]] = []
    invalid_entries: list[str] = []
    duplicate_edges: list[str] = []
    seen: set[tuple[str, str]] = set()

    for raw in data:
        parsed = validate_edge(raw)
        if parsed is None:
            invalid_entries.append(raw.strip() if raw.strip() else raw)
            continue
        if parsed in seen:
            edge_str = f"{parsed[0]}->{parsed[1]}"
            if edge_str not in duplicate_edges:
                duplicate_edges.append(edge_str)
            continue
        seen.add(parsed)
        valid_edges.append(parsed)

    return valid_edges, invalid_entries, duplicate_edges


# ──────────────────────── Multi-Parent Resolution ───────────────────


def resolve_multi_parent(
    edges: list[tuple[str, str]],
) -> list[tuple[str, str]]:
    """
    Enforce single-parent rule: first parent wins.

    Discarded edges are silently dropped (not invalid, not duplicate).
    """
    child_assigned: dict[str, str] = {}
    kept: list[tuple[str, str]] = []
    for parent, child in edges:
        if child in child_assigned:
            # Already has a parent — discard silently
            continue
        child_assigned[child] = parent
        kept.append((parent, child))
    return kept


# ──────────────────────── Graph Construction ────────────────────────


def build_adjacency(
    edges: list[tuple[str, str]],
) -> tuple[dict[str, list[str]], set[str]]:
    """Return adjacency list and the full set of nodes."""
    adj: dict[str, list[str]] = defaultdict(list)
    nodes: set[str] = set()
    for parent, child in edges:
        adj[parent].append(child)
        nodes.add(parent)
        nodes.add(child)
    return dict(adj), nodes


# ──────────────────────── Connected Components ──────────────────────


def find_components(
    adj: dict[str, list[str]], nodes: set[str]
) -> list[set[str]]:
    """Find weakly-connected components via undirected BFS."""
    undirected: dict[str, set[str]] = defaultdict(set)
    for parent, children in adj.items():
        for child in children:
            undirected[parent].add(child)
            undirected[child].add(parent)

    visited: set[str] = set()
    components: list[set[str]] = []

    for node in sorted(nodes):
        if node in visited:
            continue
        comp: set[str] = set()
        stack = [node]
        while stack:
            n = stack.pop()
            if n in visited:
                continue
            visited.add(n)
            comp.add(n)
            for neighbor in undirected.get(n, set()):
                if neighbor not in visited:
                    stack.append(neighbor)
        components.append(comp)

    return components


# ──────────────────────── Cycle Detection (DFS) ─────────────────────


def has_cycle_dfs(adj: dict[str, list[str]], component: set[str]) -> bool:
    """Detect cycle in a directed subgraph using DFS recursion stack."""
    WHITE, GRAY, BLACK = 0, 1, 2
    color: dict[str, int] = {n: WHITE for n in component}

    def dfs(node: str) -> bool:
        color[node] = GRAY
        for child in adj.get(node, []):
            if child not in component:
                continue
            if color[child] == GRAY:
                return True
            if color[child] == WHITE and dfs(child):
                return True
        color[node] = BLACK
        return False

    for node in sorted(component):
        if color[node] == WHITE:
            if dfs(node):
                return True
    return False


# ─────────────────────────── Root Finding ───────────────────────────


def find_root(
    adj: dict[str, list[str]], component: set[str], is_cycle: bool
) -> str:
    """
    Root = node that never appears as a child within the component.
    For pure cycles (no such node), pick lexicographically smallest.
    """
    children_set: set[str] = set()
    for parent in component:
        for child in adj.get(parent, []):
            if child in component:
                children_set.add(child)

    roots = sorted(component - children_set)
    if roots:
        return roots[0]
    # Pure cycle — lexicographically smallest
    return min(component)


# ──────────────────────────── Tree Building ─────────────────────────


def build_tree(adj: dict[str, list[str]], root: str) -> dict[str, Any]:
    """Recursively build nested dict tree from *root*."""
    children = adj.get(root, [])
    subtree: dict[str, Any] = {}
    for child in sorted(children):
        subtree[child] = build_tree(adj, child)
    return subtree


def compute_depth(tree: dict[str, Any]) -> int:
    """Depth = number of nodes in the longest root-to-leaf path (root counts as 1)."""
    if not tree:
        return 1
    return 1 + max(compute_depth(sub) for sub in tree.values())


# ──────────────────────────── Orchestrator ──────────────────────────


def process_hierarchy(data: list[str]) -> dict[str, Any]:
    """
    Full pipeline: validate → deduplicate → resolve multi-parent →
    build graph → detect cycles → build trees → summarise.
    """
    valid_edges, invalid_entries, duplicate_edges = partition_edges(data)
    resolved_edges = resolve_multi_parent(valid_edges)
    adj, nodes = build_adjacency(resolved_edges)

    if not nodes:
        return {
            "hierarchies": [],
            "invalid_entries": invalid_entries,
            "duplicate_edges": duplicate_edges,
            "summary": {
                "total_trees": 0,
                "total_cycles": 0,
                "largest_tree_root": None,
            },
        }

    components = find_components(adj, nodes)

    hierarchies: list[dict[str, Any]] = []
    tree_depths: list[tuple[int, str]] = []  # (depth, root) for non-cyclic trees
    total_trees = 0
    total_cycles = 0

    for comp in components:
        is_cycle = has_cycle_dfs(adj, comp)
        root = find_root(adj, comp, is_cycle)

        if is_cycle:
            total_cycles += 1
            hierarchies.append({
                "root": root,
                "tree": {},
                "has_cycle": True,
                "depth": None,
            })
        else:
            total_trees += 1
            tree = build_tree(adj, root)
            depth = compute_depth(tree)
            hierarchies.append({
                "root": root,
                "tree": {root: tree},
                "has_cycle": False,
                "depth": depth,
            })
            tree_depths.append((depth, root))

    # Determine largest tree root (max depth, then lexicographically smallest)
    largest_tree_root: str | None = None
    if tree_depths:
        tree_depths.sort(key=lambda x: (-x[0], x[1]))
        largest_tree_root = tree_depths[0][1]

    return {
        "hierarchies": hierarchies,
        "invalid_entries": invalid_entries,
        "duplicate_edges": duplicate_edges,
        "summary": {
            "total_trees": total_trees,
            "total_cycles": total_cycles,
            "largest_tree_root": largest_tree_root,
        },
    }
