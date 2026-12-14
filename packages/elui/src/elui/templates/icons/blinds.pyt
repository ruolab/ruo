from __future__ import annotations

from typing import Any

from ruo import Element
from ruo.svg import Svg, SvgCircle, SvgPath

__all__ = ["Blinds"]


def Blinds(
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
                <SvgPath d="M3 3h18" />
                <SvgPath d="M20 7H8" />
                <SvgPath d="M20 11H8" />
                <SvgPath d="M10 19h10" />
                <SvgPath d="M8 15h12" />
                <SvgPath d="M4 3v14" />
                <SvgCircle cx={4} cy={19} r={2} />
        </Svg>
        )
    if variant == "mini":
        size = 20
    if variant == "micro":
        size = 16
    if variant not in ("outline", "mini", "micro"):
        raise ValueError(
            f"Blinds has no {variant!r} variant; available: outline, solid, mini, micro"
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
                <SvgPath d="M3 3h18" />
                <SvgPath d="M20 7H8" />
                <SvgPath d="M20 11H8" />
                <SvgPath d="M10 19h10" />
                <SvgPath d="M8 15h12" />
                <SvgPath d="M4 3v14" />
                <SvgCircle cx={4} cy={19} r={2} />
    </Svg>
    )
