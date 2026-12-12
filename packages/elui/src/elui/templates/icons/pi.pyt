from __future__ import annotations

from typing import Any

from ruo import Element
from ruo.svg import Svg, SvgLine, SvgPath, SvgRect

__all__ = ["Pi", "PiSquare"]


def Pi(
    size: int = 24,
    variant: str = "outline",
    color: str | None = None,
    strokeWidth: float = 1.5,
    className: str = "",
    **props: Any,
) -> Element:
    if variant != "outline":
        raise ValueError(
            f"Pi has no {variant!r} variant; available: outline"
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
            <SvgLine x1={9} x2={9} y1={4} y2={20} />
            <SvgPath d="M4 7c0-1.7 1.3-3 3-3h13" />
            <SvgPath d="M18 20c-1.7 0-3-1.3-3-3V4" />
    </Svg>
    )


def PiSquare(
    size: int = 24,
    variant: str = "outline",
    color: str | None = None,
    strokeWidth: float = 1.5,
    className: str = "",
    **props: Any,
) -> Element:
    if variant != "outline":
        raise ValueError(
            f"PiSquare has no {variant!r} variant; available: outline"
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
            <SvgRect width={18} height={18} x={3} y={3} rx={2} />
            <SvgPath d="M7 7h10" />
            <SvgPath d="M10 7v10" />
            <SvgPath d="M16 17a2 2 0 0 1-2-2V7" />
    </Svg>
    )
