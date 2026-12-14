from __future__ import annotations

from typing import Any

from ruo import Element
from ruo.svg import Svg, SvgPath, SvgRect

__all__ = ["Fullscreen"]


def Fullscreen(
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
                <SvgPath d="M3 7V5a2 2 0 0 1 2-2h2" />
                <SvgPath d="M17 3h2a2 2 0 0 1 2 2v2" />
                <SvgPath d="M21 17v2a2 2 0 0 1-2 2h-2" />
                <SvgPath d="M7 21H5a2 2 0 0 1-2-2v-2" />
                <SvgRect width={10} height={8} x={7} y={8} rx={1} />
        </Svg>
        )
    if variant == "mini":
        size = 20
    if variant == "micro":
        size = 16
    if variant not in ("outline", "mini", "micro"):
        raise ValueError(
            f"Fullscreen has no {variant!r} variant; available: outline, solid, mini, micro"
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
                <SvgPath d="M3 7V5a2 2 0 0 1 2-2h2" />
                <SvgPath d="M17 3h2a2 2 0 0 1 2 2v2" />
                <SvgPath d="M21 17v2a2 2 0 0 1-2 2h-2" />
                <SvgPath d="M7 21H5a2 2 0 0 1-2-2v-2" />
                <SvgRect width={10} height={8} x={7} y={8} rx={1} />
    </Svg>
    )
