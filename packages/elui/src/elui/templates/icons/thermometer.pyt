from __future__ import annotations

from typing import Any

from ruo import Element
from ruo.svg import Svg, SvgPath

__all__ = ["Thermometer", "ThermometerSnowflake", "ThermometerSun"]


def Thermometer(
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
                <SvgPath d="M14 4v10.54a4 4 0 1 1-4 0V4a2 2 0 0 1 4 0" />
        </Svg>
        )
    if variant == "mini":
        size = 20
    if variant == "micro":
        size = 16
    if variant not in ("outline", "mini", "micro"):
        raise ValueError(
            f"Thermometer has no {variant!r} variant; available: outline, solid, mini, micro"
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
                <SvgPath d="M14 4v10.54a4 4 0 1 1-4 0V4a2 2 0 0 1 4 0" />
    </Svg>
    )


def ThermometerSnowflake(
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
                <SvgPath d="m10 20-1.25-2.5L6 18" />
                <SvgPath d="M10 4 8.75 6.5 6 6" />
                <SvgPath d="M10.585 15H10" />
                <SvgPath d="M2 12h6.5L10 9" />
                <SvgPath d="M20 14.54a4 4 0 1 1-4 0V4a2 2 0 0 1 4 0z" />
                <SvgPath d="m4 10 1.5 2L4 14" />
                <SvgPath d="m7 21 3-6-1.5-3" />
                <SvgPath d="m7 3 3 6h2" />
        </Svg>
        )
    if variant == "mini":
        size = 20
    if variant == "micro":
        size = 16
    if variant not in ("outline", "mini", "micro"):
        raise ValueError(
            f"ThermometerSnowflake has no {variant!r} variant; available: outline, solid, mini, micro"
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
                <SvgPath d="m10 20-1.25-2.5L6 18" />
                <SvgPath d="M10 4 8.75 6.5 6 6" />
                <SvgPath d="M10.585 15H10" />
                <SvgPath d="M2 12h6.5L10 9" />
                <SvgPath d="M20 14.54a4 4 0 1 1-4 0V4a2 2 0 0 1 4 0z" />
                <SvgPath d="m4 10 1.5 2L4 14" />
                <SvgPath d="m7 21 3-6-1.5-3" />
                <SvgPath d="m7 3 3 6h2" />
    </Svg>
    )


def ThermometerSun(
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
                <SvgPath d="M12 8a4 4 0 0 0-1.645 7.647" />
                <SvgPath d="M2 12h2" />
                <SvgPath d="M20 14.54a4 4 0 1 1-4 0V4a2 2 0 0 1 4 0z" />
                <SvgPath d="m4.93 4.93 1.41 1.41" />
                <SvgPath d="m6.34 17.66-1.41 1.41" />
        </Svg>
        )
    if variant == "mini":
        size = 20
    if variant == "micro":
        size = 16
    if variant not in ("outline", "mini", "micro"):
        raise ValueError(
            f"ThermometerSun has no {variant!r} variant; available: outline, solid, mini, micro"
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
                <SvgPath d="M12 8a4 4 0 0 0-1.645 7.647" />
                <SvgPath d="M2 12h2" />
                <SvgPath d="M20 14.54a4 4 0 1 1-4 0V4a2 2 0 0 1 4 0z" />
                <SvgPath d="m4.93 4.93 1.41 1.41" />
                <SvgPath d="m6.34 17.66-1.41 1.41" />
    </Svg>
    )
