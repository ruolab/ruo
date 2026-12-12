from __future__ import annotations

from typing import Any

from ruo import Element
from ruo.svg import Svg, SvgPath

__all__ = ["JapaneseYen"]


def JapaneseYen(
    size: int = 24,
    variant: str = "outline",
    color: str | None = None,
    strokeWidth: float = 1.5,
    className: str = "",
    **props: Any,
) -> Element:
    if variant != "outline":
        raise ValueError(
            f"JapaneseYen has no {variant!r} variant; available: outline"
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
            <SvgPath d="M12 12v8" />
            <SvgPath d="m6 4 6 8 6-8" />
            <SvgPath d="M8 13h8" />
            <SvgPath d="M8 17h8" />
    </Svg>
    )
