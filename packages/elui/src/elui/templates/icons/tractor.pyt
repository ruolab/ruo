from __future__ import annotations

from typing import Any

from ruo import Element
from ruo.svg import Svg, SvgCircle, SvgPath

__all__ = ["Tractor"]


def Tractor(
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
                <SvgPath d="m10 11 11 .9a1 1 0 0 1 .8 1.1l-.665 4.158a1 1 0 0 1-.988.842H20" />
                <SvgPath d="M16 18h-5" />
                <SvgPath d="M18 5a1 1 0 0 0-1 1v5.573" />
                <SvgPath d="M3 4h8.129a1 1 0 0 1 .99.863L13 11.246" />
                <SvgPath d="M4 11V4" />
                <SvgPath d="M7 15h.01" />
                <SvgPath d="M8 10.1V4" />
                <SvgCircle cx={18} cy={18} r={2} />
                <SvgCircle cx={7} cy={15} r={5} />
        </Svg>
        )
    if variant == "mini":
        size = 20
    if variant == "micro":
        size = 16
    if variant not in ("outline", "mini", "micro"):
        raise ValueError(
            f"Tractor has no {variant!r} variant; available: outline, solid, mini, micro"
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
                <SvgPath d="m10 11 11 .9a1 1 0 0 1 .8 1.1l-.665 4.158a1 1 0 0 1-.988.842H20" />
                <SvgPath d="M16 18h-5" />
                <SvgPath d="M18 5a1 1 0 0 0-1 1v5.573" />
                <SvgPath d="M3 4h8.129a1 1 0 0 1 .99.863L13 11.246" />
                <SvgPath d="M4 11V4" />
                <SvgPath d="M7 15h.01" />
                <SvgPath d="M8 10.1V4" />
                <SvgCircle cx={18} cy={18} r={2} />
                <SvgCircle cx={7} cy={15} r={5} />
    </Svg>
    )
