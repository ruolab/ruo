from __future__ import annotations

from typing import Any

from ruo import Element
from ruo.svg import Svg, SvgPath

__all__ = ["ShelvingUnit"]


def ShelvingUnit(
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
                <SvgPath d="M12 12V9a1 1 0 0 0-1-1H9a1 1 0 0 0-1 1v3" />
                <SvgPath d="M16 20v-3a1 1 0 0 0-1-1h-2a1 1 0 0 0-1 1v3" />
                <SvgPath d="M20 22V2" />
                <SvgPath d="M4 12h16" />
                <SvgPath d="M4 20h16" />
                <SvgPath d="M4 2v20" />
                <SvgPath d="M4 4h16" />
        </Svg>
        )
    if variant == "mini":
        size = 20
    if variant == "micro":
        size = 16
    if variant not in ("outline", "mini", "micro"):
        raise ValueError(
            f"ShelvingUnit has no {variant!r} variant; available: outline, solid, mini, micro"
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
                <SvgPath d="M12 12V9a1 1 0 0 0-1-1H9a1 1 0 0 0-1 1v3" />
                <SvgPath d="M16 20v-3a1 1 0 0 0-1-1h-2a1 1 0 0 0-1 1v3" />
                <SvgPath d="M20 22V2" />
                <SvgPath d="M4 12h16" />
                <SvgPath d="M4 20h16" />
                <SvgPath d="M4 2v20" />
                <SvgPath d="M4 4h16" />
    </Svg>
    )
