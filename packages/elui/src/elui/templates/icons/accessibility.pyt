from __future__ import annotations

from typing import Any

from ruo import Element
from ruo.svg import Svg, SvgCircle, SvgPath

__all__ = ["Accessibility"]


def Accessibility(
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
                <SvgPath d="M13.76 17.5a5 5 0 0 0-6.88-6" />
                <SvgPath d="M18 19v-5.78a1 1 0 0 0-1.196-.98L13 13" />
                <SvgPath d="M4.24 14.5a5 5 0 0 0 6.88 6" />
                <SvgPath d="m5 8 2.527-2.527a1 1 0 0 1 1.091-.215l4.802 2a.5.5 0 0 1 .215.753L11.14 11.5" />
                <SvgCircle cx={16} cy={4} r={1} fill="currentColor" />
        </Svg>
        )
    if variant == "mini":
        size = 20
    if variant == "micro":
        size = 16
    if variant not in ("outline", "mini", "micro"):
        raise ValueError(
            f"Accessibility has no {variant!r} variant; available: outline, solid, mini, micro"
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
                <SvgPath d="M13.76 17.5a5 5 0 0 0-6.88-6" />
                <SvgPath d="M18 19v-5.78a1 1 0 0 0-1.196-.98L13 13" />
                <SvgPath d="M4.24 14.5a5 5 0 0 0 6.88 6" />
                <SvgPath d="m5 8 2.527-2.527a1 1 0 0 1 1.091-.215l4.802 2a.5.5 0 0 1 .215.753L11.14 11.5" />
                <SvgCircle cx={16} cy={4} r={1} fill="currentColor" />
    </Svg>
    )
