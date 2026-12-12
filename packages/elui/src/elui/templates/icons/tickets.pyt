from __future__ import annotations

from typing import Any

from ruo import Element
from ruo.svg import Svg, SvgPath, SvgRect

__all__ = ["Tickets", "TicketsPlane"]


def Tickets(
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
                <SvgPath d="m3.173 8.18 11-5a2 2 0 0 1 2.647.993L18.56 8" />
                <SvgPath d="M6 10V8" />
                <SvgPath d="M6 14v1" />
                <SvgPath d="M6 19v2" />
                <SvgRect x={2} y={8} width={20} height={13} rx={2} />
        </Svg>
        )
    if variant == "mini":
        size = 20
    if variant == "micro":
        size = 16
    if variant not in ("outline", "mini", "micro"):
        raise ValueError(
            f"Tickets has no {variant!r} variant; available: outline, solid, mini, micro"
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
                <SvgPath d="m3.173 8.18 11-5a2 2 0 0 1 2.647.993L18.56 8" />
                <SvgPath d="M6 10V8" />
                <SvgPath d="M6 14v1" />
                <SvgPath d="M6 19v2" />
                <SvgRect x={2} y={8} width={20} height={13} rx={2} />
    </Svg>
    )


def TicketsPlane(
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
                <SvgPath d="M10.5 17h1.227a2 2 0 0 0 1.345-.52L18 12" />
                <SvgPath d="m12 13.5 3.794.506" />
                <SvgPath d="m3.173 8.18 11-5a2 2 0 0 1 2.647.993L18.56 8" />
                <SvgPath d="M6 10V8" />
                <SvgPath d="M6 14v1" />
                <SvgPath d="M6 19v2" />
                <SvgRect x={2} y={8} width={20} height={13} rx={2} />
        </Svg>
        )
    if variant == "mini":
        size = 20
    if variant == "micro":
        size = 16
    if variant not in ("outline", "mini", "micro"):
        raise ValueError(
            f"TicketsPlane has no {variant!r} variant; available: outline, solid, mini, micro"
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
                <SvgPath d="M10.5 17h1.227a2 2 0 0 0 1.345-.52L18 12" />
                <SvgPath d="m12 13.5 3.794.506" />
                <SvgPath d="m3.173 8.18 11-5a2 2 0 0 1 2.647.993L18.56 8" />
                <SvgPath d="M6 10V8" />
                <SvgPath d="M6 14v1" />
                <SvgPath d="M6 19v2" />
                <SvgRect x={2} y={8} width={20} height={13} rx={2} />
    </Svg>
    )
