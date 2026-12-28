"""Mutation-readiness tests targeting mesh weight bounds and branch sorting."""

from __future__ import annotations

import pytest

from tool_chaining.mesh import UniversalToolMesh
from tool_chaining.models import NodeKind, UniversalNode


def test_edge_weight_bounds() -> None:
    mesh = UniversalToolMesh()
    mesh.add_node(UniversalNode("a", NodeKind.SKILL, "A", "A"))
    mesh.add_node(UniversalNode("b", NodeKind.SKILL, "B", "B"))
    mesh.add_edge("a", "b", weight=0.0)
    mesh.add_edge("a", "b", weight=100.0)
    with pytest.raises(ValueError):
        mesh.add_edge("a", "b", weight=-0.1)
    with pytest.raises(ValueError):
        mesh.add_edge("a", "b", weight=100.1)


def test_get_branches_descending_and_summary() -> None:
    mesh = UniversalToolMesh()
    mesh.add_node(UniversalNode("a", NodeKind.SKILL, "A", "A"))
    mesh.add_node(UniversalNode("b", NodeKind.HOOK, "B", "B"))
    mesh.add_edge("a", "b", relation="COMPLEMENTS", weight=0.4)
    mesh.add_edge("a", "b", relation="CRITIQUES", weight=0.9)
    branches = mesh.get_branches("a")
    assert [b.affinity for b in branches] == [0.9, 0.4]
    summary = mesh.summary()
    assert summary["total_nodes"] == 2
    assert summary["total_edges"] == 2
