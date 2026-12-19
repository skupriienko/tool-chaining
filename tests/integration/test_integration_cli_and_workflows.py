"""Integration tests for tool-chaining CLI and orchestrator workflows."""

from __future__ import annotations

import json
import subprocess  # nosec B404
import sys
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parents[2]


def _run_cli(args: list[str]) -> subprocess.CompletedProcess[str]:
    return subprocess.run(  # nosec B603
        [sys.executable, "-m", "tool_chaining.cli", *args],
        cwd=str(REPO_ROOT),
        capture_output=True,
        text=True,
        check=False,
    )


def test_cli_run_inspect_and_benchmark() -> None:
    p_run = _run_cli(
        [
            "run",
            "Audit module",
            "--intent",
            "refactoring",
            "--backward",
            "1",
            "--forward",
            "2",
        ]
    )
    assert p_run.returncode == 0
    data = json.loads(p_run.stdout)
    assert data["status"] == "SUCCESS"
    assert data["chain_length"] == 5

    p_inspect = _run_cli(["inspect", "--intent", "docs_sync"])
    assert p_inspect.returncode == 0
    assert "skill/ste-writer" in p_inspect.stdout

    p_bench = _run_cli(["benchmark"])
    assert p_bench.returncode == 0
    assert "PASS" in p_bench.stdout
