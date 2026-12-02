"""Pure-Python 1:1 fallback for the tool-chaining Rust core."""

from __future__ import annotations

import html


def has_cycle_fallback(nodes: list[str], edges: list[tuple[str, str]]) -> bool:
    """Iterative 3-color DFS cycle detection (safe for arbitrary graph depth)."""
    adj: dict[str, list[str]] = {nid: [] for nid in nodes}
    for src, dst in edges:
        if src in adj:
            adj[src].append(dst)

    # 0 = unvisited, 1 = visiting, 2 = visited
    color: dict[str, int] = {}
    stack: list[tuple[str, int]] = []

    for start in nodes:
        if color.get(start, 0) != 0:
            continue
        color[start] = 1
        stack.append((start, 0))
        while stack:
            u, edge_idx = stack.pop()
            neighbors = adj.get(u, [])
            if edge_idx < len(neighbors):
                stack.append((u, edge_idx + 1))
                v = neighbors[edge_idx]
                v_color = color.get(v, 0)
                if v_color == 1:
                    return True
                if v_color == 0:
                    color[v] = 1
                    stack.append((v, 0))
            else:
                color[u] = 2
    return False


def sanitize_mermaid_label_fallback(raw: str) -> str:
    """Escape HTML and Mermaid bracket delimiters."""
    return html.escape(raw, quote=True).replace("[", "&#91;").replace("]", "&#93;")
