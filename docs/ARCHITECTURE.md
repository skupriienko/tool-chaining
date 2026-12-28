# Architecture: tool-chaining

This document specifies the internal architecture, filament-thread orchestration model, iterative 3-color cycle detector, dual-plane Python/Rust parity contract, and AIAG-VDA FMEA for `tool-chaining` (`v1.0.3`).

---

## 1. Architectural Overview

`tool-chaining` is a **zero-runtime-dependency Python (`>=3.10`) meta-orchestrator** (`dependencies = []` in `pyproject.toml`) with an optional Pure Safe Rust worker (`tool-chaining-rs`, `#![forbid(unsafe_code)]`). It coordinates 10 artifact classes (skills, scripts, hooks, docs, test oracles, and sibling tools) along an ordered filament thread, attaching auxiliary Quipu branches sorted by descending affinity and emitting CWE-117-sanitized SYN-TEX sliding-window telemetry.

---

## 2. End-to-End Orchestration Pipeline

```text
  +----------------------------+     +----------------------------+
  | Task + Intent              | --> | ToolChainOrchestrator      |
  | (e.g. "refactoring")       |     | (src/tool_chaining/        |
  +----------------------------+     |  orchestrator.py)          |
                                     +----------------------------+
                                                  |
                                                  v
                                     +----------------------------+
                                     | UniversalToolMesh          |
                                     | (mesh.py + models.py)      |
                                     |  - 10 artifact classes     |
                                     |  - affinity-sorted branches|
                                     +----------------------------+
                                                  |
                          +-----------------------+-----------------------+
                          v                                               v
          +-------------------------------+               +-------------------------------+
          | tool-chaining-rs (--worker)   |               | rust_core/fallback.py         |
          | #![forbid(unsafe_code)]       |               | (1:1 pure-Python parity)      |
          | iterative 3-color DFS         |               | explicit (node, edge_idx)     |
          +-------------------------------+               +-------------------------------+
                          |                                               |
                          +-----------------------+-----------------------+
                                                  v
                                     +----------------------------+
                                     | filament.py                |
                                     |  - SYN-TEX telemetry       |
                                     |  - sanitize_mermaid_label  |
                                     |  - _clean_token (CWE-117)  |
                                     +----------------------------+
```

---

## 3. Core Module Responsibilities (`src/tool_chaining/`)

| Module | Key Symbols / Responsibility |
| :--- | :--- |
| `src/tool_chaining/orchestrator.py` | `ToolChainOrchestrator`, `build_plan()`, `execute_thread()`: coordinates ordered execution threads across intents and backward/forward sliding windows. |
| `src/tool_chaining/mesh.py` | `UniversalToolMesh`, `get_branches()`: manages the directed dependency graph across 10 artifact classes and returns affinity-ordered auxiliary Quipu branches. |
| `src/tool_chaining/models.py` | Typed dataclasses representing tool nodes, edges, execution plans, and filament telemetry records. |
| `src/tool_chaining/filament.py` | Sliding-window SYN-TEX telemetry formatting, `sanitize_mermaid_label()` (CWE-79 defense), and `_clean_token()` (CWE-117 log-injection defense). |
| `src/tool_chaining/cli.py` | `tool-chain` CLI entrypoint (`run`, `benchmark`) declared in `pyproject.toml`. |
| `src/tool_chaining/rust_core/fallback.py` | Pure-Python iterative 3-color cycle detection matching `tool-chaining-rs` bit-for-bit on deep chains (`>= 1,500` nodes). |

---

## 4. Iterative 3-Color Cycle Detection (RecursionError Immunity)

Python's default call-stack recursion limit (~1,000 frames) causes naive recursive DFS cycle detectors to crash with `RecursionError` on deep dependency graphs. Both `tool-chaining-rs` and `tool_chaining.rust_core.fallback` replace recursion with an explicit heap-allocated `(node, edge_idx)` stack using three vertex colors:

- **WHITE (`0`):** Unvisited node.
- **GRAY (`1`):** Active node currently on the explicit traversal stack; encountering a GRAY neighbor proves a directed cycle.
- **BLACK (`2`):** Completely explored node whose reachable subgraph is cycle-free.

This guarantees $O(V + E)$ time complexity and constant call-stack depth for chains of length `>= 1,500` (and beyond).

---

## 5. Security & Output Sanitization Invariants

1. **CWE-79 (XSS in Mermaid diagrams):** `sanitize_mermaid_label()` escapes or strips HTML/script sequences before emitting Mermaid graph nodes (`to_mermaid()`).
2. **CWE-117 (Log/telemetry injection):** `_clean_token()` removes newlines, control characters, and delimiter spoofing tokens from SYN-TEX sliding-window records.
3. **Zero `unsafe` native code:** `tool-chaining-rs` compiles under `#![forbid(unsafe_code)]` with zero external crates.
4. **Pure-Python fallback parity:** If `tool-chaining-rs` is not built, `rust_core/fallback.py` executes identical cycle-detection logic automatically.

---

## 6. AIAG-VDA Failure Mode & Effects Analysis (FMEA)

| Failure Mode | Potential Effect | Root Cause | Severity | Mitigation | Verification |
| :--- | :--- | :--- | :--- | :--- | :--- |
| Deep graph `RecursionError` | Orchestrator crash | Recursive DFS >1000 frames | High | Explicit `(node, edge_idx)` iterative stack | Stress test (`depth >= 1500`) |
| Silent circular dependency | Infinite execution loop | Unchecked cycle in mesh | Critical | 3-color DFS gate before thread run | Unit + property tests |
| Mermaid HTML/XSS injection | Stored XSS in rendered docs | Unescaped node label | High | `sanitize_mermaid_label()` (`CWE-79`) | Security unit tests |
| Telemetry log forging | Spoofed SYN-TEX signal | Newline/delimiter in token | Medium | `_clean_token()` (`CWE-117`) | Sanitization tests |
| Rust/Python parity drift | Divergent cycle verdict | Single-plane edit | High | Shared fixture suite across `rust_core/` | CI parity check |
| Missing Rust worker | Slightly slower cycle check | Release crate unbuilt | Low | Automatic fallback to `fallback.py` | Integration test |

---

## 7. Exit Codes & Integration

| Exit Code | Meaning | Action |
| :--- | :--- | :--- |
| `0` | Thread executed cleanly; graph acyclic; telemetry sanitized | Proceed with downstream step |
| `1` | Cycle detected or plan execution error | Break dependency cycle before retry |
| `2` | Invalid CLI argument or unknown intent | Fix invocation flags |

---

## 8. Related Documentation

- [README](../README.md) — overview, quickstart, CLI/API, and competitive matrix
- [Spec](spec.md) — normative specification
- [Architecture & Rationale](ARCHITECTURE_AND_RATIONALE.md) — design rationale
- [Usage & Examples](USAGE_AND_EXAMPLES.md) — walkthroughs
- [Competitive Research](COMPETITIVE_RESEARCH.md) — comparison vs LangChain LCEL, LangGraph, PydanticAI, and Gorilla
