from __future__ import annotations

from types import SimpleNamespace
from typing import Any

import pytest

from ruo import Style
from ruo.layout import Frame
from ruo_skia import (
    Scrollbar,
    _scrollbarColors,
    _scrollbarRadius,
    _scrollbarThickness,
)


def test_gsk_thin_scrollbars_are_visible_on_light_and_dark(monkeypatch: pytest.MonkeyPatch) -> None:
    pytest.importorskip("gi")

    from ruo_skia import gsk

    colorCalls: list[tuple[str | None, float]] = []
    appended: list[Any] = []

    def fakeRgba(value: str | None, opacity: float = 1.0) -> Any:
        colorCalls.append((value, opacity))
        return SimpleNamespace(value=value, opacity=opacity)

    snapshot = SimpleNamespace(append_color=lambda color, rect: appended.append((color, rect)))
    painter = gsk.Painter.__new__(gsk.Painter)
    monkeypatch.setattr(gsk, "_rgba", fakeRgba)
    monkeypatch.setattr(painter, "_rect", lambda x, y, w, h: (x, y, w, h))
    bar = Scrollbar(
        axis="y",
        track=Frame(294, 2, 4, 296),
        thumb=Frame(294, 2, 4, 111),
    )

    painter._bar(snapshot, bar)

    assert len(appended) == 2
    assert colorCalls == [("#71717B", 0.12), ("#71717B", 0.55)]
    component = 113 / 255
    thumbAlpha = colorCalls[1][1]
    lightDelta = thumbAlpha * (1.0 - component)
    darkDelta = thumbAlpha * component
    assert lightDelta > 0.05
    assert darkDelta > 0.05
    assert thumbAlpha > colorCalls[0][1]


def test_gsk_scrollbar_thickness_is_thin(monkeypatch: pytest.MonkeyPatch) -> None:
    pytest.importorskip("gi")

    from ruo_skia import gsk

    bars: list[Any] = []
    painter = gsk.Painter.__new__(gsk.Painter)
    monkeypatch.setattr(
        painter,
        "_bar",
        lambda _snapshot, bar, _style=None: bars.append(bar),
    )
    monkeypatch.setattr(
        gsk,
        "_contentExtent",
        lambda _node: SimpleNamespace(width=800.0, height=800.0),
    )
    node = SimpleNamespace(
        props={"style": Style(overflowX="scroll", overflowY="scroll")},
        frame=Frame(0, 0, 300, 300),
        scrollX=0.0,
        scrollY=0.0,
    )

    painter._scrollbar(None, node)

    vertical, horizontal = bars
    assert vertical.track.width == 4
    assert horizontal.track.height == 4


def test_gsk_scrollbar_radius_uses_rounded_rect_api(monkeypatch: pytest.MonkeyPatch) -> None:
    pytest.importorskip("gi")

    import gi.repository

    from ruo_skia import gsk

    class FakeRoundedRect:
        radius: float | None = None

        def init_from_rect(self, _rect: Any, radius: float) -> None:
            self.radius = radius

        def init(self, *args: Any) -> None:
            raise AssertionError("Gsk.RoundedRect.init needs 6 args; use init_from_rect")

    class FakeGsk:
        RoundedRect = FakeRoundedRect

    monkeypatch.setattr(gi.repository, "Gsk", FakeGsk, raising=False)
    monkeypatch.setattr(gsk, "_rgba", lambda value, opacity=1.0: (value, opacity))
    pushed: list[float] = []
    snapshot = SimpleNamespace(
        append_color=lambda *_args: None,
        push_rounded_clip=lambda rounded: pushed.append(rounded.radius),
        pop=lambda: None,
    )
    painter = gsk.Painter.__new__(gsk.Painter)
    monkeypatch.setattr(painter, "_rect", lambda *args: args)
    bar = Scrollbar(axis="y", track=Frame(0, 0, 4, 100), thumb=Frame(0, 0, 4, 40))

    painter._bar(snapshot, bar, Style(scrollbarRadius=2))

    assert pushed == [2, 2]


def test_scrollbar_width_color_and_radius_customization() -> None:
    assert _scrollbarThickness(Style(scrollbarWidth="thin")) == 4
    assert _scrollbarThickness(Style(scrollbarWidth="auto")) == 8
    assert _scrollbarThickness(Style(scrollbarWidth="none")) == 0
    assert _scrollbarThickness(Style(scrollbarWidth="12px")) == 12
    assert _scrollbarThickness(Style(scrollbarWidth=7)) == 7

    assert _scrollbarColors(Style(scrollbarColor="red blue")) == ("red", "blue", 1.0, 1.0)
    assert _scrollbarColors(Style(scrollbarColor="var(--thumb) var(--track)")) == (
        "var(--thumb)",
        "var(--track)",
        1.0,
        1.0,
    )
    assert _scrollbarColors(
        Style(scrollbarThumbColor="#111111", scrollbarTrackColor="#EEEEEE")
    ) == ("#111111", "#EEEEEE", 1.0, 1.0)
    assert _scrollbarRadius(Style(scrollbarRadius="8px")) == 8
    assert _scrollbarRadius(Style(scrollbarRadius=0)) == 0


