from __future__ import annotations

from typing import Any

from ruo import Element
from ruo.svg import Svg, SvgCircle, SvgPath

__all__ = ["Aperture"]


def Aperture(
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
                <SvgCircle cx={12} cy={12} r={10} />
                <SvgPath d="m14.31 8 5.74 9.94" />
                <SvgPath d="M9.69 8h11.48" />
                <SvgPath d="m7.38 12 5.74-9.94" />
                <SvgPath d="M9.69 16 3.95 6.06" />
                <SvgPath d="M14.31 16H2.83" />
                <SvgPath d="m16.62 12-5.74 9.94" />
        </Svg>
        )
    if variant == "mini":
        size = 20
    if variant == "micro":
        size = 16
    if variant not in ("outline", "mini", "micro"):
        raise ValueError(
            f"Aperture has no {variant!r} variant; available: outline, solid, mini, micro"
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
                <SvgCircle cx={12} cy={12} r={10} />
                <SvgPath d="m14.31 8 5.74 9.94" />
                <SvgPath d="M9.69 8h11.48" />
                <SvgPath d="m7.38 12 5.74-9.94" />
                <SvgPath d="M9.69 16 3.95 6.06" />
                <SvgPath d="M14.31 16H2.83" />
                <SvgPath d="m16.62 12-5.74 9.94" />
    </Svg>
    )
