from __future__ import annotations

from typing import Any

from ruo import Element
from ruo.svg import Svg, SvgCircle, SvgPath

__all__ = ["Volleyball"]


def Volleyball(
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
                <SvgPath d="M11 7a16 16 20 0 1 10.98 4.362" />
                <SvgPath d="M12 12a13 13 0 0 1-8.66 5" />
                <SvgPath d="M16.83 13.634a16 16 0 0 1-9.267 7.328" />
                <SvgPath d="M20.66 17A13 13 0 0 0 12 12a13 13 0 0 1 0-10" />
                <SvgPath d="M8.17 15.366a16 16 0 0 1-1.713-11.69" />
                <SvgCircle cx={12} cy={12} r={10} />
        </Svg>
        )
    if variant == "mini":
        size = 20
    if variant == "micro":
        size = 16
    if variant not in ("outline", "mini", "micro"):
        raise ValueError(
            f"Volleyball has no {variant!r} variant; available: outline, solid, mini, micro"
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
                <SvgPath d="M11 7a16 16 20 0 1 10.98 4.362" />
                <SvgPath d="M12 12a13 13 0 0 1-8.66 5" />
                <SvgPath d="M16.83 13.634a16 16 0 0 1-9.267 7.328" />
                <SvgPath d="M20.66 17A13 13 0 0 0 12 12a13 13 0 0 1 0-10" />
                <SvgPath d="M8.17 15.366a16 16 0 0 1-1.713-11.69" />
                <SvgCircle cx={12} cy={12} r={10} />
    </Svg>
    )
