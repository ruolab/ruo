from __future__ import annotations

from typing import Any

from ruo import Element
from ruo.svg import Svg, SvgPath

__all__ = ["Expand"]


def Expand(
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
                <SvgPath d="m15 15 6 6" />
                <SvgPath d="m15 9 6-6" />
                <SvgPath d="M21 16v5h-5" />
                <SvgPath d="M21 8V3h-5" />
                <SvgPath d="M3 16v5h5" />
                <SvgPath d="m3 21 6-6" />
                <SvgPath d="M3 8V3h5" />
                <SvgPath d="M9 9 3 3" />
        </Svg>
        )
    if variant == "mini":
        size = 20
    if variant == "micro":
        size = 16
    if variant not in ("outline", "mini", "micro"):
        raise ValueError(
            f"Expand has no {variant!r} variant; available: outline, solid, mini, micro"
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
                <SvgPath d="m15 15 6 6" />
                <SvgPath d="m15 9 6-6" />
                <SvgPath d="M21 16v5h-5" />
                <SvgPath d="M21 8V3h-5" />
                <SvgPath d="M3 16v5h5" />
                <SvgPath d="m3 21 6-6" />
                <SvgPath d="M3 8V3h5" />
                <SvgPath d="M9 9 3 3" />
    </Svg>
    )
