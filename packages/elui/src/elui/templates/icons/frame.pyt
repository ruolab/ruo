from __future__ import annotations

from typing import Any

from ruo import Element
from ruo.svg import Svg, SvgLine

__all__ = ["Frame"]


def Frame(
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
                <SvgLine x1={22} x2={2} y1={6} y2={6} />
                <SvgLine x1={22} x2={2} y1={18} y2={18} />
                <SvgLine x1={6} x2={6} y1={2} y2={22} />
                <SvgLine x1={18} x2={18} y1={2} y2={22} />
        </Svg>
        )
    if variant == "mini":
        size = 20
    if variant == "micro":
        size = 16
    if variant not in ("outline", "mini", "micro"):
        raise ValueError(
            f"Frame has no {variant!r} variant; available: outline, solid, mini, micro"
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
                <SvgLine x1={22} x2={2} y1={6} y2={6} />
                <SvgLine x1={22} x2={2} y1={18} y2={18} />
                <SvgLine x1={6} x2={6} y1={2} y2={22} />
                <SvgLine x1={18} x2={18} y1={2} y2={22} />
    </Svg>
    )
