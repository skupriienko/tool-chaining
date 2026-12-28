# tool-chaining

[![Version](https://img.shields.io/badge/version-1.0.1-blue.svg)](https://github.com/skupriienko/tool-chaining/releases/tag/v1.0.1)
[![License: Apache-2.0](https://img.shields.io/badge/License-Apache_2.0-blue.svg)](LICENSE)
[![Python: 3.10+](https://img.shields.io/badge/Python-3.10%2B-blue.svg)](pyproject.toml)

**`tool-chaining`** coordinates all 10 artifact classes along an ordered filament thread with SYN-TEX sliding-window telemetry and a `#![forbid(unsafe_code)]` Rust cycle-detection core. It eliminates disconnected tool silos and prevents `RecursionError` on deep dependency graphs.

## The Problem

Multi-step agent workflows break when skills, scripts, hooks, docs, and test oracles run as disconnected silos or hit Python's ~1,000-frame recursion limit on deep dependency graphs.

```text
  10 artifact classes (skills, scripts, hooks, docs, oracles...)
        |
        +--> ToolChainOrchestrator + UniversalToolMesh
        |      |-- iterative 3-color cycle detection (tool-chaining-rs, depth >= 1,500)
        |      +-- SYN-TEX sliding-window telemetry (CWE-117 sanitized)
        |
        +--> XSS-safe Mermaid export + verified execution thread
```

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

## Installation

```bash
cargo build --release --manifest-path rust/Cargo.toml
pip install -e . --no-build-isolation --no-deps
```

## CLI & API

| Interface | Command / Method | Purpose |
| :--- | :--- | :--- |
| CLI Run | `tool-chain run "<task>" --intent <name> --backward 1 --forward 2` | Execute ordered filament thread with sliding-window telemetry |
| CLI Benchmark | `tool-chain benchmark` | Benchmark iterative 3-color cycle detection |
| Python API | `ToolChainOrchestrator.execute_thread()` | Run verified execution thread |
| Python API | `UniversalToolMesh.get_branches()` | Return auxiliary Quipu branches ordered by descending affinity |
| Mermaid Export | `to_mermaid()` | XSS-safe Mermaid graph export (`sanitize_mermaid_label`) |

## Benchmarks

- **Iterative 3-Color Cycle Detection:** Both `tool-chaining-rs` (`#![forbid(unsafe_code)]`) and `tool_chaining.rust_core.fallback` use an explicit `(node, edge_idx)` stack rather than recursive `dfs()`, handling dependency chains of depth `>= 1,500` without `RecursionError`.
- **Sanitization:** `sanitize_mermaid_label` and `_clean_token` strip or escape HTML and delimiter injection sequences (CWE-79 / CWE-117).
- Run `tool-chain benchmark` or `python examples/03_edge_cases_and_benchmark.py` for local timings.

## Competitive Comparison Matrix

| Capability | `tool-chaining` | `LangChain LCEL` | `LangGraph` | `PydanticAI` | `Gorilla` |
| :--- | :---: | :---: | :---: | :---: | :---: |
| Iterative 3-color cycle detection (depth `>= 1,500`) | Yes (Rust/Python) | No | Manual | No | No |
| Affinity-sorted Quipu branches | Yes | No | No | No | No |
| SYN-TEX sliding-window telemetry (CWE-117 safe) | Yes | No | No | No | No |
| XSS-safe Mermaid export (`sanitize_mermaid_label`) | Yes | Basic | Basic | No | No |
| Zero runtime Python dependencies (`dependencies = []`) | Yes | Heavy | Heavy | Moderate | Model stack |

## When NOT to Use

- **Distributed job scheduling:** `tool-chaining` is an in-process orchestration and dependency-mesh library, not a Celery/Temporal cluster scheduler.
- **Single-command scripts:** Direct subprocess calls are simpler when you do not need sliding-window telemetry or cycle guards.

## Docs & Verification

```bash
cargo test --manifest-path rust/Cargo.toml
pytest -q -W error
```

- [Architecture](docs/ARCHITECTURE.md)
- [Competitive Research](docs/COMPETITIVE_RESEARCH.md)
- [Spec](docs/spec.md)
- [Architecture & Rationale](docs/ARCHITECTURE_AND_RATIONALE.md)
- [Usage & Examples](docs/USAGE_AND_EXAMPLES.md)

Maintainer: Serhii Kupriienko (@skupriienko) — https://github.com/skupriienko · https://skupriienko.github.io/

## License

Licensed under the [Apache License 2.0](LICENSE). See [NOTICE](NOTICE) for attribution.
