from __future__ import annotations

from typing import Any

from ruo import Element
from ruo.svg import Svg, SvgPath, SvgRect

__all__ = ["Replace", "ReplaceAll"]


def Replace(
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
                <SvgPath d="M14 4a1 1 0 0 1 1-1" />
                <SvgPath d="M15 10a1 1 0 0 1-1-1" />
                <SvgPath d="M21 4a1 1 0 0 0-1-1" />
                <SvgPath d="M21 9a1 1 0 0 1-1 1" />
                <SvgPath d="m3 7 3 3 3-3" />
                <SvgPath d="M6 10V5a2 2 0 0 1 2-2h2" />
                <SvgRect x={3} y={14} width={7} height={7} rx={1} />
        </Svg>
        )
    if variant == "mini":
        size = 20
    if variant == "micro":
        size = 16
    if variant not in ("outline", "mini", "micro"):
        raise ValueError(
            f"Replace has no {variant!r} variant; available: outline, solid, mini, micro"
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
                <SvgPath d="M14 4a1 1 0 0 1 1-1" />
                <SvgPath d="M15 10a1 1 0 0 1-1-1" />
                <SvgPath d="M21 4a1 1 0 0 0-1-1" />
                <SvgPath d="M21 9a1 1 0 0 1-1 1" />
                <SvgPath d="m3 7 3 3 3-3" />
                <SvgPath d="M6 10V5a2 2 0 0 1 2-2h2" />
                <SvgRect x={3} y={14} width={7} height={7} rx={1} />
    </Svg>
    )


def ReplaceAll(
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
                <SvgPath d="M14 14a1 1 0 0 1 1 1v5a1 1 0 0 1-1 1" />
                <SvgPath d="M14 4a1 1 0 0 1 1-1" />
                <SvgPath d="M15 10a1 1 0 0 1-1-1" />
                <SvgPath d="M19 14a1 1 0 0 1 1 1v5a1 1 0 0 1-1 1" />
                <SvgPath d="M21 4a1 1 0 0 0-1-1" />
                <SvgPath d="M21 9a1 1 0 0 1-1 1" />
                <SvgPath d="m3 7 3 3 3-3" />
                <SvgPath d="M6 10V5a2 2 0 0 1 2-2h2" />
                <SvgRect x={3} y={14} width={7} height={7} rx={1} />
        </Svg>
        )
    if variant == "mini":
        size = 20
    if variant == "micro":
        size = 16
    if variant not in ("outline", "mini", "micro"):
        raise ValueError(
            f"ReplaceAll has no {variant!r} variant; available: outline, solid, mini, micro"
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
                <SvgPath d="M14 14a1 1 0 0 1 1 1v5a1 1 0 0 1-1 1" />
                <SvgPath d="M14 4a1 1 0 0 1 1-1" />
                <SvgPath d="M15 10a1 1 0 0 1-1-1" />
                <SvgPath d="M19 14a1 1 0 0 1 1 1v5a1 1 0 0 1-1 1" />
                <SvgPath d="M21 4a1 1 0 0 0-1-1" />
                <SvgPath d="M21 9a1 1 0 0 1-1 1" />
                <SvgPath d="m3 7 3 3 3-3" />
                <SvgPath d="M6 10V5a2 2 0 0 1 2-2h2" />
                <SvgRect x={3} y={14} width={7} height={7} rx={1} />
    </Svg>
    )
