from __future__ import annotations

from typing import Any

from ruo import Element
from ruo.svg import Svg, SvgPath

__all__ = ["Sliders", "SlidersHorizontal", "SlidersVertical"]


def Sliders(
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
                <SvgPath d="M10 8h4" />
                <SvgPath d="M12 21v-9" />
                <SvgPath d="M12 8V3" />
                <SvgPath d="M17 16h4" />
                <SvgPath d="M19 12V3" />
                <SvgPath d="M19 21v-5" />
                <SvgPath d="M3 14h4" />
                <SvgPath d="M5 10V3" />
                <SvgPath d="M5 21v-7" />
        </Svg>
        )
    if variant == "mini":
        size = 20
    if variant == "micro":
        size = 16
    if variant not in ("outline", "mini", "micro"):
        raise ValueError(
            f"Sliders has no {variant!r} variant; available: outline, solid, mini, micro"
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
                <SvgPath d="M10 8h4" />
                <SvgPath d="M12 21v-9" />
                <SvgPath d="M12 8V3" />
                <SvgPath d="M17 16h4" />
                <SvgPath d="M19 12V3" />
                <SvgPath d="M19 21v-5" />
                <SvgPath d="M3 14h4" />
                <SvgPath d="M5 10V3" />
                <SvgPath d="M5 21v-7" />
    </Svg>
    )


def SlidersHorizontal(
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
                <SvgPath d="M10 5H3" />
                <SvgPath d="M12 19H3" />
                <SvgPath d="M14 3v4" />
                <SvgPath d="M16 17v4" />
                <SvgPath d="M21 12h-9" />
                <SvgPath d="M21 19h-5" />
                <SvgPath d="M21 5h-7" />
                <SvgPath d="M8 10v4" />
                <SvgPath d="M8 12H3" />
        </Svg>
        )
    if variant == "mini":
        size = 20
    if variant == "micro":
        size = 16
    if variant not in ("outline", "mini", "micro"):
        raise ValueError(
            f"SlidersHorizontal has no {variant!r} variant; available: outline, solid, mini, micro"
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
                <SvgPath d="M10 5H3" />
                <SvgPath d="M12 19H3" />
                <SvgPath d="M14 3v4" />
                <SvgPath d="M16 17v4" />
                <SvgPath d="M21 12h-9" />
                <SvgPath d="M21 19h-5" />
                <SvgPath d="M21 5h-7" />
                <SvgPath d="M8 10v4" />
                <SvgPath d="M8 12H3" />
    </Svg>
    )


def SlidersVertical(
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
                <SvgPath d="M10 8h4" />
                <SvgPath d="M12 21v-9" />
                <SvgPath d="M12 8V3" />
                <SvgPath d="M17 16h4" />
                <SvgPath d="M19 12V3" />
                <SvgPath d="M19 21v-5" />
                <SvgPath d="M3 14h4" />
                <SvgPath d="M5 10V3" />
                <SvgPath d="M5 21v-7" />
        </Svg>
        )
    if variant == "mini":
        size = 20
    if variant == "micro":
        size = 16
    if variant not in ("outline", "mini", "micro"):
        raise ValueError(
            f"SlidersVertical has no {variant!r} variant; available: outline, solid, mini, micro"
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
                <SvgPath d="M10 8h4" />
                <SvgPath d="M12 21v-9" />
                <SvgPath d="M12 8V3" />
                <SvgPath d="M17 16h4" />
                <SvgPath d="M19 12V3" />
                <SvgPath d="M19 21v-5" />
                <SvgPath d="M3 14h4" />
                <SvgPath d="M5 10V3" />
                <SvgPath d="M5 21v-7" />
    </Svg>
    )
