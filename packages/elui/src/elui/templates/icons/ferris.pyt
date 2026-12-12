from __future__ import annotations

from typing import Any

from ruo import Element
from ruo.svg import Svg, SvgCircle, SvgPath

__all__ = ["FerrisWheel"]


def FerrisWheel(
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
                <SvgCircle cx={12} cy={12} r={2} />
                <SvgPath d="M12 2v4" />
                <SvgPath d="m6.8 15-3.5 2" />
                <SvgPath d="m20.7 7-3.5 2" />
                <SvgPath d="M6.8 9 3.3 7" />
                <SvgPath d="m20.7 17-3.5-2" />
                <SvgPath d="m9 22 3-8 3 8" />
                <SvgPath d="M8 22h8" />
                <SvgPath d="M18 18.7a9 9 0 1 0-12 0" />
        </Svg>
        )
    if variant == "mini":
        size = 20
    if variant == "micro":
        size = 16
    if variant not in ("outline", "mini", "micro"):
        raise ValueError(
            f"FerrisWheel has no {variant!r} variant; available: outline, solid, mini, micro"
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
                <SvgCircle cx={12} cy={12} r={2} />
                <SvgPath d="M12 2v4" />
                <SvgPath d="m6.8 15-3.5 2" />
                <SvgPath d="m20.7 7-3.5 2" />
                <SvgPath d="M6.8 9 3.3 7" />
                <SvgPath d="m20.7 17-3.5-2" />
                <SvgPath d="m9 22 3-8 3 8" />
                <SvgPath d="M8 22h8" />
                <SvgPath d="M18 18.7a9 9 0 1 0-12 0" />
    </Svg>
    )
