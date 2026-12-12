from __future__ import annotations

from typing import Any

from ruo import Element
from ruo.svg import Svg, SvgCircle, SvgPath, SvgRect

__all__ = ["CircuitBoard"]


def CircuitBoard(
    size: int = 24,
    variant: str = "outline",
    color: str | None = None,
    strokeWidth: float = 1.5,
    className: str = "",
    **props: Any,
) -> Element:
    if variant != "outline":
        raise ValueError(
            f"CircuitBoard has no {variant!r} variant; available: outline"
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
            <SvgPath d="M11 9h4a2 2 0 0 0 2-2V3" />
            <SvgCircle cx={9} cy={9} r={2} />
            <SvgPath d="M7 21v-4a2 2 0 0 1 2-2h4" />
            <SvgCircle cx={15} cy={15} r={2} />
    </Svg>
    )
