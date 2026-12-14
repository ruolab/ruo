from __future__ import annotations

from typing import Any

from ruo import Element
from ruo.svg import Svg, SvgPath, SvgRect

__all__ = ["Drone"]


def Drone(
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
                <SvgPath d="M10 10 7 7" />
                <SvgPath d="m10 14-3 3" />
                <SvgPath d="m14 10 3-3" />
                <SvgPath d="m14 14 3 3" />
                <SvgPath d="M14.205 4.139a4 4 0 1 1 5.439 5.863" />
                <SvgPath d="M19.637 14a4 4 0 1 1-5.432 5.868" />
                <SvgPath d="M4.367 10a4 4 0 1 1 5.438-5.862" />
                <SvgPath d="M9.795 19.862a4 4 0 1 1-5.429-5.873" />
                <SvgRect x={10} y={8} width={4} height={8} rx={1} />
        </Svg>
        )
    if variant == "mini":
        size = 20
    if variant == "micro":
        size = 16
    if variant not in ("outline", "mini", "micro"):
        raise ValueError(
            f"Drone has no {variant!r} variant; available: outline, solid, mini, micro"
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
                <SvgPath d="M10 10 7 7" />
                <SvgPath d="m10 14-3 3" />
                <SvgPath d="m14 10 3-3" />
                <SvgPath d="m14 14 3 3" />
                <SvgPath d="M14.205 4.139a4 4 0 1 1 5.439 5.863" />
                <SvgPath d="M19.637 14a4 4 0 1 1-5.432 5.868" />
                <SvgPath d="M4.367 10a4 4 0 1 1 5.438-5.862" />
                <SvgPath d="M9.795 19.862a4 4 0 1 1-5.429-5.873" />
                <SvgRect x={10} y={8} width={4} height={8} rx={1} />
    </Svg>
    )
