# Architecture and Rationale

## Design Overview

`tool-chaining` separates graph-theoretic verification (`tool-chaining-rs`, `#![forbid(unsafe_code)]`) from Python `UniversalFilamentThread` and `ToolChainOrchestrator` execution.

## Key Engineering Decisions

1. **Iterative 3-Color DFS:** Python's default recursion limit (~1,000 frames) crashes recursive `dfs()` on deep tool chains. Both `tool-chaining-rs` and `rust_core.fallback` use an explicit stack `(node, edge_idx)` so graphs of depth `>= 1,500` execute safely.
2. **Descending Affinity Branch Ordering:** `UniversalToolMesh.get_branches()` sorts pendant branches by descending `affinity` so `SynTexFormatter` always surfaces the highest-priority auxiliary tools first.
3. **Mermaid & SYN-TEX Sanitization:** Both `sanitize_mermaid_label` and `_clean_token` strip or escape injection delimiters (CWE-79 / CWE-117).
