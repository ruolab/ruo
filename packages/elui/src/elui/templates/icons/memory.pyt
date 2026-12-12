from __future__ import annotations

from typing import Any

from ruo import Element
from ruo.svg import Svg, SvgPath, SvgRect

__all__ = ["MemoryStick"]


def MemoryStick(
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
                <SvgPath d="M12 12v-2" />
                <SvgPath d="M12 18v-2" />
                <SvgPath d="M16 12v-2" />
                <SvgPath d="M16 18v-2" />
                <SvgPath d="M2 11h1.5" />
                <SvgPath d="M20 18v-2" />
                <SvgPath d="M20.5 11H22" />
                <SvgPath d="M4 18v-2" />
                <SvgPath d="M8 12v-2" />
                <SvgPath d="M8 18v-2" />
                <SvgRect x={2} y={6} width={20} height={10} rx={2} />
        </Svg>
        )
    if variant == "mini":
        size = 20
    if variant == "micro":
        size = 16
    if variant not in ("outline", "mini", "micro"):
        raise ValueError(
            f"MemoryStick has no {variant!r} variant; available: outline, solid, mini, micro"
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
                <SvgPath d="M12 12v-2" />
                <SvgPath d="M12 18v-2" />
                <SvgPath d="M16 12v-2" />
                <SvgPath d="M16 18v-2" />
                <SvgPath d="M2 11h1.5" />
                <SvgPath d="M20 18v-2" />
                <SvgPath d="M20.5 11H22" />
                <SvgPath d="M4 18v-2" />
                <SvgPath d="M8 12v-2" />
                <SvgPath d="M8 18v-2" />
                <SvgRect x={2} y={6} width={20} height={10} rx={2} />
    </Svg>
    )
