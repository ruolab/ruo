from __future__ import annotations

from typing import Any

from ruo import Element
from ruo.svg import Svg, SvgCircle, SvgPath

__all__ = ["Tent", "TentTree"]


def Tent(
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
                <SvgPath d="M3.5 21 14 3" />
                <SvgPath d="M20.5 21 10 3" />
                <SvgPath d="M15.5 21 12 15l-3.5 6" />
                <SvgPath d="M2 21h20" />
        </Svg>
        )
    if variant == "mini":
        size = 20
    if variant == "micro":
        size = 16
    if variant not in ("outline", "mini", "micro"):
        raise ValueError(
            f"Tent has no {variant!r} variant; available: outline, solid, mini, micro"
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
                <SvgPath d="M3.5 21 14 3" />
                <SvgPath d="M20.5 21 10 3" />
                <SvgPath d="M15.5 21 12 15l-3.5 6" />
                <SvgPath d="M2 21h20" />
    </Svg>
    )


def TentTree(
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
                <SvgCircle cx={4} cy={4} r={2} />
                <SvgPath d="m14 5 3-3 3 3" />
                <SvgPath d="m14 10 3-3 3 3" />
                <SvgPath d="M17 14V2" />
                <SvgPath d="M17 14H7l-5 8h20Z" />
                <SvgPath d="M8 14v8" />
                <SvgPath d="m9 14 5 8" />
        </Svg>
        )
    if variant == "mini":
        size = 20
    if variant == "micro":
        size = 16
    if variant not in ("outline", "mini", "micro"):
        raise ValueError(
            f"TentTree has no {variant!r} variant; available: outline, solid, mini, micro"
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
                <SvgCircle cx={4} cy={4} r={2} />
                <SvgPath d="m14 5 3-3 3 3" />
                <SvgPath d="m14 10 3-3 3 3" />
                <SvgPath d="M17 14V2" />
                <SvgPath d="M17 14H7l-5 8h20Z" />
                <SvgPath d="M8 14v8" />
                <SvgPath d="m9 14 5 8" />
    </Svg>
    )
