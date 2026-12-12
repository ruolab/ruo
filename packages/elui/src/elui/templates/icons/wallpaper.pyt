from __future__ import annotations

from typing import Any

from ruo import Element
from ruo.svg import Svg, SvgCircle, SvgPath, SvgRect

__all__ = ["Wallpaper"]


def Wallpaper(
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
                <SvgPath d="M8 21h8" />
                <SvgPath d="m9 17 6.1-6.1a2 2 0 0 1 2.81.01L22 15" />
                <SvgCircle cx={8} cy={9} r={2} />
                <SvgRect x={2} y={3} width={20} height={14} rx={2} />
        </Svg>
        )
    if variant == "mini":
        size = 20
    if variant == "micro":
        size = 16
    if variant not in ("outline", "mini", "micro"):
        raise ValueError(
            f"Wallpaper has no {variant!r} variant; available: outline, solid, mini, micro"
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
                <SvgPath d="M8 21h8" />
                <SvgPath d="m9 17 6.1-6.1a2 2 0 0 1 2.81.01L22 15" />
                <SvgCircle cx={8} cy={9} r={2} />
                <SvgRect x={2} y={3} width={20} height={14} rx={2} />
    </Svg>
    )
