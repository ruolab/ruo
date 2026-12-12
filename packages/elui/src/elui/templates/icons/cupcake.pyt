from __future__ import annotations

from typing import Any

from ruo import Element
from ruo.svg import Svg, SvgCircle, SvgPath

__all__ = ["Cupcake"]


def Cupcake(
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
                <SvgPath d="M12 22v-9" />
                <SvgPath d="M14 4h1a3 3 0 0 1 3 3l-.004.125A4 4 0 0 1 21 11v2" />
                <SvgPath d="m15.5 22 1.5-9" />
                <SvgPath d="M21 13a1 1 0 0 1 .919 1.394l-2.74 6.394A2 2 0 0 1 17.34 22H6.659a2 2 0 0 1-1.838-1.212l-2.74-6.394A1 1 0 0 1 3 13z" />
                <SvgPath d="M3 13v-2a4 4 0 0 1 3.003-3.875L6 7a3 3 0 0 1 3-3h1" />
                <SvgPath d="M8.5 22 7 13" />
                <SvgCircle cx={12} cy={4} r={2} />
        </Svg>
        )
    if variant == "mini":
        size = 20
    if variant == "micro":
        size = 16
    if variant not in ("outline", "mini", "micro"):
        raise ValueError(
            f"Cupcake has no {variant!r} variant; available: outline, solid, mini, micro"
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
                <SvgPath d="M12 22v-9" />
                <SvgPath d="M14 4h1a3 3 0 0 1 3 3l-.004.125A4 4 0 0 1 21 11v2" />
                <SvgPath d="m15.5 22 1.5-9" />
                <SvgPath d="M21 13a1 1 0 0 1 .919 1.394l-2.74 6.394A2 2 0 0 1 17.34 22H6.659a2 2 0 0 1-1.838-1.212l-2.74-6.394A1 1 0 0 1 3 13z" />
                <SvgPath d="M3 13v-2a4 4 0 0 1 3.003-3.875L6 7a3 3 0 0 1 3-3h1" />
                <SvgPath d="M8.5 22 7 13" />
                <SvgCircle cx={12} cy={4} r={2} />
    </Svg>
    )
