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


def test_vertical_writing_mode_stacks_blocks_horizontally() -> None:
    root = Box(
        Style(display="block", width=100, height=100, writingMode="vertical-rl"),
        children=[Box(Style(width=20, height=10)), Box(Style(width=20, height=10))],
    )
    run(root)
    first, second = root.children
    # An explicit size wins over the block-axis fill, like the browser.
    assert frameOf(first) == Frame(80, 0, 20, 10)
    assert frameOf(second) == Frame(60, 0, 20, 10)

    leftToRight = Box(
        Style(display="block", width=100, height=100, writingMode="vertical-lr"),
        children=[Box(Style(width=20, height=10)), Box(Style(width=20, height=10))],
    )
    run(leftToRight)
    first, second = leftToRight.children
    # An explicit size wins over the block-axis fill, like the browser.
    assert frameOf(first) == Frame(0, 0, 20, 10)
    assert frameOf(second) == Frame(20, 0, 20, 10)


def test_inline_line_boxes_wrap_and_align_on_the_baseline() -> None:
    root = Box(
        Style(display="block", width=100, height=100),
        children=[
            Box(Style(display="inline-block", width=30, height=20)),
            Box(Style(display="inline-block", width=30, height=40)),
            Box(Style(display="inline-block", width=60, height=10)),
        ],
    )
    run(root)
    first, second, third = root.children
    assert (frameOf(first).x, frameOf(first).y) == (0, 16)
    assert (frameOf(second).x, frameOf(second).y) == (30, 0)
    assert frameOf(third).y >= 40


def test_vertical_align_bottom_and_middle_in_a_line_box() -> None:
    root = Box(
        Style(display="block", width=100, height=100),
        children=[
            Box(Style(display="inline-block", width=10, height=40)),
            Box(Style(display="inline-block", width=10, height=20, verticalAlign="bottom")),
            Box(Style(display="inline-block", width=10, height=20, verticalAlign="middle")),
        ],
    )
    run(root)
    _tall, bottom, middle = root.children
    assert frameOf(bottom).y == 20
    assert frameOf(middle).y == 10


def test_anchor_length_resolves_left_and_right() -> None:
    from ruo.layout import _anchorLength

    containing = Frame(0, 0, 100, 100)
    anchor = Frame(0, 0, 20, 10)
    assert _anchorLength("anchor(--a right)", "left", containing, anchor) == "20px"
    assert _anchorLength("anchor(--a left)", "left", containing, anchor) == "0px"
    assert _anchorLength("anchor(--a right)", "right", containing, anchor) == "80px"
    assert _anchorLength("anchor(--a bottom)", "top", containing, anchor) == "10px"
    assert _anchorLength("anchor(--a top)", "bottom", containing, anchor) == "100px"
    assert _anchorLength("12px", "left", containing, anchor) == "12px"
    assert _anchorLength("anchor(--a right)", "left", containing, None) == "0px"

    from ruo.layout import _anchorSize

    assert _anchorSize("anchor-size(--a width)", "width", anchor) == "20px"
    assert _anchorSize("anchor-size(--a height)", "height", anchor) == "10px"
    assert _anchorSize("anchor-size(--a inline)", "width", anchor) == "20px"
    assert _anchorSize("anchor-size(--a block)", "height", anchor) == "10px"
    assert _anchorSize("30px", "width", anchor) == "30px"
    assert _anchorSize("anchor-size(--a width)", "width", None) == "0px"


def test_named_anchor_positions_an_absolute_box() -> None:
    root = Box(
        Style(display="block", width=100, height=100),
        children=[
            Box(Style(anchorName="--a", width=20, height=10)),
            Box(
                Style(
                    position="absolute",
                    positionAnchor="--a",
                    top="anchor(--a bottom)",
                    left="anchor(--a right)",
                    width="anchor-size(--a width)",
                    height="anchor-size(--a height)",
                )
            ),
        ],
    )
    run(root)
    _anchorBox, target = root.children
    assert frameOf(target) == Frame(20, 10, 20, 10)


def test_rtl_inline_flow_places_items_from_the_right() -> None:
    root = Box(
        Style(display="block", width=100, height=100, direction="rtl"),
        children=[
            Box(Style(display="inline-block", width=30, height=10)),
            Box(Style(display="inline-block", width=20, height=10)),
        ],
    )
    run(root)
    first, second = root.children
    assert frameOf(first).x == 70
    assert frameOf(second).x == 50

    ltr = Box(
        Style(display="block", width=100, height=100),
        children=[
            Box(Style(display="inline-block", width=30, height=10)),
            Box(Style(display="inline-block", width=20, height=10)),
        ],
    )
    run(ltr)
    first, second = ltr.children
    assert frameOf(first).x == 0
    assert frameOf(second).x == 30


