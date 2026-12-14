from __future__ import annotations

from typing import Any

from ruo import Element
from ruo.svg import Svg, SvgPath

__all__ = ["Lighthouse"]


def Lighthouse(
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
                <SvgPath d="M12 3V2" />
                <SvgPath d="M16.066 16.865 7 22l2-11V6a3 3 0 0 1 6 0v5l2 11" />
                <SvgPath d="m19.792 4.5.866-.5" />
                <SvgPath d="m19.797 13.5.866.5" />
                <SvgPath d="M21 9h1" />
                <SvgPath d="M3 9H2" />
                <SvgPath d="m4.203 13.5-.866.5" />
                <SvgPath d="M4.208 4.5 3.342 4" />
                <SvgPath d="M5.5 22h13" />
                <SvgPath d="m7.932 16.875 7.377-4.178" />
                <SvgPath d="M8 11h8" />
                <SvgPath d="M8 7h8" />
        </Svg>
        )
    if variant == "mini":
        size = 20
    if variant == "micro":
        size = 16
    if variant not in ("outline", "mini", "micro"):
        raise ValueError(
            f"Lighthouse has no {variant!r} variant; available: outline, solid, mini, micro"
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
                <SvgPath d="M12 3V2" />
                <SvgPath d="M16.066 16.865 7 22l2-11V6a3 3 0 0 1 6 0v5l2 11" />
                <SvgPath d="m19.792 4.5.866-.5" />
                <SvgPath d="m19.797 13.5.866.5" />
                <SvgPath d="M21 9h1" />
                <SvgPath d="M3 9H2" />
                <SvgPath d="m4.203 13.5-.866.5" />
                <SvgPath d="M4.208 4.5 3.342 4" />
                <SvgPath d="M5.5 22h13" />
                <SvgPath d="m7.932 16.875 7.377-4.178" />
                <SvgPath d="M8 11h8" />
                <SvgPath d="M8 7h8" />
    </Svg>
    )
