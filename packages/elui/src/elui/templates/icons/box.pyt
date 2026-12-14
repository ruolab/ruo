from __future__ import annotations

from typing import Any

from ruo import Element
from ruo.svg import Svg, SvgPath

__all__ = ["Box", "BoxDashed", "BoxSelect"]


def Box(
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
                <SvgPath d="M21 8a2 2 0 0 0-1-1.73l-7-4a2 2 0 0 0-2 0l-7 4A2 2 0 0 0 3 8v8a2 2 0 0 0 1 1.73l7 4a2 2 0 0 0 2 0l7-4A2 2 0 0 0 21 16Z" />
                <SvgPath d="m3.3 7 8.7 5 8.7-5" />
                <SvgPath d="M12 22V12" />
        </Svg>
        )
    if variant == "mini":
        size = 20
    if variant == "micro":
        size = 16
    if variant not in ("outline", "mini", "micro"):
        raise ValueError(
            f"Box has no {variant!r} variant; available: outline, solid, mini, micro"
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
                <SvgPath d="M21 8a2 2 0 0 0-1-1.73l-7-4a2 2 0 0 0-2 0l-7 4A2 2 0 0 0 3 8v8a2 2 0 0 0 1 1.73l7 4a2 2 0 0 0 2 0l7-4A2 2 0 0 0 21 16Z" />
                <SvgPath d="m3.3 7 8.7 5 8.7-5" />
                <SvgPath d="M12 22V12" />
    </Svg>
    )


def BoxDashed(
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
                <SvgPath d="M12 12v3" />
                <SvgPath d="M12 22v-3" />
                <SvgPath d="m18.268 18.732 1.732-1a2 2 0 0 0 1-1.733V14" />
                <SvgPath d="M20.7 7 18 8.552" />
                <SvgPath d="M21 10V8a2 2 0 0 0-1-1.73l-1.732-1" />
                <SvgPath d="M3 10V8a2 2 0 0 1 1-1.73l1.732-1" />
                <SvgPath d="M3.3 7 6 8.552" />
                <SvgPath d="m5.732 18.732-1.732-1A2 2 0 0 1 3 16v-2" />
                <SvgPath d="m9.268 20.732 1.732 1a2 2 0 0 0 2-.002l1.732-.998" />
                <SvgPath d="m9.268 3.27 1.732-1a2 2 0 0 1 2 0l1.732 1" />
                <SvgPath d="m9.468 10.54 2.533 1.462 2.533-1.463" />
        </Svg>
        )
    if variant == "mini":
        size = 20
    if variant == "micro":
        size = 16
    if variant not in ("outline", "mini", "micro"):
        raise ValueError(
            f"BoxDashed has no {variant!r} variant; available: outline, solid, mini, micro"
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
                <SvgPath d="M12 12v3" />
                <SvgPath d="M12 22v-3" />
                <SvgPath d="m18.268 18.732 1.732-1a2 2 0 0 0 1-1.733V14" />
                <SvgPath d="M20.7 7 18 8.552" />
                <SvgPath d="M21 10V8a2 2 0 0 0-1-1.73l-1.732-1" />
                <SvgPath d="M3 10V8a2 2 0 0 1 1-1.73l1.732-1" />
                <SvgPath d="M3.3 7 6 8.552" />
                <SvgPath d="m5.732 18.732-1.732-1A2 2 0 0 1 3 16v-2" />
                <SvgPath d="m9.268 20.732 1.732 1a2 2 0 0 0 2-.002l1.732-.998" />
                <SvgPath d="m9.268 3.27 1.732-1a2 2 0 0 1 2 0l1.732 1" />
                <SvgPath d="m9.468 10.54 2.533 1.462 2.533-1.463" />
    </Svg>
    )


def BoxSelect(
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
                <SvgPath d="M5 3a2 2 0 0 0-2 2" />
                <SvgPath d="M19 3a2 2 0 0 1 2 2" />
                <SvgPath d="M21 19a2 2 0 0 1-2 2" />
                <SvgPath d="M5 21a2 2 0 0 1-2-2" />
                <SvgPath d="M9 3h1" />
                <SvgPath d="M9 21h1" />
                <SvgPath d="M14 3h1" />
                <SvgPath d="M14 21h1" />
                <SvgPath d="M3 9v1" />
                <SvgPath d="M21 9v1" />
                <SvgPath d="M3 14v1" />
                <SvgPath d="M21 14v1" />
        </Svg>
        )
    if variant == "mini":
        size = 20
    if variant == "micro":
        size = 16
    if variant not in ("outline", "mini", "micro"):
        raise ValueError(
            f"BoxSelect has no {variant!r} variant; available: outline, solid, mini, micro"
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
                <SvgPath d="M5 3a2 2 0 0 0-2 2" />
                <SvgPath d="M19 3a2 2 0 0 1 2 2" />
                <SvgPath d="M21 19a2 2 0 0 1-2 2" />
                <SvgPath d="M5 21a2 2 0 0 1-2-2" />
                <SvgPath d="M9 3h1" />
                <SvgPath d="M9 21h1" />
                <SvgPath d="M14 3h1" />
                <SvgPath d="M14 21h1" />
                <SvgPath d="M3 9v1" />
                <SvgPath d="M21 9v1" />
                <SvgPath d="M3 14v1" />
                <SvgPath d="M21 14v1" />
    </Svg>
    )
