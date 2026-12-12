from __future__ import annotations

from typing import Any

from ruo import Element
from ruo.svg import Svg, SvgPath, SvgRect

__all__ = ["Podcast"]


def Podcast(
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
                <SvgPath d="M12 17v4" />
                <SvgPath d="M18 11a6 6 0 0 0-3-5.197" />
                <SvgPath d="M2 11a10 10 0 0 1 5-8.662" />
                <SvgPath d="M22 11a10 10 0 0 0-5-8.662" />
                <SvgPath d="M6 11a6 6 0 0 1 3-5.197" />
                <SvgPath d="M9 21h6" />
                <SvgRect x={10} y={9} width={4} height={8} rx={2} />
        </Svg>
        )
    if variant == "mini":
        size = 20
    if variant == "micro":
        size = 16
    if variant not in ("outline", "mini", "micro"):
        raise ValueError(
            f"Podcast has no {variant!r} variant; available: outline, solid, mini, micro"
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
                <SvgPath d="M12 17v4" />
                <SvgPath d="M18 11a6 6 0 0 0-3-5.197" />
                <SvgPath d="M2 11a10 10 0 0 1 5-8.662" />
                <SvgPath d="M22 11a10 10 0 0 0-5-8.662" />
                <SvgPath d="M6 11a6 6 0 0 1 3-5.197" />
                <SvgPath d="M9 21h6" />
                <SvgRect x={10} y={9} width={4} height={8} rx={2} />
    </Svg>
    )
