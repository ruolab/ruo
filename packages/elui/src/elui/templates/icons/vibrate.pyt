from __future__ import annotations

from typing import Any

from ruo import Element
from ruo.svg import Svg, SvgPath, SvgRect

__all__ = ["Vibrate", "VibrateOff"]


def Vibrate(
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
                <SvgPath d="m2 8 2 2-2 2 2 2-2 2" />
                <SvgPath d="m22 8-2 2 2 2-2 2 2 2" />
                <SvgRect x={8} y={5} width={8} height={14} rx={2} />
        </Svg>
        )
    if variant == "mini":
        size = 20
    if variant == "micro":
        size = 16
    if variant not in ("outline", "mini", "micro"):
        raise ValueError(
            f"Vibrate has no {variant!r} variant; available: outline, solid, mini, micro"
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
                <SvgPath d="m2 8 2 2-2 2 2 2-2 2" />
                <SvgPath d="m22 8-2 2 2 2-2 2 2 2" />
                <SvgRect x={8} y={5} width={8} height={14} rx={2} />
    </Svg>
    )


def VibrateOff(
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
                <SvgPath d="M10.657 5H14a2 2 0 0 1 2 2v3.343" />
                <SvgPath d="M16 16v1a2 2 0 0 1-2 2h-4a2 2 0 0 1-2-2V8" />
                <SvgPath d="m2 2 20 20" />
                <SvgPath d="m2 8 2 2-2 2 2 2-2 2" />
                <SvgPath d="m22 8-2 2 2 2-2 2 2 2" />
        </Svg>
        )
    if variant == "mini":
        size = 20
    if variant == "micro":
        size = 16
    if variant not in ("outline", "mini", "micro"):
        raise ValueError(
            f"VibrateOff has no {variant!r} variant; available: outline, solid, mini, micro"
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
                <SvgPath d="M10.657 5H14a2 2 0 0 1 2 2v3.343" />
                <SvgPath d="M16 16v1a2 2 0 0 1-2 2h-4a2 2 0 0 1-2-2V8" />
                <SvgPath d="m2 2 20 20" />
                <SvgPath d="m2 8 2 2-2 2 2 2-2 2" />
                <SvgPath d="m22 8-2 2 2 2-2 2 2 2" />
    </Svg>
    )
