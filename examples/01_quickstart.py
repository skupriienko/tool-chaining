"""Quickstart example: execute a multi-class tool chain with SYN-TEX telemetry."""

from __future__ import annotations

from tool_chaining import ToolChainOrchestrator


def main() -> None:
    orch = ToolChainOrchestrator()
    plan = orch.build_plan(intent="refactoring")
    result = orch.execute_thread(
        query="Refactor authentication handler",
        plan=plan,
        backward_levels=1,
        forward_levels=2,
    )
    print(f"Status: {result['status']} | Steps: {result['chain_length']}")
    for sig in result["filament_telemetry"]:
        print(" ", sig)


if __name__ == "__main__":
    main()
