from __future__ import annotations

from typing import Any

from ruo import Element
from ruo.svg import Svg, SvgLine, SvgPath

__all__ = ["Strikethrough"]


def Strikethrough(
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
                <SvgPath d="M16 4H9a3 3 0 0 0-2.83 4" />
                <SvgPath d="M14 12a4 4 0 0 1 0 8H6" />
                <SvgLine x1={4} x2={20} y1={12} y2={12} />
        </Svg>
        )
    if variant == "mini":
        size = 20
    if variant == "micro":
        size = 16
    if variant not in ("outline", "mini", "micro"):
        raise ValueError(
            f"Strikethrough has no {variant!r} variant; available: outline, solid, mini, micro"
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
                <SvgPath d="M16 4H9a3 3 0 0 0-2.83 4" />
                <SvgPath d="M14 12a4 4 0 0 1 0 8H6" />
                <SvgLine x1={4} x2={20} y1={12} y2={12} />
    </Svg>
    )
