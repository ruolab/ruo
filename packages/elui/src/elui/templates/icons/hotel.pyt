from __future__ import annotations

from typing import Any

from ruo import Element
from ruo.svg import Svg, SvgPath, SvgRect

__all__ = ["Hotel"]


def Hotel(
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
                <SvgPath d="M10 22v-6.57" />
                <SvgPath d="M12 11h.01" />
                <SvgPath d="M12 7h.01" />
                <SvgPath d="M14 15.43V22" />
                <SvgPath d="M15 16a5 5 0 0 0-6 0" />
                <SvgPath d="M16 11h.01" />
                <SvgPath d="M16 7h.01" />
                <SvgPath d="M8 11h.01" />
                <SvgPath d="M8 7h.01" />
                <SvgRect x={4} y={2} width={16} height={20} rx={2} />
        </Svg>
        )
    if variant == "mini":
        size = 20
    if variant == "micro":
        size = 16
    if variant not in ("outline", "mini", "micro"):
        raise ValueError(
            f"Hotel has no {variant!r} variant; available: outline, solid, mini, micro"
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
                <SvgPath d="M10 22v-6.57" />
                <SvgPath d="M12 11h.01" />
                <SvgPath d="M12 7h.01" />
                <SvgPath d="M14 15.43V22" />
                <SvgPath d="M15 16a5 5 0 0 0-6 0" />
                <SvgPath d="M16 11h.01" />
                <SvgPath d="M16 7h.01" />
                <SvgPath d="M8 11h.01" />
                <SvgPath d="M8 7h.01" />
                <SvgRect x={4} y={2} width={16} height={20} rx={2} />
    </Svg>
    )
