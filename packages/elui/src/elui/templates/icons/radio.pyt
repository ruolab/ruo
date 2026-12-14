from __future__ import annotations

from typing import Any

from ruo import Element
from ruo.svg import Svg, SvgCircle, SvgPath, SvgRect

__all__ = ["Radio", "RadioOff", "RadioReceiver", "RadioTower"]


def Radio(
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
                <SvgPath d="M16.247 7.761a6 6 0 0 1 0 8.478" />
                <SvgPath d="M19.075 4.933a10 10 0 0 1 0 14.134" />
                <SvgPath d="M4.925 19.067a10 10 0 0 1 0-14.134" />
                <SvgPath d="M7.753 16.239a6 6 0 0 1 0-8.478" />
                <SvgCircle cx={12} cy={12} r={2} />
        </Svg>
        )
    if variant == "mini":
        size = 20
    if variant == "micro":
        size = 16
    if variant not in ("outline", "mini", "micro"):
        raise ValueError(
            f"Radio has no {variant!r} variant; available: outline, solid, mini, micro"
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
                <SvgPath d="M16.247 7.761a6 6 0 0 1 0 8.478" />
                <SvgPath d="M19.075 4.933a10 10 0 0 1 0 14.134" />
                <SvgPath d="M4.925 19.067a10 10 0 0 1 0-14.134" />
                <SvgPath d="M7.753 16.239a6 6 0 0 1 0-8.478" />
                <SvgCircle cx={12} cy={12} r={2} />
    </Svg>
    )


def RadioOff(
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
                <SvgPath d="M13.414 13.414a2 2 0 1 1-2.828-2.828" />
                <SvgPath d="M16.247 7.761a6 6 0 0 1 1.744 4.572" />
                <SvgPath d="M19.075 4.933a10 10 0 0 1 2.234 10.72" />
                <SvgPath d="m2 2 20 20" />
                <SvgPath d="M4.925 19.067a10 10 0 0 1 0-14.134" />
                <SvgPath d="M7.753 16.239a6 6 0 0 1 0-8.478" />
        </Svg>
        )
    if variant == "mini":
        size = 20
    if variant == "micro":
        size = 16
    if variant not in ("outline", "mini", "micro"):
        raise ValueError(
            f"RadioOff has no {variant!r} variant; available: outline, solid, mini, micro"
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
                <SvgPath d="M13.414 13.414a2 2 0 1 1-2.828-2.828" />
                <SvgPath d="M16.247 7.761a6 6 0 0 1 1.744 4.572" />
                <SvgPath d="M19.075 4.933a10 10 0 0 1 2.234 10.72" />
                <SvgPath d="m2 2 20 20" />
                <SvgPath d="M4.925 19.067a10 10 0 0 1 0-14.134" />
                <SvgPath d="M7.753 16.239a6 6 0 0 1 0-8.478" />
    </Svg>
    )


def RadioReceiver(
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
                <SvgPath d="M5 16v2" />
                <SvgPath d="M19 16v2" />
                <SvgRect width={20} height={8} x={2} y={8} rx={2} />
                <SvgPath d="M18 12h.01" />
        </Svg>
        )
    if variant == "mini":
        size = 20
    if variant == "micro":
        size = 16
    if variant not in ("outline", "mini", "micro"):
        raise ValueError(
            f"RadioReceiver has no {variant!r} variant; available: outline, solid, mini, micro"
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
                <SvgPath d="M5 16v2" />
                <SvgPath d="M19 16v2" />
                <SvgRect width={20} height={8} x={2} y={8} rx={2} />
                <SvgPath d="M18 12h.01" />
    </Svg>
    )


def RadioTower(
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
                <SvgPath d="M4.9 16.1C1 12.2 1 5.8 4.9 1.9" />
                <SvgPath d="M7.8 4.7a6.14 6.14 0 0 0-.8 7.5" />
                <SvgCircle cx={12} cy={9} r={2} />
                <SvgPath d="M16.2 4.8c2 2 2.26 5.11.8 7.47" />
                <SvgPath d="M19.1 1.9a9.96 9.96 0 0 1 0 14.1" />
                <SvgPath d="M9.5 18h5" />
                <SvgPath d="m8 22 4-11 4 11" />
        </Svg>
        )
    if variant == "mini":
        size = 20
    if variant == "micro":
        size = 16
    if variant not in ("outline", "mini", "micro"):
        raise ValueError(
            f"RadioTower has no {variant!r} variant; available: outline, solid, mini, micro"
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
                <SvgPath d="M4.9 16.1C1 12.2 1 5.8 4.9 1.9" />
                <SvgPath d="M7.8 4.7a6.14 6.14 0 0 0-.8 7.5" />
                <SvgCircle cx={12} cy={9} r={2} />
                <SvgPath d="M16.2 4.8c2 2 2.26 5.11.8 7.47" />
                <SvgPath d="M19.1 1.9a9.96 9.96 0 0 1 0 14.1" />
                <SvgPath d="M9.5 18h5" />
                <SvgPath d="m8 22 4-11 4 11" />
    </Svg>
    )
