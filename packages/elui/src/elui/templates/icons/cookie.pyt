from __future__ import annotations

from typing import Any

from ruo import Element
from ruo.svg import Svg, SvgPath

__all__ = ["Cookie"]


def Cookie(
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
                <SvgPath d="M11 17h.01" />
                <SvgPath d="M11.496 2c.324-.016.558.292.529.615a4 4 0 0 0 4.235 4.368.713.713 0 0 1 .758.757 4 4 0 0 0 4.366 4.237c.323-.03.63.204.614.527a10 10 0 0 1-2.915 6.566A1 1 0 1 1 4.93 4.918 10 10 0 0 1 11.496 2" />
                <SvgPath d="M12 12h.01" />
                <SvgPath d="M16 16h.01" />
                <SvgPath d="M16 3h.01" />
                <SvgPath d="M21 4h.01" />
                <SvgPath d="M21 8h.01" />
                <SvgPath d="M7 14h.01" />
                <SvgPath d="M9 8h.01" />
        </Svg>
        )
    if variant == "mini":
        size = 20
    if variant == "micro":
        size = 16
    if variant not in ("outline", "mini", "micro"):
        raise ValueError(
            f"Cookie has no {variant!r} variant; available: outline, solid, mini, micro"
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
                <SvgPath d="M11 17h.01" />
                <SvgPath d="M11.496 2c.324-.016.558.292.529.615a4 4 0 0 0 4.235 4.368.713.713 0 0 1 .758.757 4 4 0 0 0 4.366 4.237c.323-.03.63.204.614.527a10 10 0 0 1-2.915 6.566A1 1 0 1 1 4.93 4.918 10 10 0 0 1 11.496 2" />
                <SvgPath d="M12 12h.01" />
                <SvgPath d="M16 16h.01" />
                <SvgPath d="M16 3h.01" />
                <SvgPath d="M21 4h.01" />
                <SvgPath d="M21 8h.01" />
                <SvgPath d="M7 14h.01" />
                <SvgPath d="M9 8h.01" />
    </Svg>
    )
