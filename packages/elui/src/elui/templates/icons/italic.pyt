from __future__ import annotations

from typing import Any

from ruo import Element
from ruo.svg import Svg, SvgLine

__all__ = ["Italic"]


def Italic(
    size: int = 24,
    variant: str = "outline",
    color: str | None = None,
    strokeWidth: float = 1.5,
    className: str = "",
    **props: Any,
) -> Element:
    if variant == "solid":
        return (
            <Svg
                width={size}
                height={size}
                viewBox="0 0 24 24"
                fill={color or "currentColor"}
                stroke={color or "currentColor"}
                strokeWidth={1}
                strokeLinecap="round"
                strokeLinejoin="round"
                className={className}
                extraProps={props}
                style={{"cornerShape": "squircle"}}
            >
                <SvgLine x1={19} x2={10} y1={4} y2={4} />
                <SvgLine x1={14} x2={5} y1={20} y2={20} />
                <SvgLine x1={15} x2={9} y1={4} y2={20} />
        </Svg>
        )
    if variant == "mini":
        size = 20
    if variant == "micro":
        size = 16
    if variant not in ("outline", "mini", "micro"):
        raise ValueError(
            f"Italic has no {variant!r} variant; available: outline, solid, mini, micro"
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
                <SvgLine x1={19} x2={10} y1={4} y2={4} />
                <SvgLine x1={14} x2={5} y1={20} y2={20} />
                <SvgLine x1={15} x2={9} y1={4} y2={20} />
    </Svg>
    )
