from __future__ import annotations

from typing import Any

from ruo import Element
from ruo.svg import Svg, SvgCircle, SvgPath

__all__ = ["Diameter"]


def Diameter(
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
                <SvgCircle cx={19} cy={19} r={2} />
                <SvgCircle cx={5} cy={5} r={2} />
                <SvgPath d="M6.48 3.66a10 10 0 0 1 13.86 13.86" />
                <SvgPath d="m6.41 6.41 11.18 11.18" />
                <SvgPath d="M3.66 6.48a10 10 0 0 0 13.86 13.86" />
        </Svg>
        )
    if variant == "mini":
        size = 20
    if variant == "micro":
        size = 16
    if variant not in ("outline", "mini", "micro"):
        raise ValueError(
            f"Diameter has no {variant!r} variant; available: outline, solid, mini, micro"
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
                <SvgCircle cx={19} cy={19} r={2} />
                <SvgCircle cx={5} cy={5} r={2} />
                <SvgPath d="M6.48 3.66a10 10 0 0 1 13.86 13.86" />
                <SvgPath d="m6.41 6.41 11.18 11.18" />
                <SvgPath d="M3.66 6.48a10 10 0 0 0 13.86 13.86" />
    </Svg>
    )
