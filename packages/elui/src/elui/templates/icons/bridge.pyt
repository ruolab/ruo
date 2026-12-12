from __future__ import annotations

from typing import Any

from ruo import Element
from ruo.svg import Svg, SvgPath

__all__ = ["Bridge"]


def Bridge(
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
                <SvgPath d="M10 9.728V16" />
                <SvgPath d="M14 9.728V16" />
                <SvgPath d="M18 20V4" />
                <SvgPath d="m22 11-4-4A7.5 7.5 0 0 1 6 7l-4 4" />
                <SvgPath d="M22 16H2" />
                <SvgPath d="M6 20V4" />
        </Svg>
        )
    if variant == "mini":
        size = 20
    if variant == "micro":
        size = 16
    if variant not in ("outline", "mini", "micro"):
        raise ValueError(
            f"Bridge has no {variant!r} variant; available: outline, solid, mini, micro"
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
                <SvgPath d="M10 9.728V16" />
                <SvgPath d="M14 9.728V16" />
                <SvgPath d="M18 20V4" />
                <SvgPath d="m22 11-4-4A7.5 7.5 0 0 1 6 7l-4 4" />
                <SvgPath d="M22 16H2" />
                <SvgPath d="M6 20V4" />
    </Svg>
    )
