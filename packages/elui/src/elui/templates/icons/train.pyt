from __future__ import annotations

from typing import Any

from ruo import Element
from ruo.svg import Svg, SvgPath, SvgRect

__all__ = ["Train", "TrainFront", "TrainFrontTunnel", "TrainHighSpeed", "TrainTrack"]


def Train(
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
                <SvgRect width={16} height={16} x={4} y={3} rx={2} />
                <SvgPath d="M4 11h16" />
                <SvgPath d="M12 3v8" />
                <SvgPath d="m8 19-2 3" />
                <SvgPath d="m18 22-2-3" />
                <SvgPath d="M8 15h.01" />
                <SvgPath d="M16 15h.01" />
        </Svg>
        )
    if variant == "mini":
        size = 20
    if variant == "micro":
        size = 16
    if variant not in ("outline", "mini", "micro"):
        raise ValueError(
            f"Train has no {variant!r} variant; available: outline, solid, mini, micro"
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
                <SvgRect width={16} height={16} x={4} y={3} rx={2} />
                <SvgPath d="M4 11h16" />
                <SvgPath d="M12 3v8" />
                <SvgPath d="m8 19-2 3" />
                <SvgPath d="m18 22-2-3" />
                <SvgPath d="M8 15h.01" />
                <SvgPath d="M16 15h.01" />
    </Svg>
    )


def TrainFront(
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
                <SvgPath d="M8 3.1V7a4 4 0 0 0 8 0V3.1" />
                <SvgPath d="m9 15-1-1" />
                <SvgPath d="m15 15 1-1" />
                <SvgPath d="M9 19c-2.8 0-5-2.2-5-5v-4a8 8 0 0 1 16 0v4c0 2.8-2.2 5-5 5Z" />
                <SvgPath d="m8 19-2 3" />
                <SvgPath d="m16 19 2 3" />
        </Svg>
        )
    if variant == "mini":
        size = 20
    if variant == "micro":
        size = 16
    if variant not in ("outline", "mini", "micro"):
        raise ValueError(
            f"TrainFront has no {variant!r} variant; available: outline, solid, mini, micro"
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
                <SvgPath d="M8 3.1V7a4 4 0 0 0 8 0V3.1" />
                <SvgPath d="m9 15-1-1" />
                <SvgPath d="m15 15 1-1" />
                <SvgPath d="M9 19c-2.8 0-5-2.2-5-5v-4a8 8 0 0 1 16 0v4c0 2.8-2.2 5-5 5Z" />
                <SvgPath d="m8 19-2 3" />
                <SvgPath d="m16 19 2 3" />
    </Svg>
    )


def TrainFrontTunnel(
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
                <SvgPath d="M2 22V12a10 10 0 1 1 20 0v10" />
                <SvgPath d="M15 6.8v1.4a3 2.8 0 1 1-6 0V6.8" />
                <SvgPath d="M10 15h.01" />
                <SvgPath d="M14 15h.01" />
                <SvgPath d="M10 19a4 4 0 0 1-4-4v-3a6 6 0 1 1 12 0v3a4 4 0 0 1-4 4Z" />
                <SvgPath d="m9 19-2 3" />
                <SvgPath d="m15 19 2 3" />
        </Svg>
        )
    if variant == "mini":
        size = 20
    if variant == "micro":
        size = 16
    if variant not in ("outline", "mini", "micro"):
        raise ValueError(
            f"TrainFrontTunnel has no {variant!r} variant; available: outline, solid, mini, micro"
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
                <SvgPath d="M2 22V12a10 10 0 1 1 20 0v10" />
                <SvgPath d="M15 6.8v1.4a3 2.8 0 1 1-6 0V6.8" />
                <SvgPath d="M10 15h.01" />
                <SvgPath d="M14 15h.01" />
                <SvgPath d="M10 19a4 4 0 0 1-4-4v-3a6 6 0 1 1 12 0v3a4 4 0 0 1-4 4Z" />
                <SvgPath d="m9 19-2 3" />
                <SvgPath d="m15 19 2 3" />
    </Svg>
    )


def TrainHighSpeed(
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
                <SvgPath d="M2 21h20" />
                <SvgPath d="M2 3c4 0 11 0 18 7 2 2 4 7-2 7H2" />
                <SvgPath d="M2 9h3a1 1 0 0 1 0 4H2" />
                <SvgPath d="M9 4c0 4 3 7 11 7" />
        </Svg>
        )
    if variant == "mini":
        size = 20
    if variant == "micro":
        size = 16
    if variant not in ("outline", "mini", "micro"):
        raise ValueError(
            f"TrainHighSpeed has no {variant!r} variant; available: outline, solid, mini, micro"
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
                <SvgPath d="M2 21h20" />
                <SvgPath d="M2 3c4 0 11 0 18 7 2 2 4 7-2 7H2" />
                <SvgPath d="M2 9h3a1 1 0 0 1 0 4H2" />
                <SvgPath d="M9 4c0 4 3 7 11 7" />
    </Svg>
    )


def TrainTrack(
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
                <SvgPath d="M2 17 17 2" />
                <SvgPath d="m2 14 8 8" />
                <SvgPath d="m5 11 8 8" />
                <SvgPath d="m8 8 8 8" />
                <SvgPath d="m11 5 8 8" />
                <SvgPath d="m14 2 8 8" />
                <SvgPath d="M7 22 22 7" />
        </Svg>
        )
    if variant == "mini":
        size = 20
    if variant == "micro":
        size = 16
    if variant not in ("outline", "mini", "micro"):
        raise ValueError(
            f"TrainTrack has no {variant!r} variant; available: outline, solid, mini, micro"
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
                <SvgPath d="M2 17 17 2" />
                <SvgPath d="m2 14 8 8" />
                <SvgPath d="m5 11 8 8" />
                <SvgPath d="m8 8 8 8" />
                <SvgPath d="m11 5 8 8" />
                <SvgPath d="m14 2 8 8" />
                <SvgPath d="M7 22 22 7" />
    </Svg>
    )
