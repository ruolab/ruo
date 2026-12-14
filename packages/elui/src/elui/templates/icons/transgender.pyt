from __future__ import annotations

from typing import Any

from ruo import Element
from ruo.svg import Svg, SvgCircle, SvgPath

__all__ = ["Transgender"]


def Transgender(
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
                <SvgPath d="M12 16v6" />
                <SvgPath d="M14 20h-4" />
                <SvgPath d="M18 2h4v4" />
                <SvgPath d="m2 2 7.17 7.17" />
                <SvgPath d="M2 5.355V2h3.357" />
                <SvgPath d="m22 2-7.17 7.17" />
                <SvgPath d="M8 5 5 8" />
                <SvgCircle cx={12} cy={12} r={4} />
        </Svg>
        )
    if variant == "mini":
        size = 20
    if variant == "micro":
        size = 16
    if variant not in ("outline", "mini", "micro"):
        raise ValueError(
            f"Transgender has no {variant!r} variant; available: outline, solid, mini, micro"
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
                <SvgPath d="M12 16v6" />
                <SvgPath d="M14 20h-4" />
                <SvgPath d="M18 2h4v4" />
                <SvgPath d="m2 2 7.17 7.17" />
                <SvgPath d="M2 5.355V2h3.357" />
                <SvgPath d="m22 2-7.17 7.17" />
                <SvgPath d="M8 5 5 8" />
                <SvgCircle cx={12} cy={12} r={4} />
    </Svg>
    )
