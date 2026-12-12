from __future__ import annotations

from typing import Any

from ruo import Element
from ruo.svg import Svg, SvgPath

__all__ = ["Nfc"]


def Nfc(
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
                <SvgPath d="M6 8.32a7.43 7.43 0 0 1 0 7.36" />
                <SvgPath d="M9.46 6.21a11.76 11.76 0 0 1 0 11.58" />
                <SvgPath d="M12.91 4.1a15.91 15.91 0 0 1 .01 15.8" />
                <SvgPath d="M16.37 2a20.16 20.16 0 0 1 0 20" />
        </Svg>
        )
    if variant == "mini":
        size = 20
    if variant == "micro":
        size = 16
    if variant not in ("outline", "mini", "micro"):
        raise ValueError(
            f"Nfc has no {variant!r} variant; available: outline, solid, mini, micro"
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
                <SvgPath d="M6 8.32a7.43 7.43 0 0 1 0 7.36" />
                <SvgPath d="M9.46 6.21a11.76 11.76 0 0 1 0 11.58" />
                <SvgPath d="M12.91 4.1a15.91 15.91 0 0 1 .01 15.8" />
                <SvgPath d="M16.37 2a20.16 20.16 0 0 1 0 20" />
    </Svg>
    )
