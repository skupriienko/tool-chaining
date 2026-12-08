# tool-chaining

[![Version](https://img.shields.io/badge/version-1.0.1-blue.svg)](https://github.com/skupriienko/tool-chaining/releases/tag/v1.0.1)
[![License: Apache-2.0](https://img.shields.io/badge/License-Apache_2.0-blue.svg)](LICENSE)
[![Python: 3.10+](https://img.shields.io/badge/Python-3.10%2B-blue.svg)](pyproject.toml)

Multi-step agent workflows break when skills, scripts, hooks, docs, and test oracles run as disconnected silos or hit `RecursionError` on deep dependency graphs. `tool-chaining` coordinates all 10 artifact classes along an ordered filament thread with SYN-TEX sliding-window telemetry and a `#![forbid(unsafe_code)]` Rust cycle-detection core.

## Quickstart

```bash
cargo build --release --manifest-path rust/Cargo.toml
pip install -e . --no-build-isolation --no-deps
tool-chain run "Refactor auth layer" --intent refactoring --backward 1 --forward 2
tool-chain benchmark
```

```python
from tool_chaining import ToolChainOrchestrator

orch = ToolChainOrchestrator()
res = orch.execute_thread("Audit module", plan=orch.build_plan("refactoring"))
print(res["status"], res["chain_length"])
```

Runnable examples in `examples/`:

```bash
python examples/01_quickstart.py
python examples/02_real_world_pipeline.py
python examples/03_edge_cases_and_benchmark.py
```

## Core Capabilities

- **Iterative 3-Color Cycle Detection:** Handles dependency chains of depth `>= 1,500` without `RecursionError` via `tool-chaining-rs` or the iterative Python fallback.
- **Affinity-Sorted Quipu Branches:** `UniversalToolMesh.get_branches()` returns auxiliary branches ordered by descending affinity.
- **SYN-TEX Sliding-Window Telemetry:** Emits compact past/current/future execution signals with CWE-117 delimiter sanitization.
- **XSS-Safe Mermaid Export:** Escapes HTML and bracket delimiters in `to_mermaid()`.

## Technical Architecture & Specialist Reference

- **Spec & Architecture:** See [docs/spec.md](docs/spec.md) and [docs/ARCHITECTURE_AND_RATIONALE.md](docs/ARCHITECTURE_AND_RATIONALE.md).
- **Iterative 3-Color DFS:** Both `tool-chaining-rs` (`#![forbid(unsafe_code)]`) and `tool_chaining.rust_core.fallback` use an explicit `(node, edge_idx)` stack rather than recursive `dfs()`, avoiding Python's ~1,000-frame recursion limit.
- **Sanitization:** `sanitize_mermaid_label` and `_clean_token` strip or escape HTML and delimiter injection sequences (CWE-79 / CWE-117).

## Testing & Verification

```bash
cargo test --manifest-path rust/Cargo.toml
pytest -q -W error
```

See [docs/USAGE_AND_EXAMPLES.md](docs/USAGE_AND_EXAMPLES.md) for additional CLI and API examples.

## When NOT to Use

- **Distributed job scheduling:** `tool-chaining` is an in-process orchestration and dependency-mesh library, not a Celery/Temporal cluster scheduler.
- **Single-command scripts:** Direct subprocess calls are simpler when you do not need sliding-window telemetry or cycle guards.

## Maintainer

Serhii Kupriienko (@skupriienko) — https://github.com/skupriienko · https://skupriienko.github.io/

## License

Licensed under the [Apache License 2.0](LICENSE). See [NOTICE](NOTICE) for attribution.
