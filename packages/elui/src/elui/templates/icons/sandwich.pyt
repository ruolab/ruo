from __future__ import annotations

from typing import Any

from ruo import Element
from ruo.svg import Svg, SvgPath, SvgRect

__all__ = ["Sandwich"]


def Sandwich(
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
                <SvgPath d="m2.37 11.223 8.372-6.777a2 2 0 0 1 2.516 0l8.371 6.777" />
                <SvgPath d="M21 15a1 1 0 0 1 1 1v2a1 1 0 0 1-1 1h-5.25" />
                <SvgPath d="M3 15a1 1 0 0 0-1 1v2a1 1 0 0 0 1 1h9" />
                <SvgPath d="m6.67 15 6.13 4.6a2 2 0 0 0 2.8-.4l3.15-4.2" />
                <SvgRect width={20} height={4} x={2} y={11} rx={1} />
        </Svg>
        )
    if variant == "mini":
        size = 20
    if variant == "micro":
        size = 16
    if variant not in ("outline", "mini", "micro"):
        raise ValueError(
            f"Sandwich has no {variant!r} variant; available: outline, solid, mini, micro"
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
                <SvgPath d="m2.37 11.223 8.372-6.777a2 2 0 0 1 2.516 0l8.371 6.777" />
                <SvgPath d="M21 15a1 1 0 0 1 1 1v2a1 1 0 0 1-1 1h-5.25" />
                <SvgPath d="M3 15a1 1 0 0 0-1 1v2a1 1 0 0 0 1 1h9" />
                <SvgPath d="m6.67 15 6.13 4.6a2 2 0 0 0 2.8-.4l3.15-4.2" />
                <SvgRect width={20} height={4} x={2} y={11} rx={1} />
    </Svg>
    )
