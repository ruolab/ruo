from __future__ import annotations

from typing import Any

from ruo import Element
from ruo.svg import Svg, SvgCircle, SvgPath, SvgRect

__all__ = ["BaggageClaim"]


def BaggageClaim(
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
                <SvgPath d="M22 18H6a2 2 0 0 1-2-2V7a2 2 0 0 0-2-2" />
                <SvgPath d="M17 14V4a2 2 0 0 0-2-2h-1a2 2 0 0 0-2 2v10" />
                <SvgRect width={13} height={8} x={8} y={6} rx={1} />
                <SvgCircle cx={18} cy={20} r={2} />
                <SvgCircle cx={9} cy={20} r={2} />
        </Svg>
        )
    if variant == "mini":
        size = 20
    if variant == "micro":
        size = 16
    if variant not in ("outline", "mini", "micro"):
        raise ValueError(
            f"BaggageClaim has no {variant!r} variant; available: outline, solid, mini, micro"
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
                <SvgPath d="M22 18H6a2 2 0 0 1-2-2V7a2 2 0 0 0-2-2" />
                <SvgPath d="M17 14V4a2 2 0 0 0-2-2h-1a2 2 0 0 0-2 2v10" />
                <SvgRect width={13} height={8} x={8} y={6} rx={1} />
                <SvgCircle cx={18} cy={20} r={2} />
                <SvgCircle cx={9} cy={20} r={2} />
    </Svg>
    )
