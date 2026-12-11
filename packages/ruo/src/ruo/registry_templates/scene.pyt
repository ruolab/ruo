"""Scene primitive."""

from __future__ import annotations

from typing import Any

from ruo import Element, Scene as RuoScene, component


@component
def Scene(
    objects: list[dict[str, Any]] | None = None,
    width: float | int = 640,
    height: float | int = 360,
    background: str = "#09090B",
    className: str = "",
    style: Any = None,
    **props: Any,
) -> Element:
    return RuoScene(
        objects=objects or [],
        width=width,
        height=height,
        background=background,
        className=className,
        style=style,
        **props,
    )
