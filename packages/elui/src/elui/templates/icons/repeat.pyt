from __future__ import annotations

from typing import Any

from ruo import Element
from ruo.svg import Svg, SvgPath

__all__ = ["Repeat", "Repeat1", "Repeat2", "RepeatOff"]


def Repeat(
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
                <SvgPath d="m17 2 4 4-4 4" />
                <SvgPath d="M3 11v-1a4 4 0 0 1 4-4h14" />
                <SvgPath d="m7 22-4-4 4-4" />
                <SvgPath d="M21 13v1a4 4 0 0 1-4 4H3" />
        </Svg>
        )
    if variant == "mini":
        size = 20
    if variant == "micro":
        size = 16
    if variant not in ("outline", "mini", "micro"):
        raise ValueError(
            f"Repeat has no {variant!r} variant; available: outline, solid, mini, micro"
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
                <SvgPath d="m17 2 4 4-4 4" />
                <SvgPath d="M3 11v-1a4 4 0 0 1 4-4h14" />
                <SvgPath d="m7 22-4-4 4-4" />
                <SvgPath d="M21 13v1a4 4 0 0 1-4 4H3" />
    </Svg>
    )


def Repeat1(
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
                <SvgPath d="m17 2 4 4-4 4" />
                <SvgPath d="M3 11v-1a4 4 0 0 1 4-4h14" />
                <SvgPath d="m7 22-4-4 4-4" />
                <SvgPath d="M21 13v1a4 4 0 0 1-4 4H3" />
                <SvgPath d="M11 10h1v4" />
        </Svg>
        )
    if variant == "mini":
        size = 20
    if variant == "micro":
        size = 16
    if variant not in ("outline", "mini", "micro"):
        raise ValueError(
            f"Repeat1 has no {variant!r} variant; available: outline, solid, mini, micro"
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
                <SvgPath d="m17 2 4 4-4 4" />
                <SvgPath d="M3 11v-1a4 4 0 0 1 4-4h14" />
                <SvgPath d="m7 22-4-4 4-4" />
                <SvgPath d="M21 13v1a4 4 0 0 1-4 4H3" />
                <SvgPath d="M11 10h1v4" />
    </Svg>
    )


def Repeat2(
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
                <SvgPath d="m2 9 3-3 3 3" />
                <SvgPath d="M13 18H7a2 2 0 0 1-2-2V6" />
                <SvgPath d="m22 15-3 3-3-3" />
                <SvgPath d="M11 6h6a2 2 0 0 1 2 2v10" />
        </Svg>
        )
    if variant == "mini":
        size = 20
    if variant == "micro":
        size = 16
    if variant not in ("outline", "mini", "micro"):
        raise ValueError(
            f"Repeat2 has no {variant!r} variant; available: outline, solid, mini, micro"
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
                <SvgPath d="m2 9 3-3 3 3" />
                <SvgPath d="M13 18H7a2 2 0 0 1-2-2V6" />
                <SvgPath d="m22 15-3 3-3-3" />
                <SvgPath d="M11 6h6a2 2 0 0 1 2 2v10" />
    </Svg>
    )


def RepeatOff(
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
                <SvgPath d="M11.656 6H21l-4-4" />
                <SvgPath d="M17.898 17.898A4 4 0 0 1 17 18H3l4-4" />
                <SvgPath d="m2 2 20 20" />
                <SvgPath d="M21 13v1a4 4 0 0 1-.171 1.159" />
                <SvgPath d="m21 6-4 4" />
                <SvgPath d="M3 11v-1a4 4 0 0 1 3.102-3.898" />
                <SvgPath d="m7 22-4-4" />
        </Svg>
        )
    if variant == "mini":
        size = 20
    if variant == "micro":
        size = 16
    if variant not in ("outline", "mini", "micro"):
        raise ValueError(
            f"RepeatOff has no {variant!r} variant; available: outline, solid, mini, micro"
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
                <SvgPath d="M11.656 6H21l-4-4" />
                <SvgPath d="M17.898 17.898A4 4 0 0 1 17 18H3l4-4" />
                <SvgPath d="m2 2 20 20" />
                <SvgPath d="M21 13v1a4 4 0 0 1-.171 1.159" />
                <SvgPath d="m21 6-4 4" />
                <SvgPath d="M3 11v-1a4 4 0 0 1 3.102-3.898" />
                <SvgPath d="m7 22-4-4" />
    </Svg>
    )
