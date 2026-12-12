from __future__ import annotations

from typing import Any

from ruo import Element
from ruo.svg import Svg, SvgPath

__all__ = ["Laser"]


def Laser(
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
                <SvgPath d="m13 8 .95-.95" />
                <SvgPath d="M13.95 16.95 13 16" />
                <SvgPath d="M22 12h-9" />
                <SvgPath d="M4 12H2" />
                <SvgPath d="M4.05 16.95 5 16" />
                <SvgPath d="m5 8-.95-.95" />
                <SvgPath d="M9 12h.01" />
                <SvgPath d="M9 19v-2" />
                <SvgPath d="M9 7V5" />
        </Svg>
        )
    if variant == "mini":
        size = 20
    if variant == "micro":
        size = 16
    if variant not in ("outline", "mini", "micro"):
        raise ValueError(
            f"Laser has no {variant!r} variant; available: outline, solid, mini, micro"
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
                <SvgPath d="m13 8 .95-.95" />
                <SvgPath d="M13.95 16.95 13 16" />
                <SvgPath d="M22 12h-9" />
                <SvgPath d="M4 12H2" />
                <SvgPath d="M4.05 16.95 5 16" />
                <SvgPath d="m5 8-.95-.95" />
                <SvgPath d="M9 12h.01" />
                <SvgPath d="M9 19v-2" />
                <SvgPath d="M9 7V5" />
    </Svg>
    )
