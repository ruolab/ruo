from __future__ import annotations

from typing import Any

from ruo import Element
from ruo.svg import Svg, SvgPath

__all__ = ["UtilityPole"]


def UtilityPole(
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
                <SvgPath d="M12 2v20" />
                <SvgPath d="M2 5h20" />
                <SvgPath d="M3 3v2" />
                <SvgPath d="M7 3v2" />
                <SvgPath d="M17 3v2" />
                <SvgPath d="M21 3v2" />
                <SvgPath d="m19 5-7 7-7-7" />
        </Svg>
        )
    if variant == "mini":
        size = 20
    if variant == "micro":
        size = 16
    if variant not in ("outline", "mini", "micro"):
        raise ValueError(
            f"UtilityPole has no {variant!r} variant; available: outline, solid, mini, micro"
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
                <SvgPath d="M12 2v20" />
                <SvgPath d="M2 5h20" />
                <SvgPath d="M3 3v2" />
                <SvgPath d="M7 3v2" />
                <SvgPath d="M17 3v2" />
                <SvgPath d="M21 3v2" />
                <SvgPath d="m19 5-7 7-7-7" />
    </Svg>
    )
