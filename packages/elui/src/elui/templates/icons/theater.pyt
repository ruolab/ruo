from __future__ import annotations

from typing import Any

from ruo import Element
from ruo.svg import Svg, SvgPath

__all__ = ["Theater"]


def Theater(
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
                <SvgPath d="M2 10s3-3 3-8" />
                <SvgPath d="M22 10s-3-3-3-8" />
                <SvgPath d="M10 2c0 4.4-3.6 8-8 8" />
                <SvgPath d="M14 2c0 4.4 3.6 8 8 8" />
                <SvgPath d="M2 10s2 2 2 5" />
                <SvgPath d="M22 10s-2 2-2 5" />
                <SvgPath d="M8 15h8" />
                <SvgPath d="M2 22v-1a2 2 0 0 1 2-2h4a2 2 0 0 1 2 2v1" />
                <SvgPath d="M14 22v-1a2 2 0 0 1 2-2h4a2 2 0 0 1 2 2v1" />
        </Svg>
        )
    if variant == "mini":
        size = 20
    if variant == "micro":
        size = 16
    if variant not in ("outline", "mini", "micro"):
        raise ValueError(
            f"Theater has no {variant!r} variant; available: outline, solid, mini, micro"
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
                <SvgPath d="M2 10s3-3 3-8" />
                <SvgPath d="M22 10s-3-3-3-8" />
                <SvgPath d="M10 2c0 4.4-3.6 8-8 8" />
                <SvgPath d="M14 2c0 4.4 3.6 8 8 8" />
                <SvgPath d="M2 10s2 2 2 5" />
                <SvgPath d="M22 10s-2 2-2 5" />
                <SvgPath d="M8 15h8" />
                <SvgPath d="M2 22v-1a2 2 0 0 1 2-2h4a2 2 0 0 1 2 2v1" />
                <SvgPath d="M14 22v-1a2 2 0 0 1 2-2h4a2 2 0 0 1 2 2v1" />
    </Svg>
    )
