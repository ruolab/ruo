from __future__ import annotations

from types import SimpleNamespace
from typing import Any

import pytest

from ruo import Style
from ruo.layout import Frame
from ruo_skia import Scrollbar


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
    monkeypatch.setattr(painter, "_bar", lambda _snapshot, bar: bars.append(bar))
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
