from __future__ import annotations

from typing import Any

from ruo import Element
from ruo.svg import Svg, SvgPath

__all__ = ["Nut", "NutOff"]


def Nut(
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
                <SvgPath d="M16.847 5.847 20 9a7.23 7.23 0 0 1 1.551 7.516C21.241 17.352 21 17.932 21 19v1a1 1 0 0 1-1 1h-1c-1.069 0-1.648.242-2.485.552A7.2 7.2 0 0 1 9.002 20l-3.155-3.153" />
                <SvgPath d="M18.21 5.43c-1.71.69-5.07 1.07-6.71 1.07.46 1.38.91 2.74.61 4.88a.88.88 0 0 1-.73.74c-1.78.28-3.54-.17-4.88-.62 0 1.64-.38 5-1.07 6.71-.21.52-.82.55-1.17.12A10 10 0 0 1 18.33 4.26c.43.35.4.97-.12 1.17" />
                <SvgPath d="M4.93 4.93 3 3a.7.7 0 0 1 0-1" />
        </Svg>
        )
    if variant == "mini":
        size = 20
    if variant == "micro":
        size = 16
    if variant not in ("outline", "mini", "micro"):
        raise ValueError(
            f"Nut has no {variant!r} variant; available: outline, solid, mini, micro"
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
                <SvgPath d="M16.847 5.847 20 9a7.23 7.23 0 0 1 1.551 7.516C21.241 17.352 21 17.932 21 19v1a1 1 0 0 1-1 1h-1c-1.069 0-1.648.242-2.485.552A7.2 7.2 0 0 1 9.002 20l-3.155-3.153" />
                <SvgPath d="M18.21 5.43c-1.71.69-5.07 1.07-6.71 1.07.46 1.38.91 2.74.61 4.88a.88.88 0 0 1-.73.74c-1.78.28-3.54-.17-4.88-.62 0 1.64-.38 5-1.07 6.71-.21.52-.82.55-1.17.12A10 10 0 0 1 18.33 4.26c.43.35.4.97-.12 1.17" />
                <SvgPath d="M4.93 4.93 3 3a.7.7 0 0 1 0-1" />
    </Svg>
    )


def NutOff(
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
                <SvgPath d="M11.868 11.868a.88.88 0 0 1-.488.252c-1.78.28-3.54-.17-4.88-.62 0 1.272-.229 3.578-.653 5.347a10 10 0 0 1-.417 1.363c-.21.52-.82.55-1.17.12a10 10 0 0 1 .677-13.393" />
                <SvgPath d="M12.14 6.485a27.4 27.4 0 0 0 4.707-.638L20 9a7.23 7.23 0 0 1 1.706 7.05" />
                <SvgPath d="m2 2 20 20" />
                <SvgPath d="M20.707 20.707A1 1 0 0 1 20 21h-1c-1.069 0-1.648.242-2.485.552A7.2 7.2 0 0 1 9.002 20l-3.155-3.153" />
                <SvgPath d="M8.356 2.7a10 10 0 0 1 9.974 1.56c.43.35.4.97-.12 1.17a10 10 0 0 1-1.363.417" />
        </Svg>
        )
    if variant == "mini":
        size = 20
    if variant == "micro":
        size = 16
    if variant not in ("outline", "mini", "micro"):
        raise ValueError(
            f"NutOff has no {variant!r} variant; available: outline, solid, mini, micro"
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
                <SvgPath d="M11.868 11.868a.88.88 0 0 1-.488.252c-1.78.28-3.54-.17-4.88-.62 0 1.272-.229 3.578-.653 5.347a10 10 0 0 1-.417 1.363c-.21.52-.82.55-1.17.12a10 10 0 0 1 .677-13.393" />
                <SvgPath d="M12.14 6.485a27.4 27.4 0 0 0 4.707-.638L20 9a7.23 7.23 0 0 1 1.706 7.05" />
                <SvgPath d="m2 2 20 20" />
                <SvgPath d="M20.707 20.707A1 1 0 0 1 20 21h-1c-1.069 0-1.648.242-2.485.552A7.2 7.2 0 0 1 9.002 20l-3.155-3.153" />
                <SvgPath d="M8.356 2.7a10 10 0 0 1 9.974 1.56c.43.35.4.97-.12 1.17a10 10 0 0 1-1.363.417" />
    </Svg>
    )
