from __future__ import annotations

from typing import Any

from ruo import Element
from ruo.svg import Svg, SvgPath

__all__ = ["Heater"]


def Heater(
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
                <SvgPath d="M11 8c2-3-2-3 0-6" />
                <SvgPath d="M15.5 8c2-3-2-3 0-6" />
                <SvgPath d="M6 10h.01" />
                <SvgPath d="M6 14h.01" />
                <SvgPath d="M10 16v-4" />
                <SvgPath d="M14 16v-4" />
                <SvgPath d="M18 16v-4" />
                <SvgPath d="M20 6a2 2 0 0 1 2 2v10a2 2 0 0 1-2 2H4a2 2 0 0 1-2-2V8a2 2 0 0 1 2-2h3" />
                <SvgPath d="M5 20v2" />
                <SvgPath d="M19 20v2" />
        </Svg>
        )
    if variant == "mini":
        size = 20
    if variant == "micro":
        size = 16
    if variant not in ("outline", "mini", "micro"):
        raise ValueError(
            f"Heater has no {variant!r} variant; available: outline, solid, mini, micro"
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
                <SvgPath d="M11 8c2-3-2-3 0-6" />
                <SvgPath d="M15.5 8c2-3-2-3 0-6" />
                <SvgPath d="M6 10h.01" />
                <SvgPath d="M6 14h.01" />
                <SvgPath d="M10 16v-4" />
                <SvgPath d="M14 16v-4" />
                <SvgPath d="M18 16v-4" />
                <SvgPath d="M20 6a2 2 0 0 1 2 2v10a2 2 0 0 1-2 2H4a2 2 0 0 1-2-2V8a2 2 0 0 1 2-2h3" />
                <SvgPath d="M5 20v2" />
                <SvgPath d="M19 20v2" />
    </Svg>
    )
