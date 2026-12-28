"""Deep-chain cycle detection benchmark (depth >= 1500) on Python vs Rust."""

from __future__ import annotations

import time

from tool_chaining.rust_core import (
    has_cycle_fallback,
    has_cycle_via_rust,
    is_rust_available,
)


def main() -> None:
    depth = 2000
    nodes = [f"n_{i}" for i in range(depth)]
    edges = [(f"n_{i}", f"n_{i + 1}") for i in range(depth - 1)]

    t0 = time.perf_counter()
    fb = has_cycle_fallback(nodes, edges)
    py_ms = (time.perf_counter() - t0) * 1000.0
    print(f"Python iterative DFS ({depth} nodes): has_cycle={fb} in {py_ms:.2f} ms")

    if is_rust_available():
        t1 = time.perf_counter()
        rs = has_cycle_via_rust(nodes, edges)
        rs_ms = (time.perf_counter() - t1) * 1000.0
        print(f"Rust worker DFS      ({depth} nodes): has_cycle={rs} in {rs_ms:.2f} ms")
    else:
        print("Rust worker DFS      : binary not built; using Python fallback")


if __name__ == "__main__":
    main()
