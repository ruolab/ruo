from __future__ import annotations

import pytest

from ruo import Root, Style, Text, View
from ruo.layout import Size
from ruo_skia import SkiaBackend


def test_render_png_fallback_returns_png() -> None:
    pytest.importorskip("cairo")
    backend = SkiaBackend()
    rootNode = backend.createInstance("View", {"style": Style(width=120, height=60)})
    root = Root(backend, rootNode, size=Size(120, 60))
    root.render(
        View(
            style=Style(width=120, height=60, backgroundColor="#111111", padding=8),
            children=[Text(children=["Hello"], style=Style(color="#FAFAFA", fontSize=16))],
        )
    )
    png = backend.renderPng(rootNode, 120, 60)
    assert png.startswith(b"\x89PNG\r\n\x1a\n")
