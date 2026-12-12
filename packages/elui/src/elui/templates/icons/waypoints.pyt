from __future__ import annotations

from typing import Any

from ruo import Element
from ruo.svg import Svg, SvgCircle, SvgPath

__all__ = ["Waypoints"]


def Waypoints(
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
                <SvgPath d="m10.586 5.414-5.172 5.172" />
                <SvgPath d="m18.586 13.414-5.172 5.172" />
                <SvgPath d="M6 12h12" />
                <SvgCircle cx={12} cy={20} r={2} />
                <SvgCircle cx={12} cy={4} r={2} />
                <SvgCircle cx={20} cy={12} r={2} />
                <SvgCircle cx={4} cy={12} r={2} />
        </Svg>
        )
    if variant == "mini":
        size = 20
    if variant == "micro":
        size = 16
    if variant not in ("outline", "mini", "micro"):
        raise ValueError(
            f"Waypoints has no {variant!r} variant; available: outline, solid, mini, micro"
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
                <SvgPath d="m10.586 5.414-5.172 5.172" />
                <SvgPath d="m18.586 13.414-5.172 5.172" />
                <SvgPath d="M6 12h12" />
                <SvgCircle cx={12} cy={20} r={2} />
                <SvgCircle cx={12} cy={4} r={2} />
                <SvgCircle cx={20} cy={12} r={2} />
                <SvgCircle cx={4} cy={12} r={2} />
    </Svg>
    )