def test_inline_flex_and_inline_grid_participate_in_line_boxes() -> None:
    root = Box(
        Style(display="block", width=100, height=100),
        children=[
            Box(Style(display="inline-flex", width=20, height=10)),
            Box(Style(display="inline-grid", width=30, height=10)),
        ],
    )
    run(root)
    first, second = root.children
    assert frameOf(first) == Frame(0, 0, 20, 10)
    assert frameOf(second) == Frame(20, 0, 30, 10)


def test_mixed_bidi_runs_are_reordered_in_an_rtl_line() -> None:
    root = Box(
        Style(display="block", width=100, height=100, direction="rtl"),
        children=[
            Box(Style(display="inline-block", width=30, height=10)),
            Box(Style(display="inline-block", width=20, height=10, direction="ltr")),
            Box(Style(display="inline-block", width=10, height=10)),
        ],
    )
    run(root)
    first, second, third = root.children
    # Visual left-to-right order is third, second, first, flush to the right.
    assert frameOf(third).x == 40
    assert frameOf(second).x == 50
    assert frameOf(first).x == 70


def test_inline_flow_uses_a_baseline_measurer() -> None:
    from ruo.layout import _Engine
    from ruo.style import DEFAULT_THEME

    text = Box(Style(fontSize=10, height=20), text="x")
    block = Box(Style(display="inline-block", width=10, height=20))
    root = Box(Style(display="block", width=100, height=100), children=[text, block])

    engine = _Engine(measure, DEFAULT_THEME)
    engine.baseline = lambda value, style, width: (5.0, 15.0)
    engine.run(root, Size(100, 100))

    assert frameOf(text).y == 11
    assert frameOf(block).y == 0


def test_layout_forwards_the_baseline_measurer() -> None:
    text = Box(Style(fontSize=10, height=20), text="x")
    block = Box(Style(display="inline-block", width=10, height=20))
    root = Box(Style(display="block", width=100, height=100), children=[text, block])
    layout(root, Size(100, 100), measure, baseline=lambda value, style, width: (5.0, 15.0))
    assert frameOf(text).y == 11
    assert frameOf(block).y == 0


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
    # 1fr 1fr share 200 - 10 (gap): 95 each, as in CSS.
    assert first.frame == Frame(0, 0, 95, 20)
    assert second.frame == Frame(105, 0, 95, 30)
    assert third.frame == Frame(0, 40, 95, 10)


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

    assert frameOf(root.children[0]) == Frame(37.5, 5, 20, 20)
    assert frameOf(root.children[1]) == Frame(142.5, 0, 20, 30)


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
    # align-content defaults to stretch: the 10px of free cross space is
    # shared by the two columns, so the second column starts at 45 (checked
    # against the browser).
    assert frameOf(first) == Frame(0, 0, 40, 40)
    assert frameOf(second) == Frame(45, 0, 50, 40)
    assert frameOf(third) == Frame(45, 40, 30, 10)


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


def test_css_math_functions() -> None:
    root = Box(
        Style(width=200),
        children=[
            Box(Style(width="round(nearest, 9px, 4px)", height=10)),
            Box(Style(width="round(up, 9px, 4px)", height=10)),
            Box(Style(width="round(down, 9px, 4px)", height=10)),
            Box(Style(width="calc(10px + mod(-10px, 3px))", height=10)),
            Box(Style(width="calc(10px + rem(-10px, 3px))", height=10)),
            Box(Style(width="pow(2, 3) * 1px", height=10)),
            Box(Style(width="sqrt(9) * 1px", height=10)),
            Box(Style(width="hypot(3px, 4px)", height=10)),
            Box(Style(width="abs(-10px)", height=10)),
            Box(Style(width="sign(10px) * 5px", height=10)),
            Box(Style(width="log(8) * 1px", height=10)),
        ],
    )
    run(root, 200, 100)

    widths = [frameOf(child).width for child in root.children]
    assert widths[:10] == [8.0, 12.0, 8.0, 12.0, 9.0, 8.0, 3.0, 5.0, 10.0, 5.0]
    assert widths[10] == pytest.approx(math.log(8))


