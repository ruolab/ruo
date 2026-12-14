from __future__ import annotations

from typing import Any

from ruo import Element
from ruo.svg import Svg, SvgCircle, SvgPath

__all__ = ["Bubbles"]


def Bubbles(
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
                <SvgPath d="M7.001 15.085A1.5 1.5 0 0 1 9 16.5" />
                <SvgCircle cx={18.5} cy={8.5} r={3.5} />
                <SvgCircle cx={7.5} cy={16.5} r={5.5} />
                <SvgCircle cx={7.5} cy={4.5} r={2.5} />
        </Svg>
        )
    if variant == "mini":
        size = 20
    if variant == "micro":
        size = 16
    if variant not in ("outline", "mini", "micro"):
        raise ValueError(
            f"Bubbles has no {variant!r} variant; available: outline, solid, mini, micro"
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
                <SvgPath d="M7.001 15.085A1.5 1.5 0 0 1 9 16.5" />
                <SvgCircle cx={18.5} cy={8.5} r={3.5} />
                <SvgCircle cx={7.5} cy={16.5} r={5.5} />
                <SvgCircle cx={7.5} cy={4.5} r={2.5} />
    </Svg>
    )
