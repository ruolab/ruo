from __future__ import annotations

from typing import Any

from ruo import Element
from ruo.svg import Svg, SvgPath

__all__ = ["Shuffle"]


def Shuffle(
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
                <SvgPath d="m18 14 4 4-4 4" />
                <SvgPath d="m18 2 4 4-4 4" />
                <SvgPath d="M2 18h1.973a4 4 0 0 0 3.3-1.7l5.454-8.6a4 4 0 0 1 3.3-1.7H22" />
                <SvgPath d="M2 6h1.972a4 4 0 0 1 3.6 2.2" />
                <SvgPath d="M22 18h-6.041a4 4 0 0 1-3.3-1.8l-.359-.45" />
        </Svg>
        )
    if variant == "mini":
        size = 20
    if variant == "micro":
        size = 16
    if variant not in ("outline", "mini", "micro"):
        raise ValueError(
            f"Shuffle has no {variant!r} variant; available: outline, solid, mini, micro"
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
                <SvgPath d="m18 14 4 4-4 4" />
                <SvgPath d="m18 2 4 4-4 4" />
                <SvgPath d="M2 18h1.973a4 4 0 0 0 3.3-1.7l5.454-8.6a4 4 0 0 1 3.3-1.7H22" />
                <SvgPath d="M2 6h1.972a4 4 0 0 1 3.6 2.2" />
                <SvgPath d="M22 18h-6.041a4 4 0 0 1-3.3-1.8l-.359-.45" />
    </Svg>
    )
