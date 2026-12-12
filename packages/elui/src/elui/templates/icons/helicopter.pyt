from __future__ import annotations

from typing import Any

from ruo import Element
from ruo.svg import Svg, SvgPath

__all__ = ["Helicopter"]


def Helicopter(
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
                <SvgPath d="M11 17v4" />
                <SvgPath d="M14 3v8a2 2 0 0 0 2 2h5.865" />
                <SvgPath d="M17 17v4" />
                <SvgPath d="M18 17a4 4 0 0 0 4-4 8 6 0 0 0-8-6 6 5 0 0 0-6 5v3a2 2 0 0 0 2 2z" />
                <SvgPath d="M2 10v5" />
                <SvgPath d="M6 3h16" />
                <SvgPath d="M7 21h14" />
                <SvgPath d="M8 13H2" />
        </Svg>
        )
    if variant == "mini":
        size = 20
    if variant == "micro":
        size = 16
    if variant not in ("outline", "mini", "micro"):
        raise ValueError(
            f"Helicopter has no {variant!r} variant; available: outline, solid, mini, micro"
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
                <SvgPath d="M11 17v4" />
                <SvgPath d="M14 3v8a2 2 0 0 0 2 2h5.865" />
                <SvgPath d="M17 17v4" />
                <SvgPath d="M18 17a4 4 0 0 0 4-4 8 6 0 0 0-8-6 6 5 0 0 0-6 5v3a2 2 0 0 0 2 2z" />
                <SvgPath d="M2 10v5" />
                <SvgPath d="M6 3h16" />
                <SvgPath d="M7 21h14" />
                <SvgPath d="M8 13H2" />
    </Svg>
    )
