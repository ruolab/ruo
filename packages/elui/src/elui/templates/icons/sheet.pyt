from __future__ import annotations

from typing import Any

from ruo import Element
from ruo.svg import Svg, SvgLine, SvgRect

__all__ = ["Sheet"]


def Sheet(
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
                <SvgRect width={18} height={18} x={3} y={3} rx={2} ry={2} />
                <SvgLine x1={3} x2={21} y1={9} y2={9} />
                <SvgLine x1={3} x2={21} y1={15} y2={15} />
                <SvgLine x1={9} x2={9} y1={9} y2={21} />
                <SvgLine x1={15} x2={15} y1={9} y2={21} />
        </Svg>
        )
    if variant == "mini":
        size = 20
    if variant == "micro":
        size = 16
    if variant not in ("outline", "mini", "micro"):
        raise ValueError(
            f"Sheet has no {variant!r} variant; available: outline, solid, mini, micro"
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
                <SvgRect width={18} height={18} x={3} y={3} rx={2} ry={2} />
                <SvgLine x1={3} x2={21} y1={9} y2={9} />
                <SvgLine x1={3} x2={21} y1={15} y2={15} />
                <SvgLine x1={9} x2={9} y1={9} y2={21} />
                <SvgLine x1={15} x2={15} y1={9} y2={21} />
    </Svg>
    )
