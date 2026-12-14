from __future__ import annotations

from typing import Any

from ruo import Element
from ruo.svg import Svg, SvgCircle, SvgPath

__all__ = ["Radar"]


def Radar(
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
                <SvgPath d="M19.07 4.93A10 10 0 0 0 6.99 3.34" />
                <SvgPath d="M4 6h.01" />
                <SvgPath d="M2.29 9.62a10 10 0 1 0 19.02-1.27" />
                <SvgPath d="M16.24 7.76a6 6 0 1 0-8.01 8.91" />
                <SvgPath d="M12 18h.01" />
                <SvgPath d="M17.99 11.66a6 6 0 0 1-2.22 5.01" />
                <SvgCircle cx={12} cy={12} r={2} />
                <SvgPath d="m13.41 10.59 5.66-5.66" />
        </Svg>
        )
    if variant == "mini":
        size = 20
    if variant == "micro":
        size = 16
    if variant not in ("outline", "mini", "micro"):
        raise ValueError(
            f"Radar has no {variant!r} variant; available: outline, solid, mini, micro"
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
                <SvgPath d="M19.07 4.93A10 10 0 0 0 6.99 3.34" />
                <SvgPath d="M4 6h.01" />
                <SvgPath d="M2.29 9.62a10 10 0 1 0 19.02-1.27" />
                <SvgPath d="M16.24 7.76a6 6 0 1 0-8.01 8.91" />
                <SvgPath d="M12 18h.01" />
                <SvgPath d="M17.99 11.66a6 6 0 0 1-2.22 5.01" />
                <SvgCircle cx={12} cy={12} r={2} />
                <SvgPath d="m13.41 10.59 5.66-5.66" />
    </Svg>
    )
