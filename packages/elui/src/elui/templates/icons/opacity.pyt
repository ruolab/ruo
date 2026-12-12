from __future__ import annotations

from typing import Any

from ruo import Element
from ruo.svg import Svg, SvgPath

__all__ = ["Opacity"]


def Opacity(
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
                <SvgPath d="M12 3h.01" />
                <SvgPath d="M12 9h.01" />
                <SvgPath d="M15 6h.01" />
                <SvgPath d="M18 3h.01" />
                <SvgPath d="M21 6v13a2 2 0 0 1-2 2H6" />
                <SvgPath d="M3 12h.01" />
                <SvgPath d="M3 18h.01" />
                <SvgPath d="M3 6h.01" />
                <SvgPath d="M6 15h.01" />
                <SvgPath d="M6 3h.01" />
                <SvgPath d="M6 9h.01" />
                <SvgPath d="M9 12h.01" />
                <SvgPath d="M9 6h.01" />
        </Svg>
        )
    if variant == "mini":
        size = 20
    if variant == "micro":
        size = 16
    if variant not in ("outline", "mini", "micro"):
        raise ValueError(
            f"Opacity has no {variant!r} variant; available: outline, solid, mini, micro"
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
                <SvgPath d="M12 3h.01" />
                <SvgPath d="M12 9h.01" />
                <SvgPath d="M15 6h.01" />
                <SvgPath d="M18 3h.01" />
                <SvgPath d="M21 6v13a2 2 0 0 1-2 2H6" />
                <SvgPath d="M3 12h.01" />
                <SvgPath d="M3 18h.01" />
                <SvgPath d="M3 6h.01" />
                <SvgPath d="M6 15h.01" />
                <SvgPath d="M6 3h.01" />
                <SvgPath d="M6 9h.01" />
                <SvgPath d="M9 12h.01" />
                <SvgPath d="M9 6h.01" />
    </Svg>
    )
