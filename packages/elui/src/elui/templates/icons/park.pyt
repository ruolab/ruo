from __future__ import annotations

from typing import Any

from ruo import Element
from ruo.svg import Svg, SvgCircle, SvgPath

__all__ = ["Park"]


def Park(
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
                <SvgPath d="M12 18h10" />
                <SvgPath d="M13.248 9.998A4.5 4.5 0 0 0 11.75 8.6V8a1 1 0 0 0-7.5 0 4.9 4.9 0 0 0 2.25 9H8" />
                <SvgPath d="m15 14-2 6" />
                <SvgPath d="m19 14 2 6" />
                <SvgPath d="M21 14h-8" />
                <SvgPath d="M8 20v-5.922a2 2 0 0 0-.586-1.414L6.5 11.75" />
                <SvgPath d="M9.205 12.795 8 14" />
                <SvgCircle cx={19} cy={6} r={2} />
        </Svg>
        )
    if variant == "mini":
        size = 20
    if variant == "micro":
        size = 16
    if variant not in ("outline", "mini", "micro"):
        raise ValueError(
            f"Park has no {variant!r} variant; available: outline, solid, mini, micro"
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
                <SvgPath d="M12 18h10" />
                <SvgPath d="M13.248 9.998A4.5 4.5 0 0 0 11.75 8.6V8a1 1 0 0 0-7.5 0 4.9 4.9 0 0 0 2.25 9H8" />
                <SvgPath d="m15 14-2 6" />
                <SvgPath d="m19 14 2 6" />
                <SvgPath d="M21 14h-8" />
                <SvgPath d="M8 20v-5.922a2 2 0 0 0-.586-1.414L6.5 11.75" />
                <SvgPath d="M9.205 12.795 8 14" />
                <SvgCircle cx={19} cy={6} r={2} />
    </Svg>
    )
