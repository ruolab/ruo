from __future__ import annotations

from typing import Any

from ruo import Element
from ruo.svg import Svg, SvgPath, SvgRect

__all__ = ["TramFront"]


def TramFront(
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
            f"TramFront has no {variant!r} variant; available: outline, solid, mini, micro"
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
