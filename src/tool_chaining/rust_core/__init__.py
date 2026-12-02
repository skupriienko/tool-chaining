"""Rust acceleration core with 1:1 pure-Python fallback for tool-chaining."""

from tool_chaining.rust_core.fallback import (
    has_cycle_fallback,
    sanitize_mermaid_label_fallback,
)
from tool_chaining.rust_core.worker import (
    has_cycle,
    has_cycle_via_rust,
    is_rust_available,
    sanitize_mermaid_label,
)

__all__ = [
    "has_cycle",
    "has_cycle_fallback",
    "has_cycle_via_rust",
    "is_rust_available",
    "sanitize_mermaid_label",
    "sanitize_mermaid_label_fallback",
]
