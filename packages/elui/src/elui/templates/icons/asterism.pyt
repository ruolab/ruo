from __future__ import annotations

from typing import Any

from ruo import Element
from ruo.svg import Svg, SvgPath

__all__ = ["Asterism"]


def Asterism(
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
                <SvgPath d="M12 2v8" />
                <SvgPath d="m14.5 15 7 4" />
                <SvgPath d="m14.5 19 7-4" />
                <SvgPath d="M18 13v8" />
                <SvgPath d="m2.5 15 7 4" />
                <SvgPath d="m2.5 19 7-4" />
                <SvgPath d="M6 13v8" />
                <SvgPath d="m8.5 4 7 4" />
                <SvgPath d="m8.5 8 7-4" />
        </Svg>
        )
    if variant == "mini":
        size = 20
    if variant == "micro":
        size = 16
    if variant not in ("outline", "mini", "micro"):
        raise ValueError(
            f"Asterism has no {variant!r} variant; available: outline, solid, mini, micro"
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
                <SvgPath d="M12 2v8" />
                <SvgPath d="m14.5 15 7 4" />
                <SvgPath d="m14.5 19 7-4" />
                <SvgPath d="M18 13v8" />
                <SvgPath d="m2.5 15 7 4" />
                <SvgPath d="m2.5 19 7-4" />
                <SvgPath d="M6 13v8" />
                <SvgPath d="m8.5 4 7 4" />
                <SvgPath d="m8.5 8 7-4" />
    </Svg>
    )
