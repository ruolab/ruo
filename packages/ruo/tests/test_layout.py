"""Tests for the shared layout engine."""

from __future__ import annotations

import math

import pytest

from ruo.layout import Box, Frame, Size, layout
from ruo.style import Style


def measure(text: str, style: Style, maxWidth: float) -> Size:
    width = len(text) * 10.0
    if maxWidth > 0:
        width = min(width, maxWidth)
        lines = max(1, math.ceil(len(text) * 10.0 / maxWidth))
    else:
        lines = 1
    return Size(width, lines * 20.0)


def run(root: Box, width: float = 200, height: float = 100) -> None:
    layout(root, Size(width, height), measure)


def frameOf(box: Box) -> Frame:
    assert box.frame is not None
    return box.frame


def test_block_float_narrows_following_blocks() -> None:
    root = Box(
        Style(display="block", width=200, height=100),
        children=[
            Box(Style(float="left", width=60, height=40)),
            Box(Style(height=20)),
            Box(Style(height=20)),
            Box(Style(clear="left", height=10)),
        ],
    )
    run(root)
    floated, first, second, cleared = root.children
    assert frameOf(floated) == Frame(0, 0, 60, 40)
    assert frameOf(first) == Frame(60, 0, 140, 20)
    assert frameOf(second) == Frame(60, 20, 140, 20)
    assert frameOf(cleared) == Frame(0, 40, 200, 10)


def test_block_float_right_and_both_sides() -> None:
    root = Box(
        Style(display="block", width=200, height=100),
        children=[
            Box(Style(float="left", width=50, height=30)),
            Box(Style(float="right", width=40, height=30)),
            Box(Style(height=10)),
        ],
    )
    run(root)
    left, right, content = root.children
    assert frameOf(left) == Frame(0, 0, 50, 30)
    assert frameOf(right) == Frame(160, 0, 40, 30)
    assert frameOf(content) == Frame(50, 0, 110, 10)


def test_multi_column_balances_blocks() -> None:
    root = Box(
        Style(display="block", width=220, height=200, columnCount=2, columnGap=20),
        children=[Box(Style(height=40)) for _ in range(4)],
    )
    run(root)
    frames = [frameOf(child) for child in root.children]
    assert frames[0] == Frame(0, 0, 100, 40)
    assert frames[1] == Frame(0, 40, 100, 40)
    assert frames[2] == Frame(120, 0, 100, 40)
    assert frames[3] == Frame(120, 40, 100, 40)


def test_multi_column_width_derives_the_count() -> None:
    root = Box(
        Style(display="block", width=220, height=200, columnWidth=100, columnGap=20),
        children=[Box(Style(height=10)), Box(Style(height=10))],
    )
    run(root)
    first, second = root.children
    assert frameOf(first) == Frame(0, 0, 100, 10)
    assert frameOf(second) == Frame(120, 0, 100, 10)


def test_column_stack_with_padding() -> None:
    root = Box(
        Style(width=200, height=100, padding=10),
        children=[Box(Style(height=30)), Box(Style(height=20))],
    )
    run(root)
    assert root.frame == Frame(0, 0, 200, 100)
    first, second = root.children
    assert first.frame == Frame(10, 10, 180, 30)
    assert second.frame == Frame(10, 40, 180, 20)


def test_row_with_gap() -> None:
    root = Box(
        Style(width=200, flexDirection="row", gap=10),
        children=[Box(Style(width=50, height=10)), Box(Style(width=50, height=10))],
    )
    run(root)
    first, second = root.children
    assert first.frame == Frame(0, 0, 50, 10)
    assert second.frame == Frame(60, 0, 50, 10)


def test_row_grow() -> None:
    root = Box(
        Style(width=200, flexDirection="row"),
        children=[Box(Style(width=50, flexGrow=1)), Box(Style(width=50, flexGrow=1))],
    )
    run(root)
    assert [frameOf(child).width for child in root.children] == [100, 100]


def test_space_between() -> None:
    root = Box(
        Style(width=200, flexDirection="row", justifyContent="space-between"),
        children=[Box(Style(width=50)), Box(Style(width=50))],
    )
    run(root)
    assert frameOf(root.children[0]).x == 0
    assert frameOf(root.children[1]).x == 150


def test_align_center_in_column() -> None:
    root = Box(Style(width=200, alignItems="center"), children=[Box(Style(width=50, height=10))])
    run(root)
    assert root.children[0].frame == Frame(75, 0, 50, 10)


