"""Canvas primitive."""

from __future__ import annotations

from typing import Any

from ruo import Canvas as RuoCanvas
from ruo import Element, component


@component
def Canvas(
    commands: list[dict[str, Any]] | None = None,
    width: float | int = 300,
    height: float | int = 150,
    background: str | None = None,
    className: str = "",
    style: Any = None,
    **props: Any,
) -> Element:
    return RuoCanvas(
        commands=commands or [],
        width=width,
        height=height,
        background=background,
        className=className,
        style=style,
        **props,
    )
