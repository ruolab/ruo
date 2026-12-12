from __future__ import annotations

from typing import Any

from ruo import Element
from ruo.svg import Svg, SvgEllipse, SvgPath

__all__ = ["Cylinder"]


def Cylinder(
    size: int = 24,
    variant: str = "outline",
    color: str | None = None,
    strokeWidth: float = 1.5,
    className: str = "",
    **props: Any,
) -> Element:
    if variant != "outline":
        raise ValueError(
            f"Cylinder has no {variant!r} variant; available: outline"
        )
    return (
        <Svg
            width={size}
            height={size}
            viewBox="0 0 24 24"
            fill="none"
            stroke={color or "currentColor"}
            strokeWidth={strokeWidth}
            strokeLinecap="round"
            strokeLinejoin="round"
            className={className}
            extraProps={props}
            style={{"cornerShape": "squircle"}}
        >
            <SvgEllipse cx={12} cy={5} rx={9} ry={3} />
            <SvgPath d="M3 5v14a9 3 0 0 0 18 0V5" />
    </Svg>
    )
