from __future__ import annotations

from typing import Any

from ruo import Element
from ruo.svg import Svg, SvgPath, SvgRect

__all__ = ["Binary"]


def Binary(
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
                <SvgRect x={14} y={14} width={4} height={6} rx={2} />
                <SvgRect x={6} y={4} width={4} height={6} rx={2} />
                <SvgPath d="M6 20h4" />
                <SvgPath d="M14 10h4" />
                <SvgPath d="M6 14h2v6" />
                <SvgPath d="M14 4h2v6" />
        </Svg>
        )
    if variant == "mini":
        size = 20
    if variant == "micro":
        size = 16
    if variant not in ("outline", "mini", "micro"):
        raise ValueError(
            f"Binary has no {variant!r} variant; available: outline, solid, mini, micro"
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
                <SvgRect x={14} y={14} width={4} height={6} rx={2} />
                <SvgRect x={6} y={4} width={4} height={6} rx={2} />
                <SvgPath d="M6 20h4" />
                <SvgPath d="M14 10h4" />
                <SvgPath d="M6 14h2v6" />
                <SvgPath d="M14 4h2v6" />
    </Svg>
    )
