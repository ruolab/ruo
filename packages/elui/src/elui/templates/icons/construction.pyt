from __future__ import annotations

from typing import Any

from ruo import Element
from ruo.svg import Svg, SvgPath, SvgRect

__all__ = ["Construction"]


def Construction(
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
                <SvgRect x={2} y={6} width={20} height={8} rx={1} />
                <SvgPath d="M17 14v7" />
                <SvgPath d="M7 14v7" />
                <SvgPath d="M17 3v3" />
                <SvgPath d="M7 3v3" />
                <SvgPath d="M10 14 2.3 6.3" />
                <SvgPath d="m14 6 7.7 7.7" />
                <SvgPath d="m8 6 8 8" />
        </Svg>
        )
    if variant == "mini":
        size = 20
    if variant == "micro":
        size = 16
    if variant not in ("outline", "mini", "micro"):
        raise ValueError(
            f"Construction has no {variant!r} variant; available: outline, solid, mini, micro"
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
                <SvgRect x={2} y={6} width={20} height={8} rx={1} />
                <SvgPath d="M17 14v7" />
                <SvgPath d="M7 14v7" />
                <SvgPath d="M17 3v3" />
                <SvgPath d="M7 3v3" />
                <SvgPath d="M10 14 2.3 6.3" />
                <SvgPath d="m14 6 7.7 7.7" />
                <SvgPath d="m8 6 8 8" />
    </Svg>
    )
