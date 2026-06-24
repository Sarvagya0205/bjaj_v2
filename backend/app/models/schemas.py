"""Pydantic models for request/response validation."""

from __future__ import annotations
from typing import Any
from pydantic import BaseModel, Field


class BFHLRequest(BaseModel):
    """POST /bfhl request body."""
    data: list[str] = Field(..., description="List of edge strings like 'A->B'")


class HierarchyItem(BaseModel):
    """A single hierarchy (tree or cyclic component)."""
    root: str
    tree: dict[str, Any]
    has_cycle: bool
    depth: int | None = None  # None when has_cycle is True


class Summary(BaseModel):
    """Aggregated summary of all hierarchies."""
    total_trees: int
    total_cycles: int
    largest_tree_root: str | None = None


class BFHLResponse(BaseModel):
    """POST /bfhl response body."""
    user_id: str
    email_id: str
    college_roll_number: str
    hierarchies: list[HierarchyItem]
    invalid_entries: list[str]
    duplicate_edges: list[str]
    summary: Summary
