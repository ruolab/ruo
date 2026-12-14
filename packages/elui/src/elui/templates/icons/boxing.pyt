from __future__ import annotations

from typing import Any

from ruo import Element
from ruo.svg import Svg, SvgPath

__all__ = ["BoxingGlove"]


def BoxingGlove(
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
                <SvgPath d="M12 17h3" />
                <SvgPath d="M5 7a2 2 0 0 0-2 2v2.5a5.5 5.5 0 0 0 4.1 5.32c.501.132.9.554.9 1.072V20a2 2 0 0 0 2 2h7a2 2 0 0 0 2-2v-2a1 1 0 0 1 .293-.707C20.293 16.293 21 14 21 12V7a5 5 0 0 0-5-5h-4a5 5 0 0 0-5 5z" />
                <SvgPath d="M7 7v4" />
        </Svg>
        )
    if variant == "mini":
        size = 20
    if variant == "micro":
        size = 16
    if variant not in ("outline", "mini", "micro"):
        raise ValueError(
            f"BoxingGlove has no {variant!r} variant; available: outline, solid, mini, micro"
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
                <SvgPath d="M12 17h3" />
                <SvgPath d="M5 7a2 2 0 0 0-2 2v2.5a5.5 5.5 0 0 0 4.1 5.32c.501.132.9.554.9 1.072V20a2 2 0 0 0 2 2h7a2 2 0 0 0 2-2v-2a1 1 0 0 1 .293-.707C20.293 16.293 21 14 21 12V7a5 5 0 0 0-5-5h-4a5 5 0 0 0-5 5z" />
                <SvgPath d="M7 7v4" />
    </Svg>
    )
