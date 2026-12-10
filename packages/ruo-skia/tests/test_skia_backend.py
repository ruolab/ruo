from __future__ import annotations

from ruo import Style
from ruo_skia import SkiaBackend


def test_skia_backend_builds_tree_and_measures() -> None:
    backend = SkiaBackend()
    root = backend.createInstance("View", {"style": Style(width=100, height=100)})
    text = backend.createInstance("Text", {"style": Style(fontSize=16)})
    hello = backend.createText("Hello")
    backend.appendChild(text, hello)
    backend.appendChild(root, text)

    assert root.kind == "View"
    assert text.kind == "Text"
    assert hello.kind == "#text"
    assert hello in text.children

    size = backend.measureText("Hello", Style(fontSize=16), 0)
    assert size.width > 0
    assert size.height > 0


def test_skia_backend_updates_text() -> None:
    backend = SkiaBackend()
    node = backend.createText("a")
    backend.updateText(node, "b")
    assert node.text == "b"
