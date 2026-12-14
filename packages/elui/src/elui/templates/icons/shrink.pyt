from __future__ import annotations

from typing import Any

from ruo import Element
from ruo.svg import Svg, SvgPath

__all__ = ["Shrink"]


def Shrink(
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
                <SvgPath d="m15 15 6 6m-6-6v4.8m0-4.8h4.8" />
                <SvgPath d="M9 19.8V15m0 0H4.2M9 15l-6 6" />
                <SvgPath d="M15 4.2V9m0 0h4.8M15 9l6-6" />
                <SvgPath d="M9 4.2V9m0 0H4.2M9 9 3 3" />
        </Svg>
        )
    if variant == "mini":
        size = 20
    if variant == "micro":
        size = 16
    if variant not in ("outline", "mini", "micro"):
        raise ValueError(
            f"Shrink has no {variant!r} variant; available: outline, solid, mini, micro"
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
                <SvgPath d="m15 15 6 6m-6-6v4.8m0-4.8h4.8" />
                <SvgPath d="M9 19.8V15m0 0H4.2M9 15l-6 6" />
                <SvgPath d="M15 4.2V9m0 0h4.8M15 9l6-6" />
                <SvgPath d="M9 4.2V9m0 0H4.2M9 9 3 3" />
    </Svg>
    )
