from __future__ import annotations

from typing import Any

from ruo import Element
from ruo.svg import Svg, SvgPath

__all__ = ["Cigarette", "CigaretteOff"]


def Cigarette(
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
                <SvgPath d="M17 12H3a1 1 0 0 0-1 1v2a1 1 0 0 0 1 1h14" />
                <SvgPath d="M18 8c0-2.5-2-2.5-2-5" />
                <SvgPath d="M21 16a1 1 0 0 0 1-1v-2a1 1 0 0 0-1-1" />
                <SvgPath d="M22 8c0-2.5-2-2.5-2-5" />
                <SvgPath d="M7 12v4" />
        </Svg>
        )
    if variant == "mini":
        size = 20
    if variant == "micro":
        size = 16
    if variant not in ("outline", "mini", "micro"):
        raise ValueError(
            f"Cigarette has no {variant!r} variant; available: outline, solid, mini, micro"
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
                <SvgPath d="M17 12H3a1 1 0 0 0-1 1v2a1 1 0 0 0 1 1h14" />
                <SvgPath d="M18 8c0-2.5-2-2.5-2-5" />
                <SvgPath d="M21 16a1 1 0 0 0 1-1v-2a1 1 0 0 0-1-1" />
                <SvgPath d="M22 8c0-2.5-2-2.5-2-5" />
                <SvgPath d="M7 12v4" />
    </Svg>
    )


def CigaretteOff(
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
                <SvgPath d="M12 12H3a1 1 0 0 0-1 1v2a1 1 0 0 0 1 1h13" />
                <SvgPath d="M18 8c0-2.5-2-2.5-2-5" />
                <SvgPath d="m2 2 20 20" />
                <SvgPath d="M21 12a1 1 0 0 1 1 1v2a1 1 0 0 1-.5.866" />
                <SvgPath d="M22 8c0-2.5-2-2.5-2-5" />
                <SvgPath d="M7 12v4" />
        </Svg>
        )
    if variant == "mini":
        size = 20
    if variant == "micro":
        size = 16
    if variant not in ("outline", "mini", "micro"):
        raise ValueError(
            f"CigaretteOff has no {variant!r} variant; available: outline, solid, mini, micro"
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
                <SvgPath d="M12 12H3a1 1 0 0 0-1 1v2a1 1 0 0 0 1 1h13" />
                <SvgPath d="M18 8c0-2.5-2-2.5-2-5" />
                <SvgPath d="m2 2 20 20" />
                <SvgPath d="M21 12a1 1 0 0 1 1 1v2a1 1 0 0 1-.5.866" />
                <SvgPath d="M22 8c0-2.5-2-2.5-2-5" />
                <SvgPath d="M7 12v4" />
    </Svg>
    )
