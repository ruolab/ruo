from __future__ import annotations

from typing import Any

from ruo import Element
from ruo.svg import Svg, SvgCircle, SvgPath, SvgRect

__all__ = ["BoomBox"]


def BoomBox(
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
                <SvgPath d="M4 9V5a2 2 0 0 1 2-2h12a2 2 0 0 1 2 2v4" />
                <SvgPath d="M8 8v1" />
                <SvgPath d="M12 8v1" />
                <SvgPath d="M16 8v1" />
                <SvgRect width={20} height={12} x={2} y={9} rx={2} />
                <SvgCircle cx={8} cy={15} r={2} />
                <SvgCircle cx={16} cy={15} r={2} />
        </Svg>
        )
    if variant == "mini":
        size = 20
    if variant == "micro":
        size = 16
    if variant not in ("outline", "mini", "micro"):
        raise ValueError(
            f"BoomBox has no {variant!r} variant; available: outline, solid, mini, micro"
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
                <SvgPath d="M4 9V5a2 2 0 0 1 2-2h12a2 2 0 0 1 2 2v4" />
                <SvgPath d="M8 8v1" />
                <SvgPath d="M12 8v1" />
                <SvgPath d="M16 8v1" />
                <SvgRect width={20} height={12} x={2} y={9} rx={2} />
                <SvgCircle cx={8} cy={15} r={2} />
                <SvgCircle cx={16} cy={15} r={2} />
    </Svg>
    )
