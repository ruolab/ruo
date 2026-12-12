from __future__ import annotations

from typing import Any

from ruo import Element
from ruo.svg import Svg, SvgCircle, SvgPath

__all__ = ["Route", "RouteArrowRight", "RouteOff"]


def Route(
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
                <SvgPath d="M9 5h8.5a1 1 0 0 1 0 7h-11a1 1 0 0 0 0 7H15" />
                <SvgCircle cx={18} cy={19} r={3} />
                <SvgCircle cx={6} cy={5} r={3} />
        </Svg>
        )
    if variant == "mini":
        size = 20
    if variant == "micro":
        size = 16
    if variant not in ("outline", "mini", "micro"):
        raise ValueError(
            f"Route has no {variant!r} variant; available: outline, solid, mini, micro"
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
                <SvgPath d="M9 5h8.5a1 1 0 0 1 0 7h-11a1 1 0 0 0 0 7H15" />
                <SvgCircle cx={18} cy={19} r={3} />
                <SvgCircle cx={6} cy={5} r={3} />
    </Svg>
    )


def RouteArrowRight(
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
                <SvgPath d="m18 22 3-3-3-3" />
                <SvgPath d="M9 5h8.5a1 1 0 0 1 0 7h-11a1 1 0 0 0 0 7H21" />
                <SvgCircle cx={6} cy={5} r={3} />
        </Svg>
        )
    if variant == "mini":
        size = 20
    if variant == "micro":
        size = 16
    if variant not in ("outline", "mini", "micro"):
        raise ValueError(
            f"RouteArrowRight has no {variant!r} variant; available: outline, solid, mini, micro"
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
                <SvgPath d="m18 22 3-3-3-3" />
                <SvgPath d="M9 5h8.5a1 1 0 0 1 0 7h-11a1 1 0 0 0 0 7H21" />
                <SvgCircle cx={6} cy={5} r={3} />
    </Svg>
    )


def RouteOff(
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
                <SvgCircle cx={6} cy={19} r={3} />
                <SvgPath d="M9 19h8.5c.4 0 .9-.1 1.3-.2" />
                <SvgPath d="M5.2 5.2A3.5 3.53 0 0 0 6.5 12H12" />
                <SvgPath d="m2 2 20 20" />
                <SvgPath d="M21 15.3a3.5 3.5 0 0 0-3.3-3.3" />
                <SvgPath d="M15 5h-4.3" />
                <SvgCircle cx={18} cy={5} r={3} />
        </Svg>
        )
    if variant == "mini":
        size = 20
    if variant == "micro":
        size = 16
    if variant not in ("outline", "mini", "micro"):
        raise ValueError(
            f"RouteOff has no {variant!r} variant; available: outline, solid, mini, micro"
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
                <SvgCircle cx={6} cy={19} r={3} />
                <SvgPath d="M9 19h8.5c.4 0 .9-.1 1.3-.2" />
                <SvgPath d="M5.2 5.2A3.5 3.53 0 0 0 6.5 12H12" />
                <SvgPath d="m2 2 20 20" />
                <SvgPath d="M21 15.3a3.5 3.5 0 0 0-3.3-3.3" />
                <SvgPath d="M15 5h-4.3" />
                <SvgCircle cx={18} cy={5} r={3} />
    </Svg>
    )
