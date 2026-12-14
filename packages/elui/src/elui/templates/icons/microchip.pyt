from __future__ import annotations

from typing import Any

from ruo import Element
from ruo.svg import Svg, SvgPath, SvgRect

__all__ = ["Microchip"]


def Microchip(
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
                <SvgPath d="M10 12h4" />
                <SvgPath d="M10 17h4" />
                <SvgPath d="M10 7h4" />
                <SvgPath d="M18 12h2" />
                <SvgPath d="M18 18h2" />
                <SvgPath d="M18 6h2" />
                <SvgPath d="M4 12h2" />
                <SvgPath d="M4 18h2" />
                <SvgPath d="M4 6h2" />
                <SvgRect x={6} y={2} width={12} height={20} rx={2} />
        </Svg>
        )
    if variant == "mini":
        size = 20
    if variant == "micro":
        size = 16
    if variant not in ("outline", "mini", "micro"):
        raise ValueError(
            f"Microchip has no {variant!r} variant; available: outline, solid, mini, micro"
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
                <SvgPath d="M10 12h4" />
                <SvgPath d="M10 17h4" />
                <SvgPath d="M10 7h4" />
                <SvgPath d="M18 12h2" />
                <SvgPath d="M18 18h2" />
                <SvgPath d="M18 6h2" />
                <SvgPath d="M4 12h2" />
                <SvgPath d="M4 18h2" />
                <SvgPath d="M4 6h2" />
                <SvgRect x={6} y={2} width={12} height={20} rx={2} />
    </Svg>
    )
