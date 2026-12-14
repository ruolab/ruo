from __future__ import annotations

from typing import Any

from ruo import Element
from ruo.svg import Svg, SvgEllipse, SvgPath

__all__ = ["HockeyStick"]


def HockeyStick(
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
                <SvgPath d="M11 4v4c0 1.1-2.025 2-4.5 2S2 9.1 2 8V4" />
                <SvgPath d="M18.21 3.106a2 2 0 0 1 3.579 1.789l-6.895 13.789A6 6 0 0 1 9.529 22H4.5a1 1 0 0 1 0-5h5.528a2 2 0 0 0 1.788-1.105z" />
                <SvgPath d="m18.59 11.295-3.578-1.789" />
                <SvgPath d="m20.79 6.895-3.578-1.789" />
                <SvgPath d="M7 17v5" />
                <SvgEllipse cx={6.5} cy={4} rx={4.5} ry={2} />
        </Svg>
        )
    if variant == "mini":
        size = 20
    if variant == "micro":
        size = 16
    if variant not in ("outline", "mini", "micro"):
        raise ValueError(
            f"HockeyStick has no {variant!r} variant; available: outline, solid, mini, micro"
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
                <SvgPath d="M11 4v4c0 1.1-2.025 2-4.5 2S2 9.1 2 8V4" />
                <SvgPath d="M18.21 3.106a2 2 0 0 1 3.579 1.789l-6.895 13.789A6 6 0 0 1 9.529 22H4.5a1 1 0 0 1 0-5h5.528a2 2 0 0 0 1.788-1.105z" />
                <SvgPath d="m18.59 11.295-3.578-1.789" />
                <SvgPath d="m20.79 6.895-3.578-1.789" />
                <SvgPath d="M7 17v5" />
                <SvgEllipse cx={6.5} cy={4} rx={4.5} ry={2} />
    </Svg>
    )
