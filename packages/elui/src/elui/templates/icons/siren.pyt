from __future__ import annotations

from typing import Any

from ruo import Element
from ruo.svg import Svg, SvgPath

__all__ = ["Siren", "SirenOff"]


def Siren(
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
                <SvgPath d="M7 18v-6a5 5 0 1 1 10 0v6" />
                <SvgPath d="M5 21a1 1 0 0 0 1 1h12a1 1 0 0 0 1-1v-1a2 2 0 0 0-2-2H7a2 2 0 0 0-2 2z" />
                <SvgPath d="M21 12h1" />
                <SvgPath d="M18.5 4.5 18 5" />
                <SvgPath d="M2 12h1" />
                <SvgPath d="M12 2v1" />
                <SvgPath d="m4.929 4.929.707.707" />
                <SvgPath d="M12 12v6" />
        </Svg>
        )
    if variant == "mini":
        size = 20
    if variant == "micro":
        size = 16
    if variant not in ("outline", "mini", "micro"):
        raise ValueError(
            f"Siren has no {variant!r} variant; available: outline, solid, mini, micro"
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
                <SvgPath d="M7 18v-6a5 5 0 1 1 10 0v6" />
                <SvgPath d="M5 21a1 1 0 0 0 1 1h12a1 1 0 0 0 1-1v-1a2 2 0 0 0-2-2H7a2 2 0 0 0-2 2z" />
                <SvgPath d="M21 12h1" />
                <SvgPath d="M18.5 4.5 18 5" />
                <SvgPath d="M2 12h1" />
                <SvgPath d="M12 2v1" />
                <SvgPath d="m4.929 4.929.707.707" />
                <SvgPath d="M12 12v6" />
    </Svg>
    )


def SirenOff(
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
                <SvgPath d="M12 12v6" />
                <SvgPath d="M12 2v1" />
                <SvgPath d="M12.707 7.05a5 5 0 0 1 4.243 4.243" />
                <SvgPath d="M17 17v1H7a2 2 0 0 0-2 2v1a1 1 0 0 0 1 1h12a1 1 0 0 0 1-1v-1a2 2 0 0 0-2-2" />
                <SvgPath d="M18.5 4.5 18 5" />
                <SvgPath d="M2 12h1" />
                <SvgPath d="m2 2 20 20" />
                <SvgPath d="M21 12h1" />
                <SvgPath d="M7 18v-6a5 5 0 0 1 1.464-3.536" />
        </Svg>
        )
    if variant == "mini":
        size = 20
    if variant == "micro":
        size = 16
    if variant not in ("outline", "mini", "micro"):
        raise ValueError(
            f"SirenOff has no {variant!r} variant; available: outline, solid, mini, micro"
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
                <SvgPath d="M12 12v6" />
                <SvgPath d="M12 2v1" />
                <SvgPath d="M12.707 7.05a5 5 0 0 1 4.243 4.243" />
                <SvgPath d="M17 17v1H7a2 2 0 0 0-2 2v1a1 1 0 0 0 1 1h12a1 1 0 0 0 1-1v-1a2 2 0 0 0-2-2" />
                <SvgPath d="M18.5 4.5 18 5" />
                <SvgPath d="M2 12h1" />
                <SvgPath d="m2 2 20 20" />
                <SvgPath d="M21 12h1" />
                <SvgPath d="M7 18v-6a5 5 0 0 1 1.464-3.536" />
    </Svg>
    )
