from __future__ import annotations

from typing import Any

from ruo import Element
from ruo.svg import Svg, SvgPath

__all__ = ["Snowflake"]


def Snowflake(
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
                <SvgPath d="m10 20-1.25-2.5L6 18" />
                <SvgPath d="M10 4 8.75 6.5 6 6" />
                <SvgPath d="m14 20 1.25-2.5L18 18" />
                <SvgPath d="m14 4 1.25 2.5L18 6" />
                <SvgPath d="m17 21-3-6h-4" />
                <SvgPath d="m17 3-3 6 1.5 3" />
                <SvgPath d="M2 12h6.5L10 9" />
                <SvgPath d="m20 10-1.5 2 1.5 2" />
                <SvgPath d="M22 12h-6.5L14 15" />
                <SvgPath d="m4 10 1.5 2L4 14" />
                <SvgPath d="m7 21 3-6-1.5-3" />
                <SvgPath d="m7 3 3 6h4" />
        </Svg>
        )
    if variant == "mini":
        size = 20
    if variant == "micro":
        size = 16
    if variant not in ("outline", "mini", "micro"):
        raise ValueError(
            f"Snowflake has no {variant!r} variant; available: outline, solid, mini, micro"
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
                <SvgPath d="m10 20-1.25-2.5L6 18" />
                <SvgPath d="M10 4 8.75 6.5 6 6" />
                <SvgPath d="m14 20 1.25-2.5L18 18" />
                <SvgPath d="m14 4 1.25 2.5L18 6" />
                <SvgPath d="m17 21-3-6h-4" />
                <SvgPath d="m17 3-3 6 1.5 3" />
                <SvgPath d="M2 12h6.5L10 9" />
                <SvgPath d="m20 10-1.5 2 1.5 2" />
                <SvgPath d="M22 12h-6.5L14 15" />
                <SvgPath d="m4 10 1.5 2L4 14" />
                <SvgPath d="m7 21 3-6-1.5-3" />
                <SvgPath d="m7 3 3 6h4" />
    </Svg>
    )
