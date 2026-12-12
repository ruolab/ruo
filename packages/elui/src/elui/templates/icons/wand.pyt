from __future__ import annotations

from typing import Any

from ruo import Element
from ruo.svg import Svg, SvgPath

__all__ = ["Wand", "Wand2", "WandSparkles"]


def Wand(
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
                <SvgPath d="M15 4V2" />
                <SvgPath d="M15 16v-2" />
                <SvgPath d="M8 9h2" />
                <SvgPath d="M20 9h2" />
                <SvgPath d="M17.8 11.8 19 13" />
                <SvgPath d="M15 9h.01" />
                <SvgPath d="M17.8 6.2 19 5" />
                <SvgPath d="m3 21 9-9" />
                <SvgPath d="M12.2 6.2 11 5" />
        </Svg>
        )
    if variant == "mini":
        size = 20
    if variant == "micro":
        size = 16
    if variant not in ("outline", "mini", "micro"):
        raise ValueError(
            f"Wand has no {variant!r} variant; available: outline, solid, mini, micro"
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
                <SvgPath d="M15 4V2" />
                <SvgPath d="M15 16v-2" />
                <SvgPath d="M8 9h2" />
                <SvgPath d="M20 9h2" />
                <SvgPath d="M17.8 11.8 19 13" />
                <SvgPath d="M15 9h.01" />
                <SvgPath d="M17.8 6.2 19 5" />
                <SvgPath d="m3 21 9-9" />
                <SvgPath d="M12.2 6.2 11 5" />
    </Svg>
    )


def Wand2(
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
                <SvgPath d="m21.64 3.64-1.28-1.28a1.21 1.21 0 0 0-1.72 0L2.36 18.64a1.21 1.21 0 0 0 0 1.72l1.28 1.28a1.2 1.2 0 0 0 1.72 0L21.64 5.36a1.2 1.2 0 0 0 0-1.72" />
                <SvgPath d="m14 7 3 3" />
                <SvgPath d="M5 6v4" />
                <SvgPath d="M19 14v4" />
                <SvgPath d="M10 2v2" />
                <SvgPath d="M7 8H3" />
                <SvgPath d="M21 16h-4" />
                <SvgPath d="M11 3H9" />
        </Svg>
        )
    if variant == "mini":
        size = 20
    if variant == "micro":
        size = 16
    if variant not in ("outline", "mini", "micro"):
        raise ValueError(
            f"Wand2 has no {variant!r} variant; available: outline, solid, mini, micro"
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
                <SvgPath d="m21.64 3.64-1.28-1.28a1.21 1.21 0 0 0-1.72 0L2.36 18.64a1.21 1.21 0 0 0 0 1.72l1.28 1.28a1.2 1.2 0 0 0 1.72 0L21.64 5.36a1.2 1.2 0 0 0 0-1.72" />
                <SvgPath d="m14 7 3 3" />
                <SvgPath d="M5 6v4" />
                <SvgPath d="M19 14v4" />
                <SvgPath d="M10 2v2" />
                <SvgPath d="M7 8H3" />
                <SvgPath d="M21 16h-4" />
                <SvgPath d="M11 3H9" />
    </Svg>
    )


def WandSparkles(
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
                <SvgPath d="m21.64 3.64-1.28-1.28a1.21 1.21 0 0 0-1.72 0L2.36 18.64a1.21 1.21 0 0 0 0 1.72l1.28 1.28a1.2 1.2 0 0 0 1.72 0L21.64 5.36a1.2 1.2 0 0 0 0-1.72" />
                <SvgPath d="m14 7 3 3" />
                <SvgPath d="M5 6v4" />
                <SvgPath d="M19 14v4" />
                <SvgPath d="M10 2v2" />
                <SvgPath d="M7 8H3" />
                <SvgPath d="M21 16h-4" />
                <SvgPath d="M11 3H9" />
        </Svg>
        )
    if variant == "mini":
        size = 20
    if variant == "micro":
        size = 16
    if variant not in ("outline", "mini", "micro"):
        raise ValueError(
            f"WandSparkles has no {variant!r} variant; available: outline, solid, mini, micro"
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
                <SvgPath d="m21.64 3.64-1.28-1.28a1.21 1.21 0 0 0-1.72 0L2.36 18.64a1.21 1.21 0 0 0 0 1.72l1.28 1.28a1.2 1.2 0 0 0 1.72 0L21.64 5.36a1.2 1.2 0 0 0 0-1.72" />
                <SvgPath d="m14 7 3 3" />
                <SvgPath d="M5 6v4" />
                <SvgPath d="M19 14v4" />
                <SvgPath d="M10 2v2" />
                <SvgPath d="M7 8H3" />
                <SvgPath d="M21 16h-4" />
                <SvgPath d="M11 3H9" />
    </Svg>
    )
