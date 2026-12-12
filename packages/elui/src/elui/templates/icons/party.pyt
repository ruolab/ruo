from __future__ import annotations

from typing import Any

from ruo import Element
from ruo.svg import Svg, SvgPath

__all__ = ["PartyPopper"]


def PartyPopper(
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
                <SvgPath d="M10 2.015a3 3 0 0 1 .836 3.216" />
                <SvgPath d="M14.53 8.849c0-.798.37-1.596 1.755-1.596 1.126 0 1.855-.515 1.855-1.684C18.153 2.948 20.6 2 22 2" />
                <SvgPath d="M15 2h.01" />
                <SvgPath d="M21 16h.01" />
                <SvgPath d="M22 11.764a3 3 0 0 0-4.246.247" />
                <SvgPath d="M22 7h.01" />
                <SvgPath d="M3.828 15.828 8.13 20.13" />
                <SvgPath d="m5.46 11.462 7.001 7" />
                <SvgPath d="M6 3h.01" />
                <SvgPath d="M6.591 8.465a1 1 0 0 1 1.585-.249l7.595 7.454a1 1 0 0 1-.341 1.646l-12.134 4.68A1 1 0 0 1 2 20.713L6.54 8.579z" />
        </Svg>
        )
    if variant == "mini":
        size = 20
    if variant == "micro":
        size = 16
    if variant not in ("outline", "mini", "micro"):
        raise ValueError(
            f"PartyPopper has no {variant!r} variant; available: outline, solid, mini, micro"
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
                <SvgPath d="M10 2.015a3 3 0 0 1 .836 3.216" />
                <SvgPath d="M14.53 8.849c0-.798.37-1.596 1.755-1.596 1.126 0 1.855-.515 1.855-1.684C18.153 2.948 20.6 2 22 2" />
                <SvgPath d="M15 2h.01" />
                <SvgPath d="M21 16h.01" />
                <SvgPath d="M22 11.764a3 3 0 0 0-4.246.247" />
                <SvgPath d="M22 7h.01" />
                <SvgPath d="M3.828 15.828 8.13 20.13" />
                <SvgPath d="m5.46 11.462 7.001 7" />
                <SvgPath d="M6 3h.01" />
                <SvgPath d="M6.591 8.465a1 1 0 0 1 1.585-.249l7.595 7.454a1 1 0 0 1-.341 1.646l-12.134 4.68A1 1 0 0 1 2 20.713L6.54 8.579z" />
    </Svg>
    )
