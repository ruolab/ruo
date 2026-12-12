from __future__ import annotations

from typing import Any

from ruo import Element
from ruo.svg import Svg, SvgCircle, SvgPath

__all__ = ["Basketball"]


def Basketball(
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
                <SvgPath d="M19 4.9 5 19.1" />
                <SvgPath d="M2 12A10 10 0 0 0 12 2" />
                <SvgPath d="M22 12a10 10 0 0 0-10 10" />
                <SvgPath d="m5 4.9 14 14.2" />
                <SvgCircle cx={12} cy={12} r={10} />
        </Svg>
        )
    if variant == "mini":
        size = 20
    if variant == "micro":
        size = 16
    if variant not in ("outline", "mini", "micro"):
        raise ValueError(
            f"Basketball has no {variant!r} variant; available: outline, solid, mini, micro"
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
                <SvgPath d="M19 4.9 5 19.1" />
                <SvgPath d="M2 12A10 10 0 0 0 12 2" />
                <SvgPath d="M22 12a10 10 0 0 0-10 10" />
                <SvgPath d="m5 4.9 14 14.2" />
                <SvgCircle cx={12} cy={12} r={10} />
    </Svg>
    )
