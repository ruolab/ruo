from __future__ import annotations

from typing import Any

from ruo import Element
from ruo.svg import Svg, SvgPath

__all__ = ["Sunrise"]


def Sunrise(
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
                <SvgPath d="M12 3v6" />
                <SvgPath d="M16 17a4 4 0 0 0-8 0" />
                <SvgPath d="m19.07 9.93-1.41 1.41" />
                <SvgPath d="M2 17h2" />
                <SvgPath d="M20 17h2" />
                <SvgPath d="M22 21H2" />
                <SvgPath d="m4.93 9.93 1.41 1.41" />
                <SvgPath d="m9 6 3-3 3 3" />
        </Svg>
        )
    if variant == "mini":
        size = 20
    if variant == "micro":
        size = 16
    if variant not in ("outline", "mini", "micro"):
        raise ValueError(
            f"Sunrise has no {variant!r} variant; available: outline, solid, mini, micro"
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
                <SvgPath d="M12 3v6" />
                <SvgPath d="M16 17a4 4 0 0 0-8 0" />
                <SvgPath d="m19.07 9.93-1.41 1.41" />
                <SvgPath d="M2 17h2" />
                <SvgPath d="M20 17h2" />
                <SvgPath d="M22 21H2" />
                <SvgPath d="m4.93 9.93 1.41 1.41" />
                <SvgPath d="m9 6 3-3 3 3" />
    </Svg>
    )
