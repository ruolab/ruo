from __future__ import annotations

from typing import Any

from ruo import Element
from ruo.svg import Svg, SvgLine, SvgPath

__all__ = ["Variable"]


def Variable(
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
                <SvgPath d="M8 21s-4-3-4-9 4-9 4-9" />
                <SvgPath d="M16 3s4 3 4 9-4 9-4 9" />
                <SvgLine x1={15} x2={9} y1={9} y2={15} />
                <SvgLine x1={9} x2={15} y1={9} y2={15} />
        </Svg>
        )
    if variant == "mini":
        size = 20
    if variant == "micro":
        size = 16
    if variant not in ("outline", "mini", "micro"):
        raise ValueError(
            f"Variable has no {variant!r} variant; available: outline, solid, mini, micro"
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
                <SvgPath d="M8 21s-4-3-4-9 4-9 4-9" />
                <SvgPath d="M16 3s4 3 4 9-4 9-4 9" />
                <SvgLine x1={15} x2={9} y1={9} y2={15} />
                <SvgLine x1={9} x2={15} y1={9} y2={15} />
    </Svg>
    )
