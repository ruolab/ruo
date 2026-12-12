from __future__ import annotations

from typing import Any

from ruo import Element
from ruo.svg import Svg, SvgCircle

__all__ = ["MoreHorizontal", "MoreVertical"]


def MoreHorizontal(
    size: int = 24,
    variant: str = "outline",
    color: str | None = None,
    strokeWidth: float = 1.5,
    className: str = "",
    **props: Any,
) -> Element:
    if variant != "outline":
        raise ValueError(
            f"MoreHorizontal has no {variant!r} variant; available: outline"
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
            <SvgCircle cx={12} cy={12} r={1} />
            <SvgCircle cx={19} cy={12} r={1} />
            <SvgCircle cx={5} cy={12} r={1} />
    </Svg>
    )


def MoreVertical(
    size: int = 24,
    variant: str = "outline",
    color: str | None = None,
    strokeWidth: float = 1.5,
    className: str = "",
    **props: Any,
) -> Element:
    if variant != "outline":
        raise ValueError(
            f"MoreVertical has no {variant!r} variant; available: outline"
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
            <SvgCircle cx={12} cy={12} r={1} />
            <SvgCircle cx={12} cy={5} r={1} />
            <SvgCircle cx={12} cy={19} r={1} />
    </Svg>
    )