def test_text_input_clips_by_default_but_honors_visible() -> None:
    from ruo_skia import _textInputClips

    assert _textInputClips(Style()) is True
    assert _textInputClips(Style(overflow="hidden")) is True
    assert _textInputClips(Style(overflowX="scroll")) is True
    assert _textInputClips(Style(overflow="visible")) is False
    assert _textInputClips(Style(overflowY="visible")) is False


def test_gsk_borders_use_native_append_border(monkeypatch: pytest.MonkeyPatch) -> None:
    pytest.importorskip("gi")

    import gi.repository

    from ruo_skia import gsk

    class FakeRoundedRect:
        radius: float | None = None

        def init_from_rect(self, _rect: Any, radius: float) -> None:
            self.radius = radius

    class FakeGsk:
        RoundedRect = FakeRoundedRect

    monkeypatch.setattr(gi.repository, "Gsk", FakeGsk, raising=False)
    monkeypatch.setattr(gsk, "_rgba", lambda value, opacity=1.0: (value, opacity))
    calls: list[tuple[float | None, list[float], list[Any]]] = []
    snapshot = SimpleNamespace(
        append_border=lambda outline, widths, colors: calls.append((outline.radius, widths, colors))
    )
    painter = gsk.Painter.__new__(gsk.Painter)
    monkeypatch.setattr(painter, "_rect", lambda *args: args)

    painter._borders(
        snapshot,
        Style(
            borderWidth=2,
            borderTopWidth=3,
            borderColor="red",
            borderLeftColor="blue",
            borderRadius=8,
        ),
        Frame(0, 0, 100, 50),
    )

    radius, widths, colors = calls[0]
    assert radius == 8
    assert widths == [3, 2, 2, 2]
    assert colors[0] == ("red", 1.0)
    assert colors[3] == ("blue", 1.0)


def test_touch_events_map_pointer_phases() -> None:
    from ruo.events import TouchPoint
    from ruo_skia.gsk import _touchEvent

    active: dict[int, TouchPoint] = {}
    targets: dict[int, str] = {}

    start = _touchEvent("pointerdown", 7, 1.0, 2.0, active, targets, "child")
    assert start is not None
    assert start.type == "touchstart"
    assert [point.identifier for point in start.touches] == [7]
    assert start.changed_touches[0].x == 1.0
    assert [point.identifier for point in start.target_touches] == [7]

    second = _touchEvent("pointerdown", 8, 5.0, 6.0, active, targets, "other")
    assert second is not None
    assert [point.identifier for point in second.touches] == [7, 8]
    assert [point.identifier for point in second.target_touches] == [8]

    move = _touchEvent("pointermove", 7, 3.0, 4.0, active, targets, "child")
    assert move is not None
    assert move.touches[0].x == 3.0
    assert [point.identifier for point in move.target_touches] == [7]

    end = _touchEvent("pointerup", 7, 3.0, 4.0, active, targets, "child")
    assert end is not None
    assert end.type == "touchend"
    assert [point.identifier for point in end.touches] == [8]
    assert [point.identifier for point in end.changed_touches] == [7]
    assert [point.identifier for point in end.target_touches] == []

    cancel = _touchEvent("pointercancel", 8, 0.0, 0.0, active, targets, "other")
    assert cancel is not None
    assert cancel.type == "touchcancel"
    assert cancel.touches == ()
    assert active == {} and targets == {}

    assert _touchEvent("pointermove", 9, 0.0, 0.0, active, targets, "child") is None
    assert _touchEvent("wheel", 9, 0.0, 0.0, active, targets, "child") is None


def test_touch_points_carry_force_and_rotation_from_gdk_axes() -> None:
    gi = pytest.importorskip("gi")
    gi.require_version("Gdk", "4.0")

    from gi.repository import Gdk

    from ruo.events import TouchPoint
    from ruo_skia.gsk import _eventAxes, _touchEvent

    class FakeEvent:
        def __init__(self, axes: dict[Any, tuple[bool, float]]) -> None:
            self.axes = axes

        def get_axis(self, axis: Any) -> tuple[bool, float]:
            return self.axes.get(axis, (False, 0.0))

    axes = _eventAxes(
        FakeEvent(
            {
                Gdk.AxisUse.PRESSURE: (True, 0.8),
                Gdk.AxisUse.ROTATION: (True, 45.0),
            }
        )
    )
    assert axes == {"force": 0.8, "rotation": 45.0}
    assert _eventAxes(FakeEvent({})) == {}

    active: dict[int, TouchPoint] = {}
    targets: dict[int, str] = {}
    event = _touchEvent(
        "pointerdown", 3, 1.0, 2.0, active, targets, "child", force=0.8, rotation=45.0
    )
    assert event is not None
    point = event.touches[0]
    assert (point.force, point.rotation_angle) == (0.8, 45.0)


