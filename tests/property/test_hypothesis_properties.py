"""Property-based tests and stateful verification for tool-chaining."""

from __future__ import annotations

from hypothesis import given, settings
from hypothesis import strategies as st
from hypothesis.stateful import RuleBasedStateMachine, rule

from tool_chaining.mesh import UniversalToolMesh
from tool_chaining.models import NodeKind, UniversalNode
from tool_chaining.rust_core import (
    has_cycle_fallback,
    has_cycle_via_rust,
    is_rust_available,
)


@given(
    n=st.integers(min_value=2, max_value=20),
    edges=st.lists(
        st.tuples(
            st.integers(min_value=0, max_value=19),
            st.integers(min_value=0, max_value=19),
        ),
        max_size=30,
    ),
)
@settings(max_examples=50)
def test_rust_and_python_cycle_parity(n: int, edges: list[tuple[int, int]]) -> None:
    nodes = [f"n_{i}" for i in range(n)]
    epairs = [(f"n_{u % n}", f"n_{v % n}") for u, v in edges]
    fb = has_cycle_fallback(nodes, epairs)
    if is_rust_available():
        rs = has_cycle_via_rust(nodes, epairs)
        assert rs == fb


class MeshDagStateMachine(RuleBasedStateMachine):
    """Stateful model verifying forward-only DAG edges remain acyclic."""

    def __init__(self) -> None:
        super().__init__()
        self.mesh = UniversalToolMesh()
        self.count = 0

    @rule()
    def add_node_and_forward_edge(self) -> None:
        nid = f"step_{self.count}"
        self.mesh.add_node(UniversalNode(nid, NodeKind.SCRIPT, nid, "Step"))
        if self.count > 0:
            self.mesh.add_edge(f"step_{self.count - 1}", nid, weight=1.0)
        self.count += 1
        assert self.mesh.has_cycle() is False


TestMeshDagStateful = MeshDagStateMachine.TestCase
