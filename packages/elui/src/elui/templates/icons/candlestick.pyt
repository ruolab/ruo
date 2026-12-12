from __future__ import annotations

from typing import Any

from ruo import Element
from ruo.svg import Svg, SvgPath, SvgRect

__all__ = ["CandlestickChart"]


def CandlestickChart(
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
                <SvgPath d="M9 5v4" />
                <SvgRect width={4} height={6} x={7} y={9} rx={1} />
                <SvgPath d="M9 15v2" />
                <SvgPath d="M17 3v2" />
                <SvgRect width={4} height={8} x={15} y={5} rx={1} />
                <SvgPath d="M17 13v3" />
                <SvgPath d="M3 3v16a2 2 0 0 0 2 2h16" />
        </Svg>
        )
    if variant == "mini":
        size = 20
    if variant == "micro":
        size = 16
    if variant not in ("outline", "mini", "micro"):
        raise ValueError(
            f"CandlestickChart has no {variant!r} variant; available: outline, solid, mini, micro"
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
                <SvgPath d="M9 5v4" />
                <SvgRect width={4} height={6} x={7} y={9} rx={1} />
                <SvgPath d="M9 15v2" />
                <SvgPath d="M17 3v2" />
                <SvgRect width={4} height={8} x={15} y={5} rx={1} />
                <SvgPath d="M17 13v3" />
                <SvgPath d="M3 3v16a2 2 0 0 0 2 2h16" />
    </Svg>
    )