def test_gsk_blend_mode_mapping() -> None:
    gi = pytest.importorskip("gi")
    gi.require_version("Gsk", "4.0")

    from gi.repository import Gsk

    from ruo_skia.gsk import _gskBlendMode

    assert _gskBlendMode("multiply") == Gsk.BlendMode.MULTIPLY
    assert _gskBlendMode("luminosity") == Gsk.BlendMode.LUMINOSITY
    assert _gskBlendMode("normal") is None
    assert _gskBlendMode("not-a-blend-mode") is None


def test_gsk_outline_honours_style_and_radius() -> None:
    pytest.importorskip("gi")

    from ruo_skia import gsk

    calls: list[tuple[Any, ...]] = []
    snapshot = SimpleNamespace(
        append_border=lambda outline, widths, colors: calls.append(("border", widths, colors)),
        append_stroke=lambda path, stroke, color: calls.append(("stroke", stroke, color)),
    )
    painter = gsk.Painter.__new__(gsk.Painter)
    painter.scale = 1.0

    painter._outline(
        snapshot,
        Frame(0, 0, 10, 10),
        Style(borderRadius=3),
        2.0,
        "red",
        1.0,
        "solid",
    )
    assert calls[0][0] == "border"
    assert calls[0][1] == [2.0, 2.0, 2.0, 2.0]

    calls.clear()
    painter._outline(
        snapshot,
        Frame(0, 0, 10, 10),
        Style(borderRadius=3),
        2.0,
        "red",
        0.0,
        "dashed",
    )
    assert calls and calls[0][0] == "stroke"


def test_ime_signals_map_to_composition_then_input_events() -> None:
    from ruo_skia.gsk import _imeEvents

    # The first preedit opens the composition; the next ones only update it.
    assert _imeEvents("preedit", "に", False) == (
        True,
        (("compositionstart", ""), ("compositionupdate", "に")),
    )
    assert _imeEvents("preedit", "日本", True) == (True, (("compositionupdate", "日本"),))
    # Commit closes the composition with the committed text, then inputs it.
    assert _imeEvents("commit", "日本", True) == (
        False,
        (("compositionend", "日本"), ("input", "日本")),
    )
    # A commit with no composition open is a plain input.
    assert _imeEvents("commit", "a", False) == (False, (("input", "a"),))
    # GTK clears the preedit when the composition is cancelled.
    assert _imeEvents("preedit", "", True) == (False, (("compositionend", ""),))
    assert _imeEvents("preedit", "", False) == (False, ())
    # Unknown signals leave the composition state untouched.
    assert _imeEvents("other", "x", True) == (True, ())


def test_gsk_text_underline_honours_offset_and_style() -> None:
    gi = pytest.importorskip("gi")
    gi.require_version("Pango", "1.0")

    from gi.repository import Pango

    from ruo_skia import gsk

    class FakeLine:
        def get_extents(self) -> tuple[Any, Any]:
            extents = SimpleNamespace(x=0, y=0, width=100 * Pango.SCALE, height=20 * Pango.SCALE)
            return extents, extents

    class FakeLayout:
        def get_line_count(self) -> int:
            return 1

        def get_line(self, index: int) -> FakeLine:
            return FakeLine()

    appended: list[tuple[Any, Any]] = []
    snapshot = SimpleNamespace(append_color=lambda color, rect: appended.append((color, rect)))
    painter = gsk.Painter.__new__(gsk.Painter)
    painter.scale = 1.0

    painter._textDecorations(
        snapshot,
        Style(textDecorationLine="underline", fontSize=14, textUnderlineOffset=4),
        FakeLayout(),
        0,
        0,
        "#FFFFFF",
    )
    assert len(appended) == 1
    rect = appended[0][1]
    assert (rect.get_x(), rect.get_y(), rect.get_width(), rect.get_height()) == (
        0.0,
        20.0,
        100.0,
        1.0,
    )

    appended.clear()
    painter._textDecorations(
        snapshot,
        Style(textDecorationLine="underline", fontSize=14, textDecorationStyle="dashed"),
        FakeLayout(),
        0,
        0,
        "#FFFFFF",
    )
    assert len(appended) > 1
