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
