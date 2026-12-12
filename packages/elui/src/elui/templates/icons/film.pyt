from __future__ import annotations

from typing import Any

from ruo import Element
from ruo.svg import Svg, SvgPath, SvgRect

__all__ = ["Film"]


def Film(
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
                <SvgRect width={18} height={18} x={3} y={3} rx={2} />
                <SvgPath d="M7 3v18" />
                <SvgPath d="M3 7.5h4" />
                <SvgPath d="M3 12h18" />
                <SvgPath d="M3 16.5h4" />
                <SvgPath d="M17 3v18" />
                <SvgPath d="M17 7.5h4" />
                <SvgPath d="M17 16.5h4" />
        </Svg>
        )
    if variant == "mini":
        size = 20
    if variant == "micro":
        size = 16
    if variant not in ("outline", "mini", "micro"):
        raise ValueError(
            f"Film has no {variant!r} variant; available: outline, solid, mini, micro"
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
                <SvgRect width={18} height={18} x={3} y={3} rx={2} />
                <SvgPath d="M7 3v18" />
                <SvgPath d="M3 7.5h4" />
                <SvgPath d="M3 12h18" />
                <SvgPath d="M3 16.5h4" />
                <SvgPath d="M17 3v18" />
                <SvgPath d="M17 7.5h4" />
                <SvgPath d="M17 16.5h4" />
    </Svg>
    )
