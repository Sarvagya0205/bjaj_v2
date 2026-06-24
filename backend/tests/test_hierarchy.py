"""Comprehensive tests for the hierarchy service."""

import pytest
from app.services.hierarchy_service import (
    validate_edge,
    partition_edges,
    resolve_multi_parent,
    build_adjacency,
    find_components,
    has_cycle_dfs,
    find_root,
    build_tree,
    compute_depth,
    process_hierarchy,
)


# ═══════════════════════════ Validation ═══════════════════════════


class TestValidation:
    """Tests for edge validation."""

    def test_valid_edges(self):
        assert validate_edge("A->B") == ("A", "B")
        assert validate_edge("X->Y") == ("X", "Y")
        assert validate_edge("Z->A") == ("Z", "A")

    def test_whitespace_trimming(self):
        assert validate_edge("  A->B  ") == ("A", "B")
        assert validate_edge("\tA->B\n") == ("A", "B")

    def test_invalid_hello(self):
        assert validate_edge("hello") is None

    def test_invalid_numbers(self):
        assert validate_edge("1->2") is None

    def test_invalid_multi_char(self):
        assert validate_edge("AB->C") is None

    def test_invalid_wrong_separator(self):
        assert validate_edge("A-B") is None

    def test_invalid_missing_child(self):
        assert validate_edge("A->") is None

    def test_self_loop(self):
        assert validate_edge("A->A") is None

    def test_empty_string(self):
        assert validate_edge("") is None

    def test_lowercase(self):
        assert validate_edge("a->b") is None


# ═══════════════════════════ Duplicates ═══════════════════════════


class TestDuplicateEdges:
    """Tests for duplicate edge detection."""

    def test_simple_duplicate(self):
        _, _, dups = partition_edges(["A->B", "A->B"])
        assert dups == ["A->B"]

    def test_triple_duplicate(self):
        _, _, dups = partition_edges(["A->B", "A->B", "A->B"])
        assert dups == ["A->B"]

    def test_no_duplicates(self):
        _, _, dups = partition_edges(["A->B", "A->C"])
        assert dups == []

    def test_multiple_different_duplicates(self):
        _, _, dups = partition_edges(["A->B", "C->D", "A->B", "C->D"])
        assert "A->B" in dups
        assert "C->D" in dups
        assert len(dups) == 2

    def test_first_occurrence_kept(self):
        valid, _, _ = partition_edges(["A->B", "A->B", "A->B"])
        assert valid == [("A", "B")]


# ═══════════════════════════ Multi-Parent ═══════════════════════════


class TestMultiParent:
    """Tests for multi-parent resolution."""

    def test_first_parent_wins(self):
        edges = [("A", "D"), ("B", "D")]
        result = resolve_multi_parent(edges)
        assert ("A", "D") in result
        assert ("B", "D") not in result

    def test_no_conflict(self):
        edges = [("A", "B"), ("A", "C")]
        result = resolve_multi_parent(edges)
        assert len(result) == 2

    def test_multiple_conflicts(self):
        edges = [("A", "D"), ("B", "D"), ("C", "D")]
        result = resolve_multi_parent(edges)
        assert result == [("A", "D")]


# ═══════════════════════════ Graph ═══════════════════════════


class TestGraphConstruction:
    """Tests for adjacency list and component finding."""

    def test_build_adjacency(self):
        edges = [("A", "B"), ("A", "C"), ("B", "D")]
        adj, nodes = build_adjacency(edges)
        assert set(nodes) == {"A", "B", "C", "D"}
        assert adj["A"] == ["B", "C"]
        assert adj["B"] == ["D"]

    def test_two_components(self):
        edges = [("A", "B"), ("C", "D")]
        adj, nodes = build_adjacency(edges)
        comps = find_components(adj, nodes)
        assert len(comps) == 2


# ═══════════════════════════ Cycles ═══════════════════════════


class TestCycleDetection:
    """Tests for DFS cycle detection."""

    def test_no_cycle(self):
        adj = {"A": ["B"], "B": ["C"]}
        assert has_cycle_dfs(adj, {"A", "B", "C"}) is False

    def test_simple_cycle(self):
        adj = {"A": ["B"], "B": ["C"], "C": ["A"]}
        assert has_cycle_dfs(adj, {"A", "B", "C"}) is True

    def test_self_loop_already_filtered(self):
        # Self-loops are caught at validation; but if one slipped through:
        adj = {"A": ["A"]}
        assert has_cycle_dfs(adj, {"A"}) is True

    def test_two_node_cycle(self):
        adj = {"A": ["B"], "B": ["A"]}
        assert has_cycle_dfs(adj, {"A", "B"}) is True


# ═══════════════════════════ Root Finding ═══════════════════════════


class TestRootFinding:
    """Tests for root identification."""

    def test_simple_root(self):
        adj = {"A": ["B", "C"]}
        root = find_root(adj, {"A", "B", "C"}, is_cycle=False)
        assert root == "A"

    def test_pure_cycle_lexicographic(self):
        adj = {"C": ["A"], "A": ["B"], "B": ["C"]}
        root = find_root(adj, {"A", "B", "C"}, is_cycle=True)
        assert root == "A"


# ═══════════════════════════ Tree Building ═══════════════════════════


