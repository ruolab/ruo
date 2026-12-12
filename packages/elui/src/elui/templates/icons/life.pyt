from __future__ import annotations

from typing import Any

from ruo import Element
from ruo.svg import Svg, SvgCircle, SvgPath

__all__ = ["LifeBuoy"]


def LifeBuoy(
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
                <SvgCircle cx={12} cy={12} r={10} />
                <SvgPath d="m4.93 4.93 4.24 4.24" />
                <SvgPath d="m14.83 9.17 4.24-4.24" />
                <SvgPath d="m14.83 14.83 4.24 4.24" />
                <SvgPath d="m9.17 14.83-4.24 4.24" />
                <SvgCircle cx={12} cy={12} r={4} />
        </Svg>
        )
    if variant == "mini":
        size = 20
    if variant == "micro":
        size = 16
    if variant not in ("outline", "mini", "micro"):
        raise ValueError(
            f"LifeBuoy has no {variant!r} variant; available: outline, solid, mini, micro"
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
                <SvgCircle cx={12} cy={12} r={10} />
                <SvgPath d="m4.93 4.93 4.24 4.24" />
                <SvgPath d="m14.83 9.17 4.24-4.24" />
                <SvgPath d="m14.83 14.83 4.24 4.24" />
                <SvgPath d="m9.17 14.83-4.24 4.24" />
                <SvgCircle cx={12} cy={12} r={4} />
    </Svg>
    )
