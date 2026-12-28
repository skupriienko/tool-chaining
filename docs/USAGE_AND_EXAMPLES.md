# Usage and Examples

## CLI Reference

- `tool-chain run "<query>" [--intent investigation|refactoring|docs_sync] [--backward 1] [--forward 2] [--signals]`
- `tool-chain inspect [--intent investigation|refactoring|docs_sync]`
- `tool-chain benchmark`

## Runnable Scripts

- `examples/01_quickstart.py`: Executes a refactoring thread and prints SYN-TEX signals.
- `examples/02_real_world_pipeline.py`: Builds a mesh, checks cycles, and inspects affinity-sorted branches.
- `examples/03_edge_cases_and_benchmark.py`: Benchmarks 2,000-node iterative DFS on Python vs Rust.
