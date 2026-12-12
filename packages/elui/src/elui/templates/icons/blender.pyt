from __future__ import annotations

from typing import Any

from ruo import Element
from ruo.svg import Svg, SvgPath

__all__ = ["Blender"]


def Blender(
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
                <SvgPath d="M8 14a2 2 0 0 0-1.963 1.615l-1.018 5.193A1 1 0 0 0 6 22h12a1 1 0 0 0 .981-1.192l-1.018-5.193A2 2 0 0 0 16 14z" />
                <SvgPath d="m17 2-1 12" />
                <SvgPath d="M8.006 14 7 2" />
                <SvgPath d="M7.565 8.787A5 5 0 0 0 12 8a5 5 0 0 1 4.56-.75" />
                <SvgPath d="M19 2H5a2 2 0 0 0-2 2v5a2 2 0 0 0 .688 1.5" />
                <SvgPath d="M12 18h.01" />
        </Svg>
        )
    if variant == "mini":
        size = 20
    if variant == "micro":
        size = 16
    if variant not in ("outline", "mini", "micro"):
        raise ValueError(
            f"Blender has no {variant!r} variant; available: outline, solid, mini, micro"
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
                <SvgPath d="M8 14a2 2 0 0 0-1.963 1.615l-1.018 5.193A1 1 0 0 0 6 22h12a1 1 0 0 0 .981-1.192l-1.018-5.193A2 2 0 0 0 16 14z" />
                <SvgPath d="m17 2-1 12" />
                <SvgPath d="M8.006 14 7 2" />
                <SvgPath d="M7.565 8.787A5 5 0 0 0 12 8a5 5 0 0 1 4.56-.75" />
                <SvgPath d="M19 2H5a2 2 0 0 0-2 2v5a2 2 0 0 0 .688 1.5" />
                <SvgPath d="M12 18h.01" />
    </Svg>
    )
