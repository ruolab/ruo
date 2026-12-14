from __future__ import annotations

from typing import Any

from ruo import Element
from ruo.svg import Svg, SvgPath

__all__ = ["ShowerHead"]


def ShowerHead(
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
                <SvgPath d="m4 4 2.5 2.5" />
                <SvgPath d="M13.5 6.5a4.95 4.95 0 0 0-7 7" />
                <SvgPath d="M15 5 5 15" />
                <SvgPath d="M14 17v.01" />
                <SvgPath d="M10 16v.01" />
                <SvgPath d="M13 13v.01" />
                <SvgPath d="M16 10v.01" />
                <SvgPath d="M11 20v.01" />
                <SvgPath d="M17 14v.01" />
                <SvgPath d="M20 11v.01" />
        </Svg>
        )
    if variant == "mini":
        size = 20
    if variant == "micro":
        size = 16
    if variant not in ("outline", "mini", "micro"):
        raise ValueError(
            f"ShowerHead has no {variant!r} variant; available: outline, solid, mini, micro"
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
                <SvgPath d="m4 4 2.5 2.5" />
                <SvgPath d="M13.5 6.5a4.95 4.95 0 0 0-7 7" />
                <SvgPath d="M15 5 5 15" />
                <SvgPath d="M14 17v.01" />
                <SvgPath d="M10 16v.01" />
                <SvgPath d="M13 13v.01" />
                <SvgPath d="M16 10v.01" />
                <SvgPath d="M11 20v.01" />
                <SvgPath d="M17 14v.01" />
                <SvgPath d="M20 11v.01" />
    </Svg>
    )
