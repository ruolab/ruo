from __future__ import annotations

from typing import Any

from ruo import Element
from ruo.svg import Svg, SvgCircle, SvgPath

__all__ = ["DraftingCompass"]


def DraftingCompass(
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
                <SvgPath d="m12.99 6.74 1.93 3.44" />
                <SvgPath d="M19.136 12a10 10 0 0 1-14.271 0" />
                <SvgPath d="m21 21-2.16-3.84" />
                <SvgPath d="m3 21 8.02-14.26" />
                <SvgCircle cx={12} cy={5} r={2} />
        </Svg>
        )
    if variant == "mini":
        size = 20
    if variant == "micro":
        size = 16
    if variant not in ("outline", "mini", "micro"):
        raise ValueError(
            f"DraftingCompass has no {variant!r} variant; available: outline, solid, mini, micro"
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
                <SvgPath d="m12.99 6.74 1.93 3.44" />
                <SvgPath d="M19.136 12a10 10 0 0 1-14.271 0" />
                <SvgPath d="m21 21-2.16-3.84" />
                <SvgPath d="m3 21 8.02-14.26" />
                <SvgCircle cx={12} cy={5} r={2} />
    </Svg>
    )
