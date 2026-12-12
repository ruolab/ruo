from __future__ import annotations

from typing import Any

from ruo import Element
from ruo.svg import Svg, SvgLine

__all__ = ["Hash"]


def Hash(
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
                <SvgLine x1={4} x2={20} y1={9} y2={9} />
                <SvgLine x1={4} x2={20} y1={15} y2={15} />
                <SvgLine x1={10} x2={8} y1={3} y2={21} />
                <SvgLine x1={16} x2={14} y1={3} y2={21} />
        </Svg>
        )
    if variant == "mini":
        size = 20
    if variant == "micro":
        size = 16
    if variant not in ("outline", "mini", "micro"):
        raise ValueError(
            f"Hash has no {variant!r} variant; available: outline, solid, mini, micro"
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
                <SvgLine x1={4} x2={20} y1={9} y2={9} />
                <SvgLine x1={4} x2={20} y1={15} y2={15} />
                <SvgLine x1={10} x2={8} y1={3} y2={21} />
                <SvgLine x1={16} x2={14} y1={3} y2={21} />
    </Svg>
    )
