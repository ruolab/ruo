from __future__ import annotations

from typing import Any

from ruo import Element
from ruo.svg import Svg, SvgCircle, SvgPath

__all__ = ["Glasses"]


def Glasses(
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
                <SvgCircle cx={6} cy={15} r={4} />
                <SvgCircle cx={18} cy={15} r={4} />
                <SvgPath d="M14 15a2 2 0 0 0-2-2 2 2 0 0 0-2 2" />
                <SvgPath d="M2.5 13 5 7c.7-1.3 1.4-2 3-2" />
                <SvgPath d="M21.5 13 19 7c-.7-1.3-1.5-2-3-2" />
        </Svg>
        )
    if variant == "mini":
        size = 20
    if variant == "micro":
        size = 16
    if variant not in ("outline", "mini", "micro"):
        raise ValueError(
            f"Glasses has no {variant!r} variant; available: outline, solid, mini, micro"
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
                <SvgCircle cx={6} cy={15} r={4} />
                <SvgCircle cx={18} cy={15} r={4} />
                <SvgPath d="M14 15a2 2 0 0 0-2-2 2 2 0 0 0-2 2" />
                <SvgPath d="M2.5 13 5 7c.7-1.3 1.4-2 3-2" />
                <SvgPath d="M21.5 13 19 7c-.7-1.3-1.5-2-3-2" />
    </Svg>
    )
