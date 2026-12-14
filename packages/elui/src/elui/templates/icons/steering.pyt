from __future__ import annotations

from typing import Any

from ruo import Element
from ruo.svg import Svg, SvgCircle, SvgPath

__all__ = ["SteeringWheel"]


def SteeringWheel(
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
                <SvgPath d="M10.07 11.483 2.341 9.412" />
                <SvgPath d="M12 22v-8" />
                <SvgPath d="m13.933 11.483 7.728-2.071" />
                <SvgCircle cx={12} cy={12} r={10} />
                <SvgCircle cx={12} cy={12} r={2} />
        </Svg>
        )
    if variant == "mini":
        size = 20
    if variant == "micro":
        size = 16
    if variant not in ("outline", "mini", "micro"):
        raise ValueError(
            f"SteeringWheel has no {variant!r} variant; available: outline, solid, mini, micro"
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
                <SvgPath d="M10.07 11.483 2.341 9.412" />
                <SvgPath d="M12 22v-8" />
                <SvgPath d="m13.933 11.483 7.728-2.071" />
                <SvgCircle cx={12} cy={12} r={10} />
                <SvgCircle cx={12} cy={12} r={2} />
    </Svg>
    )
