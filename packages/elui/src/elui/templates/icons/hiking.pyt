from __future__ import annotations

from typing import Any

from ruo import Element
from ruo.svg import Svg, SvgPath

__all__ = ["HikingStick"]


def HikingStick(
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
                <SvgPath d="M13.5 10.5 2 22" />
                <SvgPath d="M16.352 11.648a1.205 1.205 0 0 1-1.704 0l-2.296-2.296a1.205 1.205 0 0 1 0-1.704l.72-.72a2 2 0 0 1 1.022-.546l.599-.12a2 2 0 0 0 1.569-1.57l.12-.598a2 2 0 0 1 .546-1.022l.72-.72a1.205 1.205 0 0 1 1.704 0l2.296 2.296a1.205 1.205 0 0 1 0 1.704l-6.02 6.02a1 1 0 1 0 3 3l.201-.201A7.4 7.4 0 0 0 21 9.93V7" />
                <SvgPath d="m6 21-3-3" />
        </Svg>
        )
    if variant == "mini":
        size = 20
    if variant == "micro":
        size = 16
    if variant not in ("outline", "mini", "micro"):
        raise ValueError(
            f"HikingStick has no {variant!r} variant; available: outline, solid, mini, micro"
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
                <SvgPath d="M13.5 10.5 2 22" />
                <SvgPath d="M16.352 11.648a1.205 1.205 0 0 1-1.704 0l-2.296-2.296a1.205 1.205 0 0 1 0-1.704l.72-.72a2 2 0 0 1 1.022-.546l.599-.12a2 2 0 0 0 1.569-1.57l.12-.598a2 2 0 0 1 .546-1.022l.72-.72a1.205 1.205 0 0 1 1.704 0l2.296 2.296a1.205 1.205 0 0 1 0 1.704l-6.02 6.02a1 1 0 1 0 3 3l.201-.201A7.4 7.4 0 0 0 21 9.93V7" />
                <SvgPath d="m6 21-3-3" />
    </Svg>
    )
