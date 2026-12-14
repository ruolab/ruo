from __future__ import annotations

from typing import Any

from ruo import Element
from ruo.svg import Svg, SvgPath

__all__ = ["Dna", "DnaOff"]


def Dna(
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
                <SvgPath d="m10 16 1.5 1.5" />
                <SvgPath d="m14 8-1.5-1.5" />
                <SvgPath d="M15 2c-1.798 1.998-2.518 3.995-2.807 5.993" />
                <SvgPath d="m16.5 10.5 1 1" />
                <SvgPath d="m17 6-2.891-2.891" />
                <SvgPath d="M2 15c6.667-6 13.333 0 20-6" />
                <SvgPath d="m20 9 .891.891" />
                <SvgPath d="M3.109 14.109 4 15" />
                <SvgPath d="m6.5 12.5 1 1" />
                <SvgPath d="m7 18 2.891 2.891" />
                <SvgPath d="M9 22c1.798-1.998 2.518-3.995 2.807-5.993" />
        </Svg>
        )
    if variant == "mini":
        size = 20
    if variant == "micro":
        size = 16
    if variant not in ("outline", "mini", "micro"):
        raise ValueError(
            f"Dna has no {variant!r} variant; available: outline, solid, mini, micro"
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
                <SvgPath d="m10 16 1.5 1.5" />
                <SvgPath d="m14 8-1.5-1.5" />
                <SvgPath d="M15 2c-1.798 1.998-2.518 3.995-2.807 5.993" />
                <SvgPath d="m16.5 10.5 1 1" />
                <SvgPath d="m17 6-2.891-2.891" />
                <SvgPath d="M2 15c6.667-6 13.333 0 20-6" />
                <SvgPath d="m20 9 .891.891" />
                <SvgPath d="M3.109 14.109 4 15" />
                <SvgPath d="m6.5 12.5 1 1" />
                <SvgPath d="m7 18 2.891 2.891" />
                <SvgPath d="M9 22c1.798-1.998 2.518-3.995 2.807-5.993" />
    </Svg>
    )


def DnaOff(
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
                <SvgPath d="M15 2c-1.35 1.5-2.092 3-2.5 4.5L14 8" />
                <SvgPath d="m17 6-2.891-2.891" />
                <SvgPath d="M2 15c3.333-3 6.667-3 10-3" />
                <SvgPath d="m2 2 20 20" />
                <SvgPath d="m20 9 .891.891" />
                <SvgPath d="M22 9c-1.5 1.35-3 2.092-4.5 2.5l-1-1" />
                <SvgPath d="M3.109 14.109 4 15" />
                <SvgPath d="m6.5 12.5 1 1" />
                <SvgPath d="m7 18 2.891 2.891" />
                <SvgPath d="M9 22c1.35-1.5 2.092-3 2.5-4.5L10 16" />
        </Svg>
        )
    if variant == "mini":
        size = 20
    if variant == "micro":
        size = 16
    if variant not in ("outline", "mini", "micro"):
        raise ValueError(
            f"DnaOff has no {variant!r} variant; available: outline, solid, mini, micro"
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
                <SvgPath d="M15 2c-1.35 1.5-2.092 3-2.5 4.5L14 8" />
                <SvgPath d="m17 6-2.891-2.891" />
                <SvgPath d="M2 15c3.333-3 6.667-3 10-3" />
                <SvgPath d="m2 2 20 20" />
                <SvgPath d="m20 9 .891.891" />
                <SvgPath d="M22 9c-1.5 1.35-3 2.092-4.5 2.5l-1-1" />
                <SvgPath d="M3.109 14.109 4 15" />
                <SvgPath d="m6.5 12.5 1 1" />
                <SvgPath d="m7 18 2.891 2.891" />
                <SvgPath d="M9 22c1.35-1.5 2.092-3 2.5-4.5L10 16" />
    </Svg>
    )
