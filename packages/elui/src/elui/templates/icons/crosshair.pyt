from __future__ import annotations

from typing import Any

from ruo import Element
from ruo.svg import Svg, SvgCircle, SvgLine

__all__ = ["Crosshair"]


def Crosshair(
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
                <SvgCircle cx={12} cy={12} r={10} />
                <SvgLine x1={22} x2={18} y1={12} y2={12} />
                <SvgLine x1={6} x2={2} y1={12} y2={12} />
                <SvgLine x1={12} x2={12} y1={6} y2={2} />
                <SvgLine x1={12} x2={12} y1={22} y2={18} />
        </Svg>
        )
    if variant == "mini":
        size = 20
    if variant == "micro":
        size = 16
    if variant not in ("outline", "mini", "micro"):
        raise ValueError(
            f"Crosshair has no {variant!r} variant; available: outline, solid, mini, micro"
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
                <SvgCircle cx={12} cy={12} r={10} />
                <SvgLine x1={22} x2={18} y1={12} y2={12} />
                <SvgLine x1={6} x2={2} y1={12} y2={12} />
                <SvgLine x1={12} x2={12} y1={6} y2={2} />
                <SvgLine x1={12} x2={12} y1={22} y2={18} />
    </Svg>
    )
