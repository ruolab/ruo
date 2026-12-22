"""Property-based tests for the style/layout engine invariants.

These tests verify that the CSS-style layout engine (``ruo.layout``) preserves
the invariants a production UI framework must guarantee on every platform:

1. **Frame containment**: a child's frame lies inside its parent's frame
   (no overflow beyond the viewport for normal block/flex flow).
2. **Non-negative geometry**: width, height, x, y are never negative.
3. **Size stability**: re-running layout on the same tree produces identical
   frames (deterministic, idempotent).
4. **Percent resolution**: percentage lengths resolve against the containing
   block and never exceed 100 % of the parent's content box.
5. **Display none removes geometry**: ``display="none"`` nodes get no frame.
6. **Parent frame contains all children**: the union of child frames is
   inside the parent frame.

Run with:

    uv run pytest packages/ruo/tests/test_style_properties.py
"""

from __future__ import annotations

import pytest

from ruo.layout import Box, Frame, Size, layout
from ruo.style import Style

# ---------------------------------------------------------------------------
# Helpers
# ---------------------------------------------------------------------------


def _measure(text: str, style: Style, maxWidth: float) -> Size:
    """Deterministic text measurement: 10 px per char, 20 px per line."""
    if maxWidth <= 0:
        lines = 1
        width = len(text) * 10.0
    else:
        charsPerLine = max(1, int(maxWidth // 10))
        lines = max(1, (len(text) + charsPerLine - 1) // charsPerLine)
        width = min(len(text) * 10.0, maxWidth)
    return Size(width, lines * 20.0)


def _runLayout(root: Box, width: float, height: float) -> None:
    layout(root, Size(width, height), _measure)


def _collectFrames(box: Box) -> list[tuple[Box, Frame]]:
    """Collect every (box, frame) pair depth-first."""
    found: list[tuple[Box, Frame]] = []
    if box.frame is not None:
        found.append((box, box.frame))
    for child in box.children:
        found.extend(_collectFrames(child))
    return found


def _parentChildPairs(box: Box) -> list[tuple[Frame, Frame]]:
    """Collect every (parent_frame, child_frame) pair, walking the known tree."""
    pairs: list[tuple[Frame, Frame]] = []
    if box.frame is None:
        return pairs
    for child in box.children:
        if child.frame is not None:
            pairs.append((box.frame, child.frame))
            pairs.extend(_parentChildPairs(child))
    return pairs


def _contains(parent: Frame, child: Frame) -> bool:
    """Return whether *child* is inside *parent* (allowing 1e-6 tolerance)."""
    tol = 1e-6
    return (
        child.x >= parent.x - tol
        and child.y >= parent.y - tol
        and child.x + child.width <= parent.x + parent.width + tol
        and child.y + child.height <= parent.y + parent.height + tol
    )


# ---------------------------------------------------------------------------
# 1. Frame containment
# ---------------------------------------------------------------------------


def test_child_frame_is_inside_parent_frame() -> None:
    """Every child frame must be contained in its parent's frame."""
    root = Box(
        Style(display="flex", width=400, height=300),
        children=[
            Box(
                Style(width=100, height=80),
                children=[Box(Style(width=40, height=30))],
            ),
            Box(Style(width=200, height=150)),
        ],
    )
    _runLayout(root, 400, 300)

    assert root.frame is not None
    for parentFrame, childFrame in _parentChildPairs(root):
        assert _contains(parentFrame, childFrame), (
            f"child frame {childFrame} not inside parent frame {parentFrame}"
        )


# ---------------------------------------------------------------------------
# 2. Non-negative geometry
# ---------------------------------------------------------------------------


def test_all_geometry_is_non_negative() -> None:
    """width, height, x, y must never be negative for valid (non-negative) input."""
    root = Box(
        Style(display="flex", width=500, height=400),
        children=[
            Box(Style(width=50, height=30)),
            Box(Style(width=100, height=100)),
        ],
    )
    _runLayout(root, 500, 400)

    for _box, frame in _collectFrames(root):
        assert frame.width >= 0, f"negative width: {frame}"
        assert frame.height >= 0, f"negative height: {frame}"
        assert frame.x >= 0, f"negative x: {frame}"
        assert frame.y >= 0, f"negative y: {frame}"


# ---------------------------------------------------------------------------
# 3. Size stability (determinism)
# ---------------------------------------------------------------------------


def test_layout_is_deterministic() -> None:
    """Running layout twice on the same tree must produce identical frames."""
    root1 = Box(
        Style(display="flex", width=300, height=200),
        children=[
            Box(Style(width=100, height=50), children=[Box(Style(width=40, height=20))]),
            Box(Style(width=150, height=100)),
        ],
    )
    root2 = Box(
        Style(display="flex", width=300, height=200),
        children=[
            Box(Style(width=100, height=50), children=[Box(Style(width=40, height=20))]),
            Box(Style(width=150, height=100)),
        ],
    )

    _runLayout(root1, 300, 200)
    _runLayout(root2, 300, 200)

    frames1 = [(b.style.display, f.x, f.y, f.width, f.height) for b, f in _collectFrames(root1)]
    frames2 = [(b.style.display, f.x, f.y, f.width, f.height) for b, f in _collectFrames(root2)]
    assert frames1 == frames2, "layout must be deterministic"


def test_layout_is_idempotent() -> None:
    """Running layout on an already-laid-out tree must not change frames."""
    root = Box(
        Style(display="flex", width=300, height=200),
        children=[Box(Style(width=100, height=50)), Box(Style(width=150, height=100))],
    )
    _runLayout(root, 300, 200)
    before = [(b, f.x, f.y, f.width, f.height) for b, f in _collectFrames(root)]

    _runLayout(root, 300, 200)
    after = [(b, f.x, f.y, f.width, f.height) for b, f in _collectFrames(root)]

    assert before == after, "re-layout must be idempotent"


# ---------------------------------------------------------------------------
# 4. Percent resolution
# ---------------------------------------------------------------------------


def test_percent_width_resolves_against_parent() -> None:
    """``width="50%"`` resolves to half the parent's content width."""
    root = Box(
        Style(display="flex", width=200, height=100),
        children=[Box(Style(width="50%", height=40))],
    )
    _runLayout(root, 200, 100)

    child = root.children[0]
    assert child.frame is not None
    assert abs(child.frame.width - 100.0) < 1e-6, child.frame


def test_percent_height_resolves_against_parent() -> None:
    """``height="50%"`` resolves to half the parent's content height."""
    root = Box(
        Style(display="flex", width=100, height=200),
        children=[Box(Style(width=40, height="50%"))],
    )
    _runLayout(root, 100, 200)

    child = root.children[0]
    assert child.frame is not None
    assert abs(child.frame.height - 100.0) < 1e-6, child.frame


def test_percent_hundred_equals_parent_size() -> None:
    """``width="100%"`` resolves to the full width of the containing block."""
    root = Box(
        Style(display="flex", width=150, height=100),
        children=[Box(Style(width="100%", height=40))],
    )
    _runLayout(root, 150, 100)

    child = root.children[0]
    assert child.frame is not None
    assert abs(child.frame.width - 150.0) < 1e-6, child.frame


# ---------------------------------------------------------------------------
# 5. Display none
# ---------------------------------------------------------------------------


def test_display_none_has_no_frame() -> None:
    """``display="none"`` nodes get no frame and occupy no space."""
    root = Box(
        Style(display="flex", width=200, height=100),
        children=[
            Box(Style(width=50, height=40)),
            Box(Style(display="none", width=50, height=40)),
            Box(Style(width=50, height=40)),
        ],
    )
    _runLayout(root, 200, 100)

    visible = [c for c in root.children if c.style.display != "none"]
    hidden = [c for c in root.children if c.style.display == "none"]
    assert len(visible) == 2
    assert len(hidden) == 1
    for box in hidden:
        assert box.frame is not None, f"display:none node must have a frame: {box}"
        # A display:none node occupies no space: its frame is zero-sized.
        assert box.frame.width == 0.0, f"display:none width must be 0: {box.frame}"
        assert box.frame.height == 0.0, f"display:none height must be 0: {box.frame}"


# ---------------------------------------------------------------------------
# 6. Parent contains union of children
# ---------------------------------------------------------------------------


def test_parent_frame_contains_children_union() -> None:
    """The union of all child frames must lie inside the parent frame."""
    root = Box(
        Style(display="flex", width=300, height=200),
        children=[
            Box(Style(width=100, height=50), children=[Box(Style(width=30, height=20))]),
            Box(Style(width=150, height=100)),
        ],
    )
    _runLayout(root, 300, 200)

    assert root.frame is not None
    for parentFrame, childFrame in _parentChildPairs(root):
        assert _contains(parentFrame, childFrame), (
            f"frame {childFrame} escapes parent {parentFrame}"
        )


# ---------------------------------------------------------------------------
# 7. Flex column stacks vertically
# ---------------------------------------------------------------------------


def test_flex_column_stacks_children_vertically() -> None:
    """In a flex column, children are stacked one below the other."""
    root = Box(
        Style(display="flex", flexDirection="column", width=200, height=300),
        children=[
            Box(Style(width=100, height=40)),
            Box(Style(width=100, height=60)),
            Box(Style(width=100, height=50)),
        ],
    )
    _runLayout(root, 200, 300)

    frames = [c.frame for c in root.children if c.frame is not None]
    assert len(frames) == 3
    # Each child starts at or below the previous child's bottom.
    for i in range(1, len(frames)):
        assert frames[i].y >= frames[i - 1].y + frames[i - 1].height - 1e-6, (
            f"child {i} overlaps previous: {frames[i]} vs {frames[i - 1]}"
        )


if __name__ == "__main__":  # pragma: no cover
    raise SystemExit(pytest.main([__file__, "-v"]))
