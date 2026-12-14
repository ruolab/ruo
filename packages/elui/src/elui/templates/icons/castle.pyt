from __future__ import annotations

from typing import Any

from ruo import Element
from ruo.svg import Svg, SvgPath

__all__ = ["Castle"]


def Castle(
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
                <SvgPath d="M10 5V3" />
                <SvgPath d="M14 5V3" />
                <SvgPath d="M15 21v-3a3 3 0 0 0-6 0v3" />
                <SvgPath d="M18 3v8" />
                <SvgPath d="M18 5H6" />
                <SvgPath d="M22 11H2" />
                <SvgPath d="M22 9v10a2 2 0 0 1-2 2H4a2 2 0 0 1-2-2V9" />
                <SvgPath d="M6 3v8" />
        </Svg>
        )
    if variant == "mini":
        size = 20
    if variant == "micro":
        size = 16
    if variant not in ("outline", "mini", "micro"):
        raise ValueError(
            f"Castle has no {variant!r} variant; available: outline, solid, mini, micro"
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
                <SvgPath d="M10 5V3" />
                <SvgPath d="M14 5V3" />
                <SvgPath d="M15 21v-3a3 3 0 0 0-6 0v3" />
                <SvgPath d="M18 3v8" />
                <SvgPath d="M18 5H6" />
                <SvgPath d="M22 11H2" />
                <SvgPath d="M22 9v10a2 2 0 0 1-2 2H4a2 2 0 0 1-2-2V9" />
                <SvgPath d="M6 3v8" />
    </Svg>
    )
