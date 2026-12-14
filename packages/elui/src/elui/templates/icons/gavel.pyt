from __future__ import annotations

from typing import Any

from ruo import Element
from ruo.svg import Svg, SvgPath

__all__ = ["Gavel"]


def Gavel(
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
                <SvgPath d="m14 13-8.381 8.38a1 1 0 0 1-3.001-3l8.384-8.381" />
                <SvgPath d="m16 16 6-6" />
                <SvgPath d="m21.5 10.5-8-8" />
                <SvgPath d="m8 8 6-6" />
                <SvgPath d="m8.5 7.5 8 8" />
        </Svg>
        )
    if variant == "mini":
        size = 20
    if variant == "micro":
        size = 16
    if variant not in ("outline", "mini", "micro"):
        raise ValueError(
            f"Gavel has no {variant!r} variant; available: outline, solid, mini, micro"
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
                <SvgPath d="m14 13-8.381 8.38a1 1 0 0 1-3.001-3l8.384-8.381" />
                <SvgPath d="m16 16 6-6" />
                <SvgPath d="m21.5 10.5-8-8" />
                <SvgPath d="m8 8 6-6" />
                <SvgPath d="m8.5 7.5 8 8" />
    </Svg>
    )
