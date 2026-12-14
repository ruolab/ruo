from __future__ import annotations

from typing import Any

from ruo import Element
from ruo.svg import Svg, SvgCircle, SvgPath, SvgRect

__all__ = ["Bus", "BusFront"]


def Bus(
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
                <SvgPath d="M8 6v6" />
                <SvgPath d="M15 6v6" />
                <SvgPath d="M2 12h19.6" />
                <SvgPath d="M18 18h3s.5-1.7.8-2.8c.1-.4.2-.8.2-1.2s-.1-.8-.2-1.2l-1.4-5C20.1 6.8 19.1 6 18 6H4a2 2 0 0 0-2 2v10h3" />
                <SvgCircle cx={7} cy={18} r={2} />
                <SvgPath d="M9 18h5" />
                <SvgCircle cx={16} cy={18} r={2} />
        </Svg>
        )
    if variant == "mini":
        size = 20
    if variant == "micro":
        size = 16
    if variant not in ("outline", "mini", "micro"):
        raise ValueError(
            f"Bus has no {variant!r} variant; available: outline, solid, mini, micro"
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
                <SvgPath d="M8 6v6" />
                <SvgPath d="M15 6v6" />
                <SvgPath d="M2 12h19.6" />
                <SvgPath d="M18 18h3s.5-1.7.8-2.8c.1-.4.2-.8.2-1.2s-.1-.8-.2-1.2l-1.4-5C20.1 6.8 19.1 6 18 6H4a2 2 0 0 0-2 2v10h3" />
                <SvgCircle cx={7} cy={18} r={2} />
                <SvgPath d="M9 18h5" />
                <SvgCircle cx={16} cy={18} r={2} />
    </Svg>
    )


def BusFront(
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
                <SvgPath d="M4 6 2 7" />
                <SvgPath d="M10 6h4" />
                <SvgPath d="m22 7-2-1" />
                <SvgRect width={16} height={16} x={4} y={3} rx={2} />
                <SvgPath d="M4 11h16" />
                <SvgPath d="M8 15h.01" />
                <SvgPath d="M16 15h.01" />
                <SvgPath d="M6 19v2" />
                <SvgPath d="M18 21v-2" />
        </Svg>
        )
    if variant == "mini":
        size = 20
    if variant == "micro":
        size = 16
    if variant not in ("outline", "mini", "micro"):
        raise ValueError(
            f"BusFront has no {variant!r} variant; available: outline, solid, mini, micro"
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
                <SvgPath d="M4 6 2 7" />
                <SvgPath d="M10 6h4" />
                <SvgPath d="m22 7-2-1" />
                <SvgRect width={16} height={16} x={4} y={3} rx={2} />
                <SvgPath d="M4 11h16" />
                <SvgPath d="M8 15h.01" />
                <SvgPath d="M16 15h.01" />
                <SvgPath d="M6 19v2" />
                <SvgPath d="M18 21v-2" />
    </Svg>
    )
