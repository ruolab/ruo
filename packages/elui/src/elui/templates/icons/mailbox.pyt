from __future__ import annotations

from typing import Any

from ruo import Element
from ruo.svg import Svg, SvgLine, SvgPath, SvgPolyline

__all__ = ["Mailbox"]


def Mailbox(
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
                <SvgPath d="M22 17a2 2 0 0 1-2 2H4a2 2 0 0 1-2-2V9.5C2 7 4 5 6.5 5H18c2.2 0 4 1.8 4 4z" />
                <SvgPolyline points="15,9 18,9 18,11" />
                <SvgPath d="M6.5 5C9 5 11 7 11 9.5V17a2 2 0 0 1-2 2" />
                <SvgLine x1={6} x2={7} y1={10} y2={10} />
        </Svg>
        )
    if variant == "mini":
        size = 20
    if variant == "micro":
        size = 16
    if variant not in ("outline", "mini", "micro"):
        raise ValueError(
            f"Mailbox has no {variant!r} variant; available: outline, solid, mini, micro"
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
                <SvgPath d="M22 17a2 2 0 0 1-2 2H4a2 2 0 0 1-2-2V9.5C2 7 4 5 6.5 5H18c2.2 0 4 1.8 4 4z" />
                <SvgPolyline points="15,9 18,9 18,11" />
                <SvgPath d="M6.5 5C9 5 11 7 11 9.5V17a2 2 0 0 1-2 2" />
                <SvgLine x1={6} x2={7} y1={10} y2={10} />
    </Svg>
    )
