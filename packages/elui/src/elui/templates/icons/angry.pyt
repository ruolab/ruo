from __future__ import annotations

from typing import Any

from ruo import Element
from ruo.svg import Svg, SvgCircle, SvgPath

__all__ = ["Angry"]


def Angry(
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
                <SvgPath d="M15 12v-1.584" />
                <SvgPath d="M17 10a5 5 0 0 0-3 1" />
                <SvgPath d="M7 10a5 5 0 0 1 3 1" />
                <SvgPath d="M9 12v-1.584" />
                <SvgPath d="M9 17a5 5 0 0 1 6.001 0" />
                <SvgCircle cx={12} cy={12} r={10} />
        </Svg>
        )
    if variant == "mini":
        size = 20
    if variant == "micro":
        size = 16
    if variant not in ("outline", "mini", "micro"):
        raise ValueError(
            f"Angry has no {variant!r} variant; available: outline, solid, mini, micro"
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
                <SvgPath d="M15 12v-1.584" />
                <SvgPath d="M17 10a5 5 0 0 0-3 1" />
                <SvgPath d="M7 10a5 5 0 0 1 3 1" />
                <SvgPath d="M9 12v-1.584" />
                <SvgPath d="M9 17a5 5 0 0 1 6.001 0" />
                <SvgCircle cx={12} cy={12} r={10} />
    </Svg>
    )
