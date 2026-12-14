from __future__ import annotations

from typing import Any

from ruo import Element
from ruo.svg import Svg, SvgLine, SvgPath, SvgRect

__all__ = ["Calculator"]


def Calculator(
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
                <SvgRect width={16} height={20} x={4} y={2} rx={2} />
                <SvgLine x1={8} x2={16} y1={6} y2={6} />
                <SvgLine x1={16} x2={16} y1={14} y2={18} />
                <SvgPath d="M16 10h.01" />
                <SvgPath d="M12 10h.01" />
                <SvgPath d="M8 10h.01" />
                <SvgPath d="M12 14h.01" />
                <SvgPath d="M8 14h.01" />
                <SvgPath d="M12 18h.01" />
                <SvgPath d="M8 18h.01" />
        </Svg>
        )
    if variant == "mini":
        size = 20
    if variant == "micro":
        size = 16
    if variant not in ("outline", "mini", "micro"):
        raise ValueError(
            f"Calculator has no {variant!r} variant; available: outline, solid, mini, micro"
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
                <SvgRect width={16} height={20} x={4} y={2} rx={2} />
                <SvgLine x1={8} x2={16} y1={6} y2={6} />
                <SvgLine x1={16} x2={16} y1={14} y2={18} />
                <SvgPath d="M16 10h.01" />
                <SvgPath d="M12 10h.01" />
                <SvgPath d="M8 10h.01" />
                <SvgPath d="M12 14h.01" />
                <SvgPath d="M8 14h.01" />
                <SvgPath d="M12 18h.01" />
                <SvgPath d="M8 18h.01" />
    </Svg>
    )
