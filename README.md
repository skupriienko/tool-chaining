# tool-chaining

Multi-step agent workflows break when skills, scripts, hooks, docs, and test oracles run as disconnected silos or hit recursion limits on deep dependency graphs. `tool-chaining` coordinates all 10 artifact classes along an ordered execution thread with SYN-TEX telemetry and a pure safe Rust cycle-detection core.

[![License: Apache-2.0](https://img.shields.io/badge/License-Apache_2.0-blue.svg)](LICENSE)
[![Python: 3.10+](https://img.shields.io/badge/Python-3.10%2B-blue.svg)](pyproject.toml)

---

## Quickstart

```bash
cargo build --release --manifest-path rust/Cargo.toml
pip install -e ".[dev]"
tool-chain run "Refactor auth layer" --intent refactoring --backward 1 --forward 2
tool-chain benchmark
```

```python
from tool_chaining import ToolChainOrchestrator

orch = ToolChainOrchestrator()
res = orch.execute_thread("Audit module", plan=orch.build_plan("refactoring"))
print(res["status"], res["chain_length"])
```

---

## Core Capabilities

- **Iterative 3-Color Cycle Detection:** Handles dependency chains of depth `>= 1,500` without `RecursionError` via `tool-chaining-rs` or the iterative Python fallback.
- **Affinity-Sorted Quipu Branches:** `UniversalToolMesh.get_branches()` returns auxiliary branches ordered by descending affinity.
- **SYN-TEX Sliding-Window Telemetry:** Emits compact past/current/future execution signals with CWE-117 delimiter sanitization.
- **XSS-Safe Mermaid Export:** Escapes HTML and bracket delimiters in `to_mermaid()`.

---

## When NOT to Use

- **Distributed job scheduling:** `tool-chaining` is an in-process orchestration and dependency-mesh library, not a Celery/Temporal cluster scheduler.
- **Single-command scripts:** Direct subprocess calls are simpler when you do not need sliding-window telemetry or cycle guards.

---

## Testing & Verification

```bash
cargo test --manifest-path rust/Cargo.toml
pytest -q -W error
```

See [docs/ARCHITECTURE_AND_RATIONALE.md](docs/ARCHITECTURE_AND_RATIONALE.md) and [docs/USAGE_AND_EXAMPLES.md](docs/USAGE_AND_EXAMPLES.md) for details.

## License

Licensed under the [Apache License 2.0](LICENSE). See [NOTICE](NOTICE) for attribution.
