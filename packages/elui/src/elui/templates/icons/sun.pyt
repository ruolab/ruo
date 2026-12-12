from __future__ import annotations

from typing import Any

from ruo import Element
from ruo.svg import Svg, SvgCircle, SvgPath

__all__ = ["Sun", "SunDim", "SunMedium", "SunMoon", "SunSnow"]


def Sun(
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
                <SvgCircle cx={12} cy={12} r={4} />
                <SvgPath d="M12 2v2" />
                <SvgPath d="M12 20v2" />
                <SvgPath d="m4.93 4.93 1.41 1.41" />
                <SvgPath d="m17.66 17.66 1.41 1.41" />
                <SvgPath d="M2 12h2" />
                <SvgPath d="M20 12h2" />
                <SvgPath d="m6.34 17.66-1.41 1.41" />
                <SvgPath d="m19.07 4.93-1.41 1.41" />
        </Svg>
        )
    if variant == "mini":
        size = 20
    if variant == "micro":
        size = 16
    if variant not in ("outline", "mini", "micro"):
        raise ValueError(
            f"Sun has no {variant!r} variant; available: outline, solid, mini, micro"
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
                <SvgCircle cx={12} cy={12} r={4} />
                <SvgPath d="M12 2v2" />
                <SvgPath d="M12 20v2" />
                <SvgPath d="m4.93 4.93 1.41 1.41" />
                <SvgPath d="m17.66 17.66 1.41 1.41" />
                <SvgPath d="M2 12h2" />
                <SvgPath d="M20 12h2" />
                <SvgPath d="m6.34 17.66-1.41 1.41" />
                <SvgPath d="m19.07 4.93-1.41 1.41" />
    </Svg>
    )


def SunDim(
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
                <SvgCircle cx={12} cy={12} r={4} />
                <SvgPath d="M12 4h.01" />
                <SvgPath d="M20 12h.01" />
                <SvgPath d="M12 20h.01" />
                <SvgPath d="M4 12h.01" />
                <SvgPath d="M17.657 6.343h.01" />
                <SvgPath d="M17.657 17.657h.01" />
                <SvgPath d="M6.343 17.657h.01" />
                <SvgPath d="M6.343 6.343h.01" />
        </Svg>
        )
    if variant == "mini":
        size = 20
    if variant == "micro":
        size = 16
    if variant not in ("outline", "mini", "micro"):
        raise ValueError(
            f"SunDim has no {variant!r} variant; available: outline, solid, mini, micro"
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
                <SvgCircle cx={12} cy={12} r={4} />
                <SvgPath d="M12 4h.01" />
                <SvgPath d="M20 12h.01" />
                <SvgPath d="M12 20h.01" />
                <SvgPath d="M4 12h.01" />
                <SvgPath d="M17.657 6.343h.01" />
                <SvgPath d="M17.657 17.657h.01" />
                <SvgPath d="M6.343 17.657h.01" />
                <SvgPath d="M6.343 6.343h.01" />
    </Svg>
    )


def SunMedium(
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
                <SvgCircle cx={12} cy={12} r={4} />
                <SvgPath d="M12 3v1" />
                <SvgPath d="M12 20v1" />
                <SvgPath d="M3 12h1" />
                <SvgPath d="M20 12h1" />
                <SvgPath d="m18.364 5.636-.707.707" />
                <SvgPath d="m6.343 17.657-.707.707" />
                <SvgPath d="m5.636 5.636.707.707" />
                <SvgPath d="m17.657 17.657.707.707" />
        </Svg>
        )
    if variant == "mini":
        size = 20
    if variant == "micro":
        size = 16
    if variant not in ("outline", "mini", "micro"):
        raise ValueError(
            f"SunMedium has no {variant!r} variant; available: outline, solid, mini, micro"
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
                <SvgCircle cx={12} cy={12} r={4} />
                <SvgPath d="M12 3v1" />
                <SvgPath d="M12 20v1" />
                <SvgPath d="M3 12h1" />
                <SvgPath d="M20 12h1" />
                <SvgPath d="m18.364 5.636-.707.707" />
                <SvgPath d="m6.343 17.657-.707.707" />
                <SvgPath d="m5.636 5.636.707.707" />
                <SvgPath d="m17.657 17.657.707.707" />
    </Svg>
    )


def SunMoon(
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
                <SvgPath d="M12 2v2" />
                <SvgPath d="M14.837 16.385a6 6 0 1 1-7.223-7.222c.624-.147.97.66.715 1.248a4 4 0 0 0 5.26 5.259c.589-.255 1.396.09 1.248.715" />
                <SvgPath d="M16 12a4 4 0 0 0-4-4" />
                <SvgPath d="m19 5-1.256 1.256" />
                <SvgPath d="M20 12h2" />
        </Svg>
        )
    if variant == "mini":
        size = 20
    if variant == "micro":
        size = 16
    if variant not in ("outline", "mini", "micro"):
        raise ValueError(
            f"SunMoon has no {variant!r} variant; available: outline, solid, mini, micro"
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
                <SvgPath d="M12 2v2" />
                <SvgPath d="M14.837 16.385a6 6 0 1 1-7.223-7.222c.624-.147.97.66.715 1.248a4 4 0 0 0 5.26 5.259c.589-.255 1.396.09 1.248.715" />
                <SvgPath d="M16 12a4 4 0 0 0-4-4" />
                <SvgPath d="m19 5-1.256 1.256" />
                <SvgPath d="M20 12h2" />
    </Svg>
    )


def SunSnow(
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
                <SvgPath d="M10 21v-1" />
                <SvgPath d="M10 4V3" />
                <SvgPath d="M10 9a3 3 0 0 0 0 6" />
                <SvgPath d="m14 20 1.25-2.5L18 18" />
                <SvgPath d="m14 4 1.25 2.5L18 6" />
                <SvgPath d="m17 21-3-6 1.5-3H22" />
                <SvgPath d="m17 3-3 6 1.5 3" />
                <SvgPath d="M2 12h1" />
                <SvgPath d="m20 10-1.5 2 1.5 2" />
                <SvgPath d="m3.64 18.36.7-.7" />
                <SvgPath d="m4.34 6.34-.7-.7" />
        </Svg>
        )
    if variant == "mini":
        size = 20
    if variant == "micro":
        size = 16
    if variant not in ("outline", "mini", "micro"):
        raise ValueError(
            f"SunSnow has no {variant!r} variant; available: outline, solid, mini, micro"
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
                <SvgPath d="M10 21v-1" />
                <SvgPath d="M10 4V3" />
                <SvgPath d="M10 9a3 3 0 0 0 0 6" />
                <SvgPath d="m14 20 1.25-2.5L18 18" />
                <SvgPath d="m14 4 1.25 2.5L18 6" />
                <SvgPath d="m17 21-3-6 1.5-3H22" />
                <SvgPath d="m17 3-3 6 1.5 3" />
                <SvgPath d="M2 12h1" />
                <SvgPath d="m20 10-1.5 2 1.5 2" />
                <SvgPath d="m3.64 18.36.7-.7" />
                <SvgPath d="m4.34 6.34-.7-.7" />
    </Svg>
    )
