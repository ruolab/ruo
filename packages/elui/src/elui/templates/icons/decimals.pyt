from __future__ import annotations

from typing import Any

from ruo import Element
from ruo.svg import Svg, SvgPath, SvgRect

__all__ = ["DecimalsArrowLeft", "DecimalsArrowRight"]


def DecimalsArrowLeft(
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
                <SvgPath d="m13 21-3-3 3-3" />
                <SvgPath d="M20 18H10" />
                <SvgPath d="M3 11h.01" />
                <SvgRect x={6} y={3} width={5} height={8} rx={2.5} />
        </Svg>
        )
    if variant == "mini":
        size = 20
    if variant == "micro":
        size = 16
    if variant not in ("outline", "mini", "micro"):
        raise ValueError(
            f"DecimalsArrowLeft has no {variant!r} variant; available: outline, solid, mini, micro"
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
                <SvgPath d="m13 21-3-3 3-3" />
                <SvgPath d="M20 18H10" />
                <SvgPath d="M3 11h.01" />
                <SvgRect x={6} y={3} width={5} height={8} rx={2.5} />
    </Svg>
    )


def DecimalsArrowRight(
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
                <SvgPath d="M10 18h10" />
                <SvgPath d="m17 21 3-3-3-3" />
                <SvgPath d="M3 11h.01" />
                <SvgRect x={15} y={3} width={5} height={8} rx={2.5} />
                <SvgRect x={6} y={3} width={5} height={8} rx={2.5} />
        </Svg>
        )
    if variant == "mini":
        size = 20
    if variant == "micro":
        size = 16
    if variant not in ("outline", "mini", "micro"):
        raise ValueError(
            f"DecimalsArrowRight has no {variant!r} variant; available: outline, solid, mini, micro"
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
                <SvgPath d="M10 18h10" />
                <SvgPath d="m17 21 3-3-3-3" />
                <SvgPath d="M3 11h.01" />
                <SvgRect x={15} y={3} width={5} height={8} rx={2.5} />
                <SvgRect x={6} y={3} width={5} height={8} rx={2.5} />
    </Svg>
    )
