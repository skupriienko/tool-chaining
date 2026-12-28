"""Atheris-backed fuzz harness and 300+ adversarial byte inputs for tool-chaining."""

from __future__ import annotations

import os
import sys

import pytest

atheris = pytest.importorskip("atheris")

from tool_chaining.rust_core import (
    is_rust_available,
    sanitize_mermaid_label,
    sanitize_mermaid_label_fallback,
)


def _fuzz_one(data: bytes) -> None:
    fdp = atheris.FuzzedDataProvider(data)
    raw = fdp.ConsumeUnicodeNoSurrogates(256)
    fb = sanitize_mermaid_label_fallback(raw)
    assert "<" not in fb and "[" not in fb and "]" not in fb
    if is_rust_available():
        rs = sanitize_mermaid_label(raw)
        assert "<" not in rs and "[" not in rs and "]" not in rs


def _generate_adversarial_corpus() -> list[bytes]:
    seeds = [
        b"",
        b'<script>alert("xss")</script>',
        b"[[[injected]]]",
        b"\x00\xff\xfe\xfd",
    ]
    corpus: list[bytes] = list(seeds)
    for i in range(300):
        payload = bytes([(i * 47 + j * 23) % 256 for j in range((i % 64) + 1)])
        corpus.append(payload)
    return corpus


def test_adversarial_byte_corpus() -> None:
    corpus = _generate_adversarial_corpus()
    assert len(corpus) >= 300
    for sample in corpus:
        _fuzz_one(sample)


@pytest.mark.fuzz_long
def test_atheris_long_fuzz() -> None:
    if os.environ.get("RUN_ATHERIS_LONG") != "1":
        pytest.skip("Set RUN_ATHERIS_LONG=1 to run continuous Atheris fuzzing")
    atheris.Setup(sys.argv[:1], _fuzz_one)
    atheris.Fuzz()
