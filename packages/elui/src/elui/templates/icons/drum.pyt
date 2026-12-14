from __future__ import annotations

from typing import Any

from ruo import Element
from ruo.svg import Svg, SvgEllipse, SvgPath

__all__ = ["Drum"]


def Drum(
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
                <SvgPath d="m2 2 8 8" />
                <SvgPath d="m22 2-8 8" />
                <SvgEllipse cx={12} cy={9} rx={10} ry={5} />
                <SvgPath d="M7 13.4v7.9" />
                <SvgPath d="M12 14v8" />
                <SvgPath d="M17 13.4v7.9" />
                <SvgPath d="M2 9v8a10 5 0 0 0 20 0V9" />
        </Svg>
        )
    if variant == "mini":
        size = 20
    if variant == "micro":
        size = 16
    if variant not in ("outline", "mini", "micro"):
        raise ValueError(
            f"Drum has no {variant!r} variant; available: outline, solid, mini, micro"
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
                <SvgPath d="m2 2 8 8" />
                <SvgPath d="m22 2-8 8" />
                <SvgEllipse cx={12} cy={9} rx={10} ry={5} />
                <SvgPath d="M7 13.4v7.9" />
                <SvgPath d="M12 14v8" />
                <SvgPath d="M17 13.4v7.9" />
                <SvgPath d="M2 9v8a10 5 0 0 0 20 0V9" />
    </Svg>
    )