def test_text_intrinsic_width() -> None:
    root = Box(Style(width=200, alignItems="flex-start"), children=[Box(text="Hello")])
    run(root)
    assert root.children[0].frame == Frame(0, 0, 50, 20)


def test_grid_columns() -> None:
    root = Box(
        Style(
            width=200,
            display="grid",
            gridTemplateColumns="1fr 1fr",
            gap=10,
            alignItems="start",
        ),
        children=[Box(Style(height=20)), Box(Style(height=30)), Box(Style(height=10))],
    )
    run(root)
    first, second, third = root.children
    assert first.frame == Frame(0, 0, 100, 20)
    assert second.frame == Frame(110, 0, 100, 30)
    assert third.frame == Frame(0, 40, 100, 10)


def test_absolute_and_fixed() -> None:
    root = Box(
        Style(width=200, height=100),
        children=[
            Box(Style(position="absolute", right=10, bottom=10, width=30, height=20)),
            Box(Style(position="fixed", left=5, top=5, width=30, height=20)),
        ],
    )
    run(root)
    absolute, fixed = root.children
    assert absolute.frame == Frame(160, 70, 30, 20)
    assert fixed.frame == Frame(5, 5, 30, 20)


def test_percentage_and_margin() -> None:
    root = Box(Style(width=200), children=[Box(Style(width="50%", height=10, margin=10))])
    run(root)
    assert root.children[0].frame == Frame(10, 10, 100, 10)


def test_display_none_is_skipped() -> None:
    root = Box(
        Style(width=100),
        children=[Box(Style(display="none", height=50)), Box(Style(height=10))],
    )
    run(root)
    assert frameOf(root.children[0]) == Frame(0, 0, 0, 0)
    assert frameOf(root.children[1]).y == 0


def test_flex_shorthand_grows_in_row() -> None:
    root = Box(
        Style(width=200, flexDirection="row"),
        children=[Box(Style(flex=1, height=10)), Box(Style(flex=1, height=10))],
    )
    run(root)
    assert [frameOf(c).width for c in root.children] == [100.0, 100.0]


def test_padding_horizontal_vertical() -> None:
    root = Box(
        Style(width=100, height=50, paddingHorizontal=10, paddingVertical=5),
        children=[Box(Style(height=10))],
    )
    run(root)
    assert frameOf(root.children[0]) == Frame(10, 5, 80, 10)


def test_fit_content_width() -> None:
    root = Box(
        Style(width=200, alignItems="flex-start"),
        children=[Box(Style(width="fit-content"), text="Hello")],
    )
    run(root)
    assert frameOf(root.children[0]).width == 50.0


def test_min_max_content_width() -> None:
    root = Box(
        Style(width=200, flexDirection="column", alignItems="flex-start"),
        children=[
            Box(Style(width="max-content"), text="Hello world"),
            Box(Style(width="min-content"), text="Hello world"),
        ],
    )
    run(root)
    max_child, min_child = root.children
    assert frameOf(max_child).width == 110.0
    assert frameOf(min_child).width <= frameOf(max_child).width


def test_deep_tree_does_not_blow_up(monkeypatch: pytest.MonkeyPatch) -> None:
    from ruo.layout import _Engine

    calls = 0
    original = _Engine._computeBox

    def counting(
        self: _Engine,
        box: Box,
        x: float,
        y: float,
        forcedW: float | None,
        forcedH: float | None,
        availW: float,
        availH: float,
        stretch: bool = False,
    ) -> Size:
        nonlocal calls
        calls += 1
        return original(self, box, x, y, forcedW, forcedH, availW, availH, stretch)

    monkeypatch.setattr(_Engine, "_computeBox", counting)

    node = Box(children=[Box(text="leaf")])
    for _ in range(10):
        node = Box(children=[node, Box(text="side")])
    run(Box(children=[node]))

    # Exponential re-layout would be in the tens of thousands here.
    assert calls < 200


def test_relative_offset_moves_visually_only() -> None:
    root = Box(
        children=[
            Box(style=Style(width=10, height=10)),
            Box(style=Style(width=10, height=10, position="relative", top=5, left=3)),
            Box(style=Style(width=10, height=10)),
        ]
    )
    run(root)

    assert frameOf(root.children[0]) == Frame(0, 0, 10, 10)
    assert frameOf(root.children[1]) == Frame(3, 15, 10, 10)
    assert frameOf(root.children[2]) == Frame(0, 20, 10, 10)


