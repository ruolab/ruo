from __future__ import annotations

from typing import Any

from ruo import Element
from ruo.svg import Svg, SvgPath, SvgRect

__all__ = ["InspectionPanel"]


def InspectionPanel(
    size: int = 24,
    variant: str = "outline",
    color: str | None = None,
    strokeWidth: float = 1.5,
    className: str = "",
    **props: Any,
) -> Element:
    if variant != "outline":
        raise ValueError(
            f"InspectionPanel has no {variant!r} variant; available: outline"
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
            <SvgRect width={18} height={18} x={3} y={3} rx={2} />
            <SvgPath d="M7 7h.01" />
            <SvgPath d="M17 7h.01" />
            <SvgPath d="M7 17h.01" />
            <SvgPath d="M17 17h.01" />
    </Svg>
    )
