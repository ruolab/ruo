from __future__ import annotations

from typing import Any

from ruo import Element
from ruo.svg import Svg, SvgPath, SvgRect

__all__ = ["Group"]


def Group(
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
                <SvgPath d="M3 7V5c0-1.1.9-2 2-2h2" />
                <SvgPath d="M17 3h2c1.1 0 2 .9 2 2v2" />
                <SvgPath d="M21 17v2c0 1.1-.9 2-2 2h-2" />
                <SvgPath d="M7 21H5c-1.1 0-2-.9-2-2v-2" />
                <SvgRect width={7} height={5} x={7} y={7} rx={1} />
                <SvgRect width={7} height={5} x={10} y={12} rx={1} />
        </Svg>
        )
    if variant == "mini":
        size = 20
    if variant == "micro":
        size = 16
    if variant not in ("outline", "mini", "micro"):
        raise ValueError(
            f"Group has no {variant!r} variant; available: outline, solid, mini, micro"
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
                <SvgPath d="M3 7V5c0-1.1.9-2 2-2h2" />
                <SvgPath d="M17 3h2c1.1 0 2 .9 2 2v2" />
                <SvgPath d="M21 17v2c0 1.1-.9 2-2 2h-2" />
                <SvgPath d="M7 21H5c-1.1 0-2-.9-2-2v-2" />
                <SvgRect width={7} height={5} x={7} y={7} rx={1} />
                <SvgRect width={7} height={5} x={10} y={12} rx={1} />
    </Svg>
    )
