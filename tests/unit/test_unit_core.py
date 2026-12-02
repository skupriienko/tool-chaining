"""Unit tests for tool_chaining mesh cycle detection, branch sorting, and Rust parity."""

from __future__ import annotations

from tool_chaining.mesh import UniversalToolMesh
from tool_chaining.models import NodeKind, UniversalNode
from tool_chaining.rust_core import (
    has_cycle_fallback,
    has_cycle_via_rust,
    is_rust_available,
    sanitize_mermaid_label_fallback,
)


def test_deep_chain_no_recursion_error() -> None:
    """Iterative 3-color DFS must handle chains of depth >= 1500 without RecursionError."""
    mesh = UniversalToolMesh()
    depth = 1600
    for i in range(depth):
        mesh.add_node(UniversalNode(f"n_{i}", NodeKind.SCRIPT, f"N{i}", "Step"))
    for i in range(depth - 1):
        mesh.add_edge(f"n_{i}", f"n_{i + 1}")

    assert mesh.has_cycle() is False
    mesh.add_edge(f"n_{depth - 1}", "n_0")
    assert mesh.has_cycle() is True


def test_get_branches_sorted_by_descending_affinity() -> None:
    mesh = UniversalToolMesh()
    mesh.add_edge("root", "low", relation="COMPLEMENTS", weight=0.2)
    mesh.add_edge("root", "high", relation="CRITIQUES", weight=0.95)
    mesh.add_edge("root", "mid", relation="PIPES_TO", weight=0.6)

    branches = mesh.get_branches("root")
    affinities = [b.affinity for b in branches]
    assert affinities == [0.95, 0.6, 0.2]
    assert [b.node_id for b in branches] == ["high", "mid", "low"]


def test_mermaid_sanitizer_and_rust_cycle_parity() -> None:
    assert "&lt;script&gt;" in sanitize_mermaid_label_fallback('<script>["x"]</script>')
    assert "&#91;" in sanitize_mermaid_label_fallback("[a]")

    nodes = ["a", "b", "c"]
    edges_acyclic = [("a", "b"), ("b", "c")]
    edges_cyclic = [("a", "b"), ("b", "c"), ("c", "a")]
    assert has_cycle_fallback(nodes, edges_acyclic) is False
    assert has_cycle_fallback(nodes, edges_cyclic) is True
    if is_rust_available():
        assert has_cycle_via_rust(nodes, edges_acyclic) is False
        assert has_cycle_via_rust(nodes, edges_cyclic) is True
