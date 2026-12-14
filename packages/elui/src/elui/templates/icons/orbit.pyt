from __future__ import annotations

from typing import Any

from ruo import Element
from ruo.svg import Svg, SvgCircle, SvgPath

__all__ = ["Orbit"]


def Orbit(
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
                <SvgPath d="M20.341 6.484A10 10 0 0 1 10.266 21.85" />
                <SvgPath d="M3.659 17.516A10 10 0 0 1 13.74 2.152" />
                <SvgCircle cx={12} cy={12} r={3} />
                <SvgCircle cx={19} cy={5} r={2} />
                <SvgCircle cx={5} cy={19} r={2} />
        </Svg>
        )
    if variant == "mini":
        size = 20
    if variant == "micro":
        size = 16
    if variant not in ("outline", "mini", "micro"):
        raise ValueError(
            f"Orbit has no {variant!r} variant; available: outline, solid, mini, micro"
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
                <SvgPath d="M20.341 6.484A10 10 0 0 1 10.266 21.85" />
                <SvgPath d="M3.659 17.516A10 10 0 0 1 13.74 2.152" />
                <SvgCircle cx={12} cy={12} r={3} />
                <SvgCircle cx={19} cy={5} r={2} />
                <SvgCircle cx={5} cy={19} r={2} />
    </Svg>
    )