class TestTreeBuilding:
    """Tests for nested tree construction and depth calculation."""

    def test_basic_tree(self):
        adj = {"A": ["B", "C"], "B": ["D"]}
        tree = build_tree(adj, "A")
        expected = {"B": {"D": {}}, "C": {}}
        assert tree == expected

    def test_single_node(self):
        adj: dict = {}
        tree = build_tree(adj, "A")
        assert tree == {}

    def test_depth_linear(self):
        # A -> B -> C  → depth = 3
        tree = {"B": {"C": {}}}
        assert compute_depth(tree) == 3

    def test_depth_four(self):
        # A -> B -> C -> D  → depth = 4
        tree = {"B": {"C": {"D": {}}}}
        assert compute_depth(tree) == 4

    def test_depth_single_root(self):
        assert compute_depth({}) == 1


# ═══════════════════════════ Full Pipeline ═══════════════════════════


class TestProcessHierarchy:
    """Integration tests for the full pipeline."""

    def test_basic_example(self):
        data = ["A->B", "A->C", "B->D"]
        result = process_hierarchy(data)

        assert result["invalid_entries"] == []
        assert result["duplicate_edges"] == []
        assert len(result["hierarchies"]) == 1

        h = result["hierarchies"][0]
        assert h["root"] == "A"
        assert h["has_cycle"] is False
        assert h["depth"] == 3
        assert h["tree"] == {"A": {"B": {"D": {}}, "C": {}}}

    def test_with_invalid_entries(self):
        data = ["A->B", "hello", "1->2", "A->A"]
        result = process_hierarchy(data)
        assert set(result["invalid_entries"]) == {"hello", "1->2", "A->A"}

    def test_with_duplicates(self):
        data = ["A->B", "A->B", "A->B"]
        result = process_hierarchy(data)
        assert result["duplicate_edges"] == ["A->B"]
        assert len(result["hierarchies"]) == 1

    def test_multi_parent(self):
        data = ["A->D", "B->D"]
        result = process_hierarchy(data)
        # A->D kept, B->D discarded silently (B has no other edges)
        hierarchies = result["hierarchies"]
        assert len(hierarchies) == 1
        assert hierarchies[0]["root"] == "A"
        assert hierarchies[0]["tree"] == {"A": {"D": {}}}

    def test_multiple_trees(self):
        data = ["A->B", "C->D"]
        result = process_hierarchy(data)
        assert result["summary"]["total_trees"] == 2
        assert result["summary"]["total_cycles"] == 0

    def test_cycle_detection(self):
        data = ["A->B", "B->C", "C->A"]
        result = process_hierarchy(data)
        assert result["summary"]["total_cycles"] == 1
        h = result["hierarchies"][0]
        assert h["has_cycle"] is True
        assert h["depth"] is None
        assert h["tree"] == {}

    def test_summary_largest_tree(self):
        data = ["A->B", "B->C", "D->E"]
        result = process_hierarchy(data)
        # Tree A has depth 3, tree D has depth 2
        assert result["summary"]["largest_tree_root"] == "A"

    def test_summary_tie_breaking(self):
        # Two trees of equal depth → lexicographically smallest root wins
        data = ["B->C", "A->D"]
        result = process_hierarchy(data)
        # Both have depth 2
        assert result["summary"]["largest_tree_root"] == "A"

    def test_empty_input(self):
        result = process_hierarchy([])
        assert result["hierarchies"] == []
        assert result["summary"]["total_trees"] == 0
        assert result["summary"]["total_cycles"] == 0
        assert result["summary"]["largest_tree_root"] is None

    def test_all_invalid(self):
        data = ["hello", "world", "123"]
        result = process_hierarchy(data)
        assert len(result["invalid_entries"]) == 3
        assert result["hierarchies"] == []

    def test_forest_with_cycle_and_tree(self):
        data = ["A->B", "B->C", "D->E", "E->F", "F->D"]
        result = process_hierarchy(data)
        assert result["summary"]["total_trees"] == 1
        assert result["summary"]["total_cycles"] == 1
        assert result["summary"]["largest_tree_root"] == "A"

    def test_whitespace_handling(self):
        data = ["  A->B  ", " A->C ", "  B->D  "]
        result = process_hierarchy(data)
        assert result["invalid_entries"] == []
        assert len(result["hierarchies"]) == 1


# ═══════════════════════════ API Endpoint ═══════════════════════════


class TestAPIEndpoint:
    """Tests for the FastAPI endpoint via TestClient."""

    @pytest.fixture(autouse=True)
    def _client(self):
        from fastapi.testclient import TestClient
        from app.main import app
        self.client = TestClient(app)

    def test_post_bfhl_success(self):
        resp = self.client.post("/bfhl", json={"data": ["A->B", "A->C", "B->D"]})
        assert resp.status_code == 200
        body = resp.json()
        assert "user_id" in body
        assert "hierarchies" in body
        assert "summary" in body

    def test_post_bfhl_empty(self):
        resp = self.client.post("/bfhl", json={"data": []})
        assert resp.status_code == 200

    def test_post_bfhl_invalid_body(self):
        resp = self.client.post("/bfhl", json={})
        assert resp.status_code == 422

    def test_health(self):
        resp = self.client.get("/")
        assert resp.status_code == 200
        assert resp.json()["status"] == "ok"
