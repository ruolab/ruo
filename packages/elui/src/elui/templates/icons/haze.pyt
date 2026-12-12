from __future__ import annotations

from typing import Any

from ruo import Element
from ruo.svg import Svg, SvgPath

__all__ = ["Haze"]


def Haze(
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
                <SvgPath d="m5.2 6.2 1.4 1.4" />
                <SvgPath d="M2 13h2" />
                <SvgPath d="M20 13h2" />
                <SvgPath d="m17.4 7.6 1.4-1.4" />
                <SvgPath d="M22 17H2" />
                <SvgPath d="M22 21H2" />
                <SvgPath d="M16 13a4 4 0 0 0-8 0" />
                <SvgPath d="M12 5V2.5" />
        </Svg>
        )
    if variant == "mini":
        size = 20
    if variant == "micro":
        size = 16
    if variant not in ("outline", "mini", "micro"):
        raise ValueError(
            f"Haze has no {variant!r} variant; available: outline, solid, mini, micro"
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
                <SvgPath d="m5.2 6.2 1.4 1.4" />
                <SvgPath d="M2 13h2" />
                <SvgPath d="M20 13h2" />
                <SvgPath d="m17.4 7.6 1.4-1.4" />
                <SvgPath d="M22 17H2" />
                <SvgPath d="M22 21H2" />
                <SvgPath d="M16 13a4 4 0 0 0-8 0" />
                <SvgPath d="M12 5V2.5" />
    </Svg>
    )