def test_inset_applies_without_an_explicit_position() -> None:
    root = Box(
        children=[Box(style=Style(width=10, height=10, top=4, left=2))],
    )
    run(root)

    assert frameOf(root.children[0]) == Frame(2, 4, 10, 10)


def test_grid_place_items_centers() -> None:
    root = Box(
        Style(
            width=200,
            display="grid",
            gridTemplateColumns="1fr 1fr",
            gap=10,
            placeItems="center",
        ),
        children=[
            Box(Style(width=20, height=20)),
            Box(Style(width=20, height=30)),
        ],
    )
    run(root)

    assert frameOf(root.children[0]) == Frame(40, 5, 20, 20)
    assert frameOf(root.children[1]) == Frame(150, 0, 20, 30)


def test_grid_place_content_centers_tracks() -> None:
    root = Box(
        Style(
            width=200,
            height=100,
            display="grid",
            gridTemplateColumns="50 50",
            placeContent="center",
        ),
        children=[Box(Style(height=10)), Box(Style(height=10))],
    )
    run(root)

    assert frameOf(root.children[0]) == Frame(50, 45, 50, 10)
    assert frameOf(root.children[1]) == Frame(100, 45, 50, 10)


def test_flex_item_keeps_its_min_content_width() -> None:
    root = Box(
        Style(width=100, flexDirection="row"),
        children=[
            Box(Style(flex=1), children=[Box(text="unbreakableword")]),
            Box(Style(flex=1), children=[Box(text="x")]),
        ],
    )
    run(root)

    first, _second = root.children
    # "unbreakableword" is 150px: the item cannot shrink below its content,
    # even though flex:1 alone would give it 50px (CSS min-width:auto).
    assert frameOf(first).width == 150.0


def test_row_wraps_items() -> None:
    root = Box(
        Style(width=100, flexDirection="row", flexWrap="wrap"),
        children=[
            Box(Style(width=60, height=10)),
            Box(Style(width=60, height=10)),
            Box(Style(width=30, height=10)),
        ],
    )
    run(root)

    first, second, third = root.children
    assert frameOf(first) == Frame(0, 0, 60, 10)
    assert frameOf(second) == Frame(0, 10, 60, 10)
    assert frameOf(third) == Frame(60, 10, 30, 10)


def test_row_wrap_aligns_lines() -> None:
    root = Box(
        Style(
            width=100,
            height=100,
            flexDirection="row",
            flexWrap="wrap",
            alignContent="center",
        ),
        children=[
            Box(Style(width=60, height=10)),
            Box(Style(width=60, height=10)),
        ],
    )
    run(root)

    assert frameOf(root.children[0]) == Frame(0, 40, 60, 10)
    assert frameOf(root.children[1]) == Frame(0, 50, 60, 10)


def test_row_wrap_justifies_each_line() -> None:
    root = Box(
        Style(width=100, flexDirection="row", flexWrap="wrap", justifyContent="center"),
        children=[
            Box(Style(width=20, height=10)),
            Box(Style(width=90, height=10)),
            Box(Style(width=20, height=10)),
        ],
    )
    run(root)

    assert frameOf(root.children[0]) == Frame(40, 0, 20, 10)
    assert frameOf(root.children[1]) == Frame(5, 10, 90, 10)
    assert frameOf(root.children[2]) == Frame(40, 20, 20, 10)


def test_column_wraps_items() -> None:
    root = Box(
        Style(width=100, height=60, flexWrap="wrap"),
        children=[
            Box(Style(width=40, height=40)),
            Box(Style(width=50, height=40)),
            Box(Style(width=30, height=10)),
        ],
    )
    run(root)

    first, second, third = root.children
    assert frameOf(first) == Frame(0, 0, 40, 40)
    assert frameOf(second) == Frame(40, 0, 50, 40)
    assert frameOf(third) == Frame(40, 40, 30, 10)


def test_column_wrap_aligns_columns() -> None:
    root = Box(
        Style(width=100, height=60, flexWrap="wrap", alignContent="center"),
        children=[
            Box(Style(width=40, height=40)),
            Box(Style(width=50, height=40)),
            Box(Style(width=30, height=10)),
        ],
    )
    run(root)

    first, second, third = root.children
    assert frameOf(first) == Frame(5, 0, 40, 40)
    assert frameOf(second) == Frame(45, 0, 50, 40)
    assert frameOf(third) == Frame(45, 40, 30, 10)


