# tool-chaining Technical Specification

## 1. Purpose and Scope
`tool-chaining` coordinates multi-class agent workflows across 10 artifact classes (`Skills`, `Plugins`, `Scripts`, `Hooks`, `Docs`, `Files`, `Metadata`, `Environments`, `Packages`, `Tests`) along a single ordered execution thread with sliding-window SYN-TEX telemetry and iterative cycle protection.

## 2. Public Interfaces

### Python API (`tool_chaining`)
- `ToolChainOrchestrator`: Builds plans (`build_plan(intent)`) and executes ordered threads (`execute_thread(goal, plan=...)`).
- `UniversalToolMesh`: Dependency mesh with `get_branches()` returning auxiliary branches sorted by descending `affinity`, plus `to_mermaid()` with XSS/delimiter escaping.
- `UniversalFilamentThread`, `FilamentSlidingWindow`, `FilamentBranch`, `UniversalNode`, `SynTexFormatter`: Execution thread, sliding window (`backward`/`forward`), and CWE-117-sanitized SYN-TEX formatter.
- Enums: `BranchKind`, `NodeKind`, `NodeStatus`.

### CLI (`tool-chain`)
- `tool-chain run "<goal>" --intent <intent> [--backward N] [--forward N]`: Execute an end-to-end multi-class tool chain.
- `tool-chain inspect`: Inspect synthesized execution filament thread.
- `tool-chain benchmark`: Run high-throughput multi-class chaining benchmark.

## 3. Rust Core & Fallback (`tool-chaining-rs`)
- `rust/src/lib.rs` enforces `#![forbid(unsafe_code)]` with zero external crates.
- Implements iterative 3-color DFS using an explicit `(node, edge_idx)` stack so dependency chains of depth `>= 1,500` do not hit Python's recursion limit.
- Provides topological verification and Mermaid label sanitization (`sanitize_mermaid_label`), with a 1:1 pure-Python fallback in `tool_chaining.rust_core.fallback`.

## 4. Invariants
- Iterative cycle detection handles chains of depth `>= 1,500` without `RecursionError`.
- `to_mermaid()` and `SynTexFormatter` strip or escape HTML/delimiter injection characters (CWE-79 / CWE-117).
- Zero `unsafe` code in Rust sources.
