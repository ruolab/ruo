from __future__ import annotations

from typing import Any

from ruo import Element
from ruo.svg import Svg, SvgPath

__all__ = ["RockingChair"]


def RockingChair(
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
                <SvgPath d="m15 13 3.708 7.416" />
                <SvgPath d="M3 19a15 15 0 0 0 18 0" />
                <SvgPath d="m3 2 3.21 9.633A2 2 0 0 0 8.109 13H18" />
                <SvgPath d="m9 13-3.708 7.416" />
        </Svg>
        )
    if variant == "mini":
        size = 20
    if variant == "micro":
        size = 16
    if variant not in ("outline", "mini", "micro"):
        raise ValueError(
            f"RockingChair has no {variant!r} variant; available: outline, solid, mini, micro"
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
                <SvgPath d="m15 13 3.708 7.416" />
                <SvgPath d="M3 19a15 15 0 0 0 18 0" />
                <SvgPath d="m3 2 3.21 9.633A2 2 0 0 0 8.109 13H18" />
                <SvgPath d="m9 13-3.708 7.416" />
    </Svg>
    )
