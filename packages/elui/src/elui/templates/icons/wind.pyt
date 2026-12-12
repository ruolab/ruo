from __future__ import annotations

from typing import Any

from ruo import Element
from ruo.svg import Svg, SvgPath

__all__ = ["Wind", "WindArrowDown", "WindArrowUp"]


def Wind(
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
                <SvgPath d="M12.8 19.6A2 2 0 1 0 14 16H2" />
                <SvgPath d="M17.5 8a2.5 2.5 0 1 1 2 4H2" />
                <SvgPath d="M9.8 4.4A2 2 0 1 1 11 8H2" />
        </Svg>
        )
    if variant == "mini":
        size = 20
    if variant == "micro":
        size = 16
    if variant not in ("outline", "mini", "micro"):
        raise ValueError(
            f"Wind has no {variant!r} variant; available: outline, solid, mini, micro"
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
                <SvgPath d="M12.8 19.6A2 2 0 1 0 14 16H2" />
                <SvgPath d="M17.5 8a2.5 2.5 0 1 1 2 4H2" />
                <SvgPath d="M9.8 4.4A2 2 0 1 1 11 8H2" />
    </Svg>
    )


def WindArrowDown(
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
                <SvgPath d="M11 3v6" />
                <SvgPath d="M12.8 20.6A2 2 0 1 0 14 17H2" />
                <SvgPath d="M17.5 9a2.5 2.5 0 1 1 2 4H2" />
                <SvgPath d="m8 6 3 3 3-3" />
        </Svg>
        )
    if variant == "mini":
        size = 20
    if variant == "micro":
        size = 16
    if variant not in ("outline", "mini", "micro"):
        raise ValueError(
            f"WindArrowDown has no {variant!r} variant; available: outline, solid, mini, micro"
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
                <SvgPath d="M11 3v6" />
                <SvgPath d="M12.8 20.6A2 2 0 1 0 14 17H2" />
                <SvgPath d="M17.5 9a2.5 2.5 0 1 1 2 4H2" />
                <SvgPath d="m8 6 3 3 3-3" />
    </Svg>
    )


def WindArrowUp(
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
                <SvgPath d="M11 3v6" />
                <SvgPath d="M12.8 20.6A2 2 0 1 0 14 17H2" />
                <SvgPath d="M17.5 9a2.5 2.5 0 1 1 2 4H2" />
                <SvgPath d="m8 6 3-3 3 3" />
        </Svg>
        )
    if variant == "mini":
        size = 20
    if variant == "micro":
        size = 16
    if variant not in ("outline", "mini", "micro"):
        raise ValueError(
            f"WindArrowUp has no {variant!r} variant; available: outline, solid, mini, micro"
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
                <SvgPath d="M11 3v6" />
                <SvgPath d="M12.8 20.6A2 2 0 1 0 14 17H2" />
                <SvgPath d="M17.5 9a2.5 2.5 0 1 1 2 4H2" />
                <SvgPath d="m8 6 3-3 3 3" />
    </Svg>
    )
