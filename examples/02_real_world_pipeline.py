"""Real-world dependency mesh with affinity-sorted Quipu branches and cycle guard."""

from __future__ import annotations

from tool_chaining import (
    NodeKind,
    ToolChainOrchestrator,
    UniversalNode,
    UniversalToolMesh,
)


def main() -> None:
    mesh = UniversalToolMesh()
    nodes = [
        UniversalNode("doc/spec", NodeKind.DOC, "Spec", "Task spec"),
        UniversalNode("skill/scan", NodeKind.SKILL, "Scanner", "Static scan"),
        UniversalNode("oracle/pytest", NodeKind.TEST_ORACLE, "Pytest", "Test gate"),
    ]
    for node in nodes:
        mesh.add_node(node)
    mesh.add_edge("doc/spec", "skill/scan", relation="PIPES_TO", weight=0.9)
    mesh.add_edge("skill/scan", "oracle/pytest", relation="CRITIQUES", weight=1.0)
    mesh.add_edge("skill/scan", "doc/spec", relation="COMPLEMENTS", weight=0.3)

    print("Has cycle:", mesh.has_cycle())
    print(
        "Sorted branches from skill/scan:",
        [b.to_dict() for b in mesh.get_branches("skill/scan")],
    )

    orch = ToolChainOrchestrator(mesh=mesh)
    res = orch.execute_thread("Verify mesh", plan=nodes)
    print("Thread status:", res["status"])


if __name__ == "__main__":
    main()
