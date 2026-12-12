from __future__ import annotations

from typing import Any

from ruo import Element
from ruo.svg import Svg, SvgPath

__all__ = ["SaudiRiyal"]


def SaudiRiyal(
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
                <SvgPath d="M10 2.977v13.19a2 2 0 0 1-1.23 1.846L4 19.999" />
                <SvgPath d="M14 4v9.523a1 1 0 0 0 1.371.928L19 13" />
                <SvgPath d="m19 18-5 2" />
                <SvgPath d="M19 8 4 14" />
        </Svg>
        )
    if variant == "mini":
        size = 20
    if variant == "micro":
        size = 16
    if variant not in ("outline", "mini", "micro"):
        raise ValueError(
            f"SaudiRiyal has no {variant!r} variant; available: outline, solid, mini, micro"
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
                <SvgPath d="M10 2.977v13.19a2 2 0 0 1-1.23 1.846L4 19.999" />
                <SvgPath d="M14 4v9.523a1 1 0 0 0 1.371.928L19 13" />
                <SvgPath d="m19 18-5 2" />
                <SvgPath d="M19 8 4 14" />
    </Svg>
    )
