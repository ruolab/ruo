from __future__ import annotations

from typing import Any

from ruo import Element
from ruo.svg import Svg, SvgPath

__all__ = ["SprayCan"]


def SprayCan(
    size: int = 24,
    variant: str = "outline",
    color: str | None = None,
    strokeWidth: float = 1.5,
    className: str = "",
    **props: Any,
) -> Element:
    if variant != "outline":
        raise ValueError(
            f"SprayCan has no {variant!r} variant; available: outline"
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
            <SvgPath d="m12 19 8-3" />
            <SvgPath d="M14 6h-2" />
            <SvgPath d="M18 8.172V5a1 1 0 0 0-1-1h-2a1 1 0 0 0-1 1v3.172" />
            <SvgPath d="m20 11-8 3" />
            <SvgPath d="M20 20a2 2 0 0 1-2 2h-4a2 2 0 0 1-2-2v-9a3 3 0 0 1 3-3h2a3 3 0 0 1 3 3z" />
            <SvgPath d="M4 10h.01" />
            <SvgPath d="M4 2h.01" />
            <SvgPath d="M4 6h.01" />
            <SvgPath d="M8 4h.01" />
            <SvgPath d="M8 8h.01" />
    </Svg>
    )
