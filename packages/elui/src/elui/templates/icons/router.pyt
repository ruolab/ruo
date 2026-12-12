from __future__ import annotations

from typing import Any

from ruo import Element
from ruo.svg import Svg, SvgPath, SvgRect

__all__ = ["Router"]


def Router(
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
                <SvgRect width={20} height={8} x={2} y={14} rx={2} />
                <SvgPath d="M6.01 18H6" />
                <SvgPath d="M10.01 18H10" />
                <SvgPath d="M15 10v4" />
                <SvgPath d="M17.84 7.17a4 4 0 0 0-5.66 0" />
                <SvgPath d="M20.66 4.34a8 8 0 0 0-11.31 0" />
        </Svg>
        )
    if variant == "mini":
        size = 20
    if variant == "micro":
        size = 16
    if variant not in ("outline", "mini", "micro"):
        raise ValueError(
            f"Router has no {variant!r} variant; available: outline, solid, mini, micro"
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
                <SvgRect width={20} height={8} x={2} y={14} rx={2} />
                <SvgPath d="M6.01 18H6" />
                <SvgPath d="M10.01 18H10" />
                <SvgPath d="M15 10v4" />
                <SvgPath d="M17.84 7.17a4 4 0 0 0-5.66 0" />
                <SvgPath d="M20.66 4.34a8 8 0 0 0-11.31 0" />
    </Svg>
    )
