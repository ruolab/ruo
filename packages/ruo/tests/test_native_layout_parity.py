"""Parity between the native (Rust) layout core and the Python engine.

The native core is an optimization: it must produce exactly the same frames
as the Python engine on the same tree, and it must fall back to Python (never
diverge silently) when it does not cover a style. This test runs both engines
on one tree and compares every frame, which validates the embedded target in
runtime instead of only compiling it.

Run with:

    uv run pytest packages/ruo/tests/test_native_layout_parity.py

The native module is an optional build (``cd packages/ruo-native && cargo
build``): the test skips when ``ruo_native`` is not importable.
"""

from __future__ import annotations

import math
from collections.abc import Callable

import pytest

from ruo.layout import Box, Frame, Size, layout
from ruo.style import Percent, Style

pytest.importorskip("ruo_native")

import ruo.layout as L

if L._native is None:
    pytest.skip("the native layout core is not loaded", allow_module_level=True)


VIEWPORT = Size(400, 300)


def _measure(text: str, style: Style, maxWidth: float) -> Size:
    """Deterministic text measurement: 10 px per char, 20 px per line."""
    width = len(text) * 10.0
    if maxWidth > 0:
        width = min(width, maxWidth)
        lines = max(1, math.ceil(len(text) * 10.0 / maxWidth))
    else:
        lines = 1
    return Size(width, lines * 20.0)


def _tree() -> Box:
    """A tree mixing the flex features the native core supports."""
    return Box(
        Style(display="flex", width=400, height=300, padding=8, gap=4),
        children=[
            Box(
                Style(flexDirection="row", gap=6, height=40),
                children=[
                    Box(Style(width=50, height=30)),
                    Box(Style(flexGrow=1, height=30)),
                    Box(Style(width=Percent(25), height=30)),
                ],
            ),
            Box(
                Style(flexDirection="row", height=120),
                children=[
                    Box(
                        Style(width=150, padding=6, gap=2),
                        children=[
                            Box(Style(height=20)),
                            Box(Style(height=20, margin=4)),
                        ],
                    ),
                    Box(
                        Style(flexGrow=1, padding=4),
                        children=[
                            Box(Style(height=10)),
                            Box(Style(height=Percent(50))),
                        ],
                    ),
                ],
            ),
            Box(Style(height=40), text="hello world"),
            Box(Style(flexGrow=1)),
        ],
    )


def _trees() -> dict[str, Callable[[], Box]]:
    """Representative trees covering the features the native core supports."""
    return {
        "flex-mixed": _tree,
        "wrap-row": lambda: Box(
            Style(width=200, flexDirection="row", flexWrap="wrap", gap=8),
            children=[Box(Style(width=90, height=30)) for _ in range(4)],
        ),
        "grid": lambda: Box(
            Style(display="grid", width=200, height=200, gridTemplateColumns="1fr 1fr", gap=10),
            children=[
                Box(Style(height=20)),
                Box(Style(height=30)),
                Box(Style(height=40)),
            ],
        ),
        "min-height": lambda: Box(
            Style(minHeight=300),
            children=[Box(Style(flexGrow=1, height=50))],
        ),
    }


def _frames(box: Box) -> list[tuple[Frame | None, ...]]:
    """Every frame, depth-first, in a stable comparable shape."""
    entries: list[tuple[Frame | None, ...]] = [(box.frame,)]
    for child in box.children:
        entries.extend(_frames(child))
    return entries


def _layoutFrames(make: Callable[[], Box], useNative: bool) -> list[tuple[Frame | None, ...]]:
    """Lay out a fresh tree with the native core enabled or disabled."""
    saved = L._native
    L._native = saved if useNative else None
    try:
        root = make()
        layout(root, VIEWPORT, _measure)
        return _frames(root)
    finally:
        L._native = saved


@pytest.mark.parametrize("name", sorted(_trees()))
def test_native_layout_matches_the_python_engine(name: str) -> None:
    """The Rust core lays out the same tree exactly like the Python engine."""
    from ruo_native import stats

    make = _trees()[name]
    callsBefore, fallbacksBefore = stats()
    native = _layoutFrames(make, True)
    callsAfter, fallbacksAfter = stats()

    assert callsAfter > callsBefore, "the native core was not exercised"
    assert fallbacksAfter == fallbacksBefore, "the native core fell back for this tree"

    python = _layoutFrames(make, False)
    assert native == python
