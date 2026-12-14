from __future__ import annotations

from typing import Any

from ruo import Element
from ruo.svg import Svg, SvgCircle, SvgPath

__all__ = ["Baseball"]


def Baseball(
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
                <SvgCircle cx={12} cy={12} r={10} />
                <SvgPath d="M2 12A10 10 0 0 0 12 2" />
                <SvgPath d="M22 12a10 10 0 0 0-10 10" />
                <SvgPath d="m11.5 8.5-2-2" />
                <SvgPath d="m14.5 17.5-2-2" />
                <SvgPath d="m17.5 14.5-2-2" />
                <SvgPath d="m8.5 11.5-2-2" />
        </Svg>
        )
    if variant == "mini":
        size = 20
    if variant == "micro":
        size = 16
    if variant not in ("outline", "mini", "micro"):
        raise ValueError(
            f"Baseball has no {variant!r} variant; available: outline, solid, mini, micro"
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
                <SvgCircle cx={12} cy={12} r={10} />
                <SvgPath d="M2 12A10 10 0 0 0 12 2" />
                <SvgPath d="M22 12a10 10 0 0 0-10 10" />
                <SvgPath d="m11.5 8.5-2-2" />
                <SvgPath d="m14.5 17.5-2-2" />
                <SvgPath d="m17.5 14.5-2-2" />
                <SvgPath d="m8.5 11.5-2-2" />
    </Svg>
    )
