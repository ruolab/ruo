from __future__ import annotations

from typing import Any

from ruo import Element
from ruo.svg import Svg, SvgCircle, SvgPath

__all__ = ["Birdhouse"]


def Birdhouse(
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
                <SvgPath d="M12 18v4" />
                <SvgPath d="m17 18 1.956-11.468" />
                <SvgPath d="m3 8 7.82-5.615a2 2 0 0 1 2.36 0L21 8" />
                <SvgPath d="M4 18h16" />
                <SvgPath d="M7 18 5.044 6.532" />
                <SvgCircle cx={12} cy={10} r={2} />
        </Svg>
        )
    if variant == "mini":
        size = 20
    if variant == "micro":
        size = 16
    if variant not in ("outline", "mini", "micro"):
        raise ValueError(
            f"Birdhouse has no {variant!r} variant; available: outline, solid, mini, micro"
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
                <SvgPath d="M12 18v4" />
                <SvgPath d="m17 18 1.956-11.468" />
                <SvgPath d="m3 8 7.82-5.615a2 2 0 0 1 2.36 0L21 8" />
                <SvgPath d="M4 18h16" />
                <SvgPath d="M7 18 5.044 6.532" />
                <SvgCircle cx={12} cy={10} r={2} />
    </Svg>
    )
