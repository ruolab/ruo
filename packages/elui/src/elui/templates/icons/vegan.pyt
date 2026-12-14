from __future__ import annotations

from typing import Any

from ruo import Element
from ruo.svg import Svg, SvgPath

__all__ = ["Vegan"]


def Vegan(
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
                <SvgPath d="M16 8q6 0 6-6-6 0-6 6" />
                <SvgPath d="M17.41 3.59a10 10 0 1 0 3 3" />
                <SvgPath d="M2 2a26.6 26.6 0 0 1 10 20c.9-6.82 1.5-9.5 4-14" />
        </Svg>
        )
    if variant == "mini":
        size = 20
    if variant == "micro":
        size = 16
    if variant not in ("outline", "mini", "micro"):
        raise ValueError(
            f"Vegan has no {variant!r} variant; available: outline, solid, mini, micro"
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
                <SvgPath d="M16 8q6 0 6-6-6 0-6 6" />
                <SvgPath d="M17.41 3.59a10 10 0 1 0 3 3" />
                <SvgPath d="M2 2a26.6 26.6 0 0 1 10 20c.9-6.82 1.5-9.5 4-14" />
    </Svg>
    )