def test_grid_repeat_tracks() -> None:
    root = Box(
        Style(width=200, display="grid", gridTemplateColumns="repeat(2, 1fr)"),
        children=[Box(Style(height=10)), Box(Style(height=10))],
    )
    run(root)

    assert frameOf(root.children[0]).width == 100
    assert frameOf(root.children[1]).width == 100


def test_grid_percent_tracks() -> None:
    root = Box(
        Style(width=200, display="grid", gridTemplateColumns="100% 1fr"),
        children=[Box(Style(height=10)), Box(Style(height=10))],
    )
    run(root)

    assert frameOf(root.children[0]).width == 200


def test_calc_and_viewport_lengths() -> None:
    root = Box(
        Style(width=200),
        children=[
            Box(Style(width="calc(100% - 20px)", height=10)),
            Box(Style(width="min(50%, 80px)", height=10)),
            Box(Style(width="clamp(40px, 50%, 90px)", height=10)),
            Box(Style(width="50vw", height=10)),
            Box(Style(width="25vh", height=10)),
        ],
    )
    run(root, 200, 100)

    widths = [frameOf(child).width for child in root.children]
    assert widths == [180.0, 80.0, 90.0, 100.0, 25.0]


def test_flex_order() -> None:
    root = Box(
        Style(width=100),
        children=[
            Box(Style(height=10, order=2)),
            Box(Style(height=10)),
            Box(Style(height=10, order=-1)),
        ],
    )
    run(root)

    # Frames stay on the boxes in document order; only their position changes.
    assert frameOf(root.children[0]).y == 20
    assert frameOf(root.children[1]).y == 10
    assert frameOf(root.children[2]).y == 0


def test_row_reverse_mirrors_the_main_axis() -> None:
    root = Box(
        Style(width=100, flexDirection="row-reverse"),
        children=[Box(Style(width=20, height=10)), Box(Style(width=30, height=10))],
    )
    run(root)

    assert frameOf(root.children[0]) == Frame(80, 0, 20, 10)
    assert frameOf(root.children[1]) == Frame(50, 0, 30, 10)


def test_column_reverse_mirrors_the_main_axis() -> None:
    root = Box(
        Style(height=100, flexDirection="column-reverse"),
        children=[Box(Style(height=10)), Box(Style(height=30))],
    )
    run(root)

    assert frameOf(root.children[0]) == Frame(0, 90, 200, 10)
    assert frameOf(root.children[1]) == Frame(0, 60, 200, 30)


def test_grid_template_rows_fixes_row_heights() -> None:
    root = Box(
        Style(
            width=100,
            height=100,
            display="grid",
            gridTemplateColumns="1fr",
            gridTemplateRows="30 70",
        ),
        children=[Box(Style(height=10)), Box(Style(height=10))],
    )
    run(root, 100, 100)

    assert frameOf(root.children[0]).y == 0
    assert frameOf(root.children[1]).y == 30


def test_grid_auto_flow_column() -> None:
    root = Box(
        Style(
            width=100,
            height=100,
            display="grid",
            gridTemplateColumns="1fr 1fr",
            gridTemplateRows="1fr 1fr",
            gridAutoFlow="column",
        ),
        children=[Box(Style(width=10, height=10)) for _ in range(4)],
    )
    run(root, 100, 100)

    first, second, third, fourth = root.children
    assert frameOf(first) == Frame(0, 0, 10, 10)
    assert frameOf(second) == Frame(0, 50, 10, 10)
    assert frameOf(third) == Frame(50, 0, 10, 10)
    assert frameOf(fourth) == Frame(50, 50, 10, 10)


def test_flex_row_distributes_space_after_per_side_border_and_padding() -> None:
    first = Box(style=Style(flexGrow=1))
    second = Box(style=Style(flexGrow=1))
    root = Box(
        style=Style(
            width=600,
            display="flex",
            flexDirection="row",
            padding=20,
            gap=10,
            borderTopWidth=10,
            borderRightWidth=20,
            borderBottomWidth=30,
            borderLeftWidth=40,
        ),
        children=[first, second],
    )

    run(root, 600, 600)

    assert frameOf(root).width == 600
    assert frameOf(first).x == 60
    assert frameOf(first).width == 245
    assert frameOf(second).x == 315
    assert frameOf(second).width == 245
    childrenWidth = frameOf(first).width + frameOf(second).width
    gap = 10
    padding = 40
    border = 60
    assert childrenWidth + gap + padding + border == frameOf(root).width
