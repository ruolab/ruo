from __future__ import annotations

from typing import Any

from ruo import Element
from ruo.svg import Svg, SvgPath

__all__ = ["Logs"]


def Logs(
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
                <SvgPath d="M3 5h1" />
                <SvgPath d="M3 12h1" />
                <SvgPath d="M3 19h1" />
                <SvgPath d="M8 5h1" />
                <SvgPath d="M8 12h1" />
                <SvgPath d="M8 19h1" />
                <SvgPath d="M13 5h8" />
                <SvgPath d="M13 12h8" />
                <SvgPath d="M13 19h8" />
        </Svg>
        )
    if variant == "mini":
        size = 20
    if variant == "micro":
        size = 16
    if variant not in ("outline", "mini", "micro"):
        raise ValueError(
            f"Logs has no {variant!r} variant; available: outline, solid, mini, micro"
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
                <SvgPath d="M3 5h1" />
                <SvgPath d="M3 12h1" />
                <SvgPath d="M3 19h1" />
                <SvgPath d="M8 5h1" />
                <SvgPath d="M8 12h1" />
                <SvgPath d="M8 19h1" />
                <SvgPath d="M13 5h8" />
                <SvgPath d="M13 12h8" />
                <SvgPath d="M13 19h8" />
    </Svg>
    )