def test_env_uses_fallback_until_the_platform_provides_a_value() -> None:
    root = Box(
        Style(width=200),
        children=[
            Box(Style(width="env(safe-area-inset-left, 24px)", height=10)),
            Box(Style(width="calc(env(safe-area-inset-left) + 10px)", height=10)),
        ],
    )
    run(root, 200, 100)

    widths = [frameOf(child).width for child in root.children]
    assert widths == [24.0, 10.0]


def test_env_reads_the_platform_values() -> None:
    root = Box(
        Style(width=200),
        children=[
            Box(Style(width="env(safe-area-inset-left, 24px)", height=10)),
            Box(Style(width="calc(env(safe-area-inset-left) + 10px)", height=10)),
            Box(Style(width="env(unknown-inset, 7px)", height=10)),
        ],
    )
    layout(root, Size(200, 100), measure, env={"safe-area-inset-left": 44.0})

    widths = [frameOf(child).width for child in root.children]
    assert widths == [44.0, 54.0, 7.0]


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


def test_direct_inset_field_positions_an_absolute_box() -> None:
    root = Box(
        Style(display="block", width=100, height=100),
        children=[Box(Style(position="absolute", inset="10px", width=20, height=20))],
    )
    run(root)
    assert frameOf(root.children[0]) == Frame(10, 10, 20, 20)


def test_absolute_bottom_and_right_anchor_with_auto_size() -> None:
    root = Box(
        Style(display="block", width=100, height=100),
        children=[Box(Style(position="absolute", bottom=0, right=0), text="x")],
    )
    run(root)
    child = root.children[0]
    assert frameOf(child) == Frame(90, 80, 10, 20)


def test_per_side_border_widths_affect_content_size() -> None:
    root = Box(
        Style(
            width=100,
            height=100,
            borderWidth=1,
            borderTopWidth=10,
            borderRightWidth=4,
            borderBottomWidth=6,
            borderLeftWidth=2,
            padding=5,
        ),
        children=[Box(Style(width="100%", height="100%"))],
    )
    run(root)
    child = root.children[0]
    assert frameOf(child) == Frame(7, 15, 84, 74)


def test_grid_column_spans_and_lines() -> None:
    root = Box(
        Style(width=300, display="grid", gridTemplateColumns="100 100 100", alignItems="start"),
        children=[
            Box(Style(height=10, gridColumn="span 2 / span 2")),
            Box(Style(height=10)),
            Box(Style(height=10, gridColumn="1 / -1")),
            Box(Style(height=10, gridColumn="2 / span 2")),
            Box(Style(height=10, gridColumn="span 2")),
        ],
    )
    run(root)
    wide, single, full, late, wrapped = root.children
    assert wide.frame == Frame(0, 0, 200, 10)
    assert single.frame == Frame(200, 0, 100, 10)
    assert full.frame == Frame(0, 10, 300, 10)
    assert late.frame == Frame(100, 20, 200, 10)
    # Does not fit after the item ending the row: wraps to the next one.
    assert wrapped.frame == Frame(0, 30, 200, 10)


def test_grid_row_spans_reserve_cells() -> None:
    root = Box(
        Style(width=200, display="grid", gridTemplateColumns="100 100", alignItems="start"),
        children=[
            Box(Style(height=50, gridRow="span 2")),
            Box(Style(height=20)),
            Box(Style(height=20)),
            Box(Style(height=10, gridRow="4", gridColumn="2")),
        ],
    )
    run(root)
    tall, right, below, placed = root.children
    assert tall.frame == Frame(0, 0, 100, 50)
    assert right.frame == Frame(100, 0, 100, 20)
    # Column 1 of row 2 is taken by the tall item: the next one goes beside it.
    assert below.frame is not None and (below.frame.x, below.frame.y) == (100, 20)
    # The span grows the last spanned row so the tall item fits: 20 + 30.
    assert placed.frame is not None and (placed.frame.x, placed.frame.y) == (100, 50)


def test_min_height_makes_the_content_height_definite() -> None:
    """An auto height bounded by min-height lets flex items grow, like the browser."""
    root = Box(
        Style(minHeight=300),
        children=[Box(Style(flexGrow=1, height=50))],
    )
    run(root, width=400, height=300)

    child = frameOf(root.children[0])
    assert child.height == 300, child


def test_row_stretch_fills_a_min_height_container() -> None:
    """In a row, the default align-items: stretch fills the definite height."""
    root = Box(
        Style(width=300, minHeight=200, flexDirection="row"),
        children=[Box(Style(flexGrow=1, width=50))],
    )
    run(root, width=300, height=200)

    child = frameOf(root.children[0])
    assert child.width == 300, child
    assert child.height == 200, child
