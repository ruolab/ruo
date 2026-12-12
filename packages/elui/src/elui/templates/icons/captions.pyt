from __future__ import annotations

from typing import Any

from ruo import Element
from ruo.svg import Svg, SvgPath, SvgRect

__all__ = ["Captions", "CaptionsOff"]


def Captions(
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
                <SvgRect width={18} height={14} x={3} y={5} rx={2} ry={2} />
                <SvgPath d="M7 15h4m4 0h2M7 11h2m4 0h4" />
        </Svg>
        )
    if variant == "mini":
        size = 20
    if variant == "micro":
        size = 16
    if variant not in ("outline", "mini", "micro"):
        raise ValueError(
            f"Captions has no {variant!r} variant; available: outline, solid, mini, micro"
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
                <SvgRect width={18} height={14} x={3} y={5} rx={2} ry={2} />
                <SvgPath d="M7 15h4m4 0h2M7 11h2m4 0h4" />
    </Svg>
    )


def CaptionsOff(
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
                <SvgPath d="M10.5 5H19a2 2 0 0 1 2 2v8.5" />
                <SvgPath d="M17 11h-.5" />
                <SvgPath d="M19 19H5a2 2 0 0 1-2-2V7a2 2 0 0 1 2-2" />
                <SvgPath d="m2 2 20 20" />
                <SvgPath d="M7 11h4" />
                <SvgPath d="M7 15h2.5" />
        </Svg>
        )
    if variant == "mini":
        size = 20
    if variant == "micro":
        size = 16
    if variant not in ("outline", "mini", "micro"):
        raise ValueError(
            f"CaptionsOff has no {variant!r} variant; available: outline, solid, mini, micro"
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
                <SvgPath d="M10.5 5H19a2 2 0 0 1 2 2v8.5" />
                <SvgPath d="M17 11h-.5" />
                <SvgPath d="M19 19H5a2 2 0 0 1-2-2V7a2 2 0 0 1 2-2" />
                <SvgPath d="m2 2 20 20" />
                <SvgPath d="M7 11h4" />
                <SvgPath d="M7 15h2.5" />
    </Svg>
    )
