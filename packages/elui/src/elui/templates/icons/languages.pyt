from __future__ import annotations

from typing import Any

from ruo import Element
from ruo.svg import Svg, SvgPath

__all__ = ["Languages"]


def Languages(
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
                <SvgPath d="m5 8 6 6" />
                <SvgPath d="m4 14 6-6 2-3" />
                <SvgPath d="M2 5h12" />
                <SvgPath d="M7 2h1" />
                <SvgPath d="m22 22-5-10-5 10" />
                <SvgPath d="M14 18h6" />
        </Svg>
        )
    if variant == "mini":
        size = 20
    if variant == "micro":
        size = 16
    if variant not in ("outline", "mini", "micro"):
        raise ValueError(
            f"Languages has no {variant!r} variant; available: outline, solid, mini, micro"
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
                <SvgPath d="m5 8 6 6" />
                <SvgPath d="m4 14 6-6 2-3" />
                <SvgPath d="M2 5h12" />
                <SvgPath d="M7 2h1" />
                <SvgPath d="m22 22-5-10-5 10" />
                <SvgPath d="M14 18h6" />
    </Svg>
    )
