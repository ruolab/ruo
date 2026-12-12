from __future__ import annotations

from typing import Any

from ruo import Element
from ruo.svg import Svg, SvgPath

__all__ = ["Elevator"]


def Elevator(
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
                <SvgPath d="m18 10 2-2 2 2" />
                <SvgPath d="m18 14 2 2 2-2" />
                <SvgPath d="M2 19h14" />
                <SvgPath d="M4 19V7a2 2 0 0 1 2-2h6a2 2 0 0 1 2 2v12" />
                <SvgPath d="M9 5v14" />
        </Svg>
        )
    if variant == "mini":
        size = 20
    if variant == "micro":
        size = 16
    if variant not in ("outline", "mini", "micro"):
        raise ValueError(
            f"Elevator has no {variant!r} variant; available: outline, solid, mini, micro"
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
                <SvgPath d="m18 10 2-2 2 2" />
                <SvgPath d="m18 14 2 2 2-2" />
                <SvgPath d="M2 19h14" />
                <SvgPath d="M4 19V7a2 2 0 0 1 2-2h6a2 2 0 0 1 2 2v12" />
                <SvgPath d="M9 5v14" />
    </Svg>
    )
