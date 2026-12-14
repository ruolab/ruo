from __future__ import annotations

from typing import Any

from ruo import Element
from ruo.svg import Svg, SvgPath

__all__ = ["AArrowDown", "AArrowUp", "ALargeSmall"]


def AArrowDown(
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
                <SvgPath d="m14 12 4 4 4-4" />
                <SvgPath d="M18 16V7" />
                <SvgPath d="m2 16 4.039-9.69a.5.5 0 0 1 .923 0L11 16" />
                <SvgPath d="M3.304 13h6.392" />
        </Svg>
        )
    if variant == "mini":
        size = 20
    if variant == "micro":
        size = 16
    if variant not in ("outline", "mini", "micro"):
        raise ValueError(
            f"AArrowDown has no {variant!r} variant; available: outline, solid, mini, micro"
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
                <SvgPath d="m14 12 4 4 4-4" />
                <SvgPath d="M18 16V7" />
                <SvgPath d="m2 16 4.039-9.69a.5.5 0 0 1 .923 0L11 16" />
                <SvgPath d="M3.304 13h6.392" />
    </Svg>
    )


def AArrowUp(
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
                <SvgPath d="m14 11 4-4 4 4" />
                <SvgPath d="M18 16V7" />
                <SvgPath d="m2 16 4.039-9.69a.5.5 0 0 1 .923 0L11 16" />
                <SvgPath d="M3.304 13h6.392" />
        </Svg>
        )
    if variant == "mini":
        size = 20
    if variant == "micro":
        size = 16
    if variant not in ("outline", "mini", "micro"):
        raise ValueError(
            f"AArrowUp has no {variant!r} variant; available: outline, solid, mini, micro"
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
                <SvgPath d="m14 11 4-4 4 4" />
                <SvgPath d="M18 16V7" />
                <SvgPath d="m2 16 4.039-9.69a.5.5 0 0 1 .923 0L11 16" />
                <SvgPath d="M3.304 13h6.392" />
    </Svg>
    )


def ALargeSmall(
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
                <SvgPath d="m15 16 2.536-7.328a1.02 1.02 1 0 1 1.928 0L22 16" />
                <SvgPath d="M15.697 14h5.606" />
                <SvgPath d="m2 16 4.039-9.69a.5.5 0 0 1 .923 0L11 16" />
                <SvgPath d="M3.304 13h6.392" />
        </Svg>
        )
    if variant == "mini":
        size = 20
    if variant == "micro":
        size = 16
    if variant not in ("outline", "mini", "micro"):
        raise ValueError(
            f"ALargeSmall has no {variant!r} variant; available: outline, solid, mini, micro"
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
                <SvgPath d="m15 16 2.536-7.328a1.02 1.02 1 0 1 1.928 0L22 16" />
                <SvgPath d="M15.697 14h5.606" />
                <SvgPath d="m2 16 4.039-9.69a.5.5 0 0 1 .923 0L11 16" />
                <SvgPath d="M3.304 13h6.392" />
    </Svg>
    )
