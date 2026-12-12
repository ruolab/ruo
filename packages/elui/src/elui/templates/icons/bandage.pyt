from __future__ import annotations

from typing import Any

from ruo import Element
from ruo.svg import Svg, SvgPath, SvgRect

__all__ = ["Bandage"]


def Bandage(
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
                <SvgPath d="M10 10.01h.01" />
                <SvgPath d="M10 14.01h.01" />
                <SvgPath d="M14 10.01h.01" />
                <SvgPath d="M14 14.01h.01" />
                <SvgPath d="M18 6v12" />
                <SvgPath d="M6 6v12" />
                <SvgRect x={2} y={6} width={20} height={12} rx={2} />
        </Svg>
        )
    if variant == "mini":
        size = 20
    if variant == "micro":
        size = 16
    if variant not in ("outline", "mini", "micro"):
        raise ValueError(
            f"Bandage has no {variant!r} variant; available: outline, solid, mini, micro"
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
                <SvgPath d="M10 10.01h.01" />
                <SvgPath d="M10 14.01h.01" />
                <SvgPath d="M14 10.01h.01" />
                <SvgPath d="M14 14.01h.01" />
                <SvgPath d="M18 6v12" />
                <SvgPath d="M6 6v12" />
                <SvgRect x={2} y={6} width={20} height={12} rx={2} />
    </Svg>
    )
