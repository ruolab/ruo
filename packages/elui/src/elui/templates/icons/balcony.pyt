from __future__ import annotations

from typing import Any

from ruo import Element
from ruo.svg import Svg, SvgPath

__all__ = ["Balcony"]


def Balcony(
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
                <SvgPath d="M12 8v14" />
                <SvgPath d="M16 15v7" />
                <SvgPath d="M18 15V8A6 6 0 0 0 6 8h12" />
                <SvgPath d="M20 15v5a2 2 0 0 1-2 2H6a2 2 0 0 1-2-2v-5" />
                <SvgPath d="M3 15h18" />
                <SvgPath d="M6 8v7" />
                <SvgPath d="M8 15v7" />
        </Svg>
        )
    if variant == "mini":
        size = 20
    if variant == "micro":
        size = 16
    if variant not in ("outline", "mini", "micro"):
        raise ValueError(
            f"Balcony has no {variant!r} variant; available: outline, solid, mini, micro"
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
                <SvgPath d="M12 8v14" />
                <SvgPath d="M16 15v7" />
                <SvgPath d="M18 15V8A6 6 0 0 0 6 8h12" />
                <SvgPath d="M20 15v5a2 2 0 0 1-2 2H6a2 2 0 0 1-2-2v-5" />
                <SvgPath d="M3 15h18" />
                <SvgPath d="M6 8v7" />
                <SvgPath d="M8 15v7" />
    </Svg>
    )
