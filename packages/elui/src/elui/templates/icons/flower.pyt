from __future__ import annotations

from typing import Any

from ruo import Element
from ruo.svg import Svg, SvgCircle, SvgPath

__all__ = ["Flower", "Flower2"]


def Flower(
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
                <SvgCircle cx={12} cy={12} r={3} />
                <SvgPath d="M12 16.5A4.5 4.5 0 1 1 7.5 12 4.5 4.5 0 1 1 12 7.5a4.5 4.5 0 1 1 4.5 4.5 4.5 4.5 0 1 1-4.5 4.5" />
                <SvgPath d="M12 7.5V9" />
                <SvgPath d="M7.5 12H9" />
                <SvgPath d="M16.5 12H15" />
                <SvgPath d="M12 16.5V15" />
                <SvgPath d="m8 8 1.88 1.88" />
                <SvgPath d="M14.12 9.88 16 8" />
                <SvgPath d="m8 16 1.88-1.88" />
                <SvgPath d="M14.12 14.12 16 16" />
        </Svg>
        )
    if variant == "mini":
        size = 20
    if variant == "micro":
        size = 16
    if variant not in ("outline", "mini", "micro"):
        raise ValueError(
            f"Flower has no {variant!r} variant; available: outline, solid, mini, micro"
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
                <SvgCircle cx={12} cy={12} r={3} />
                <SvgPath d="M12 16.5A4.5 4.5 0 1 1 7.5 12 4.5 4.5 0 1 1 12 7.5a4.5 4.5 0 1 1 4.5 4.5 4.5 4.5 0 1 1-4.5 4.5" />
                <SvgPath d="M12 7.5V9" />
                <SvgPath d="M7.5 12H9" />
                <SvgPath d="M16.5 12H15" />
                <SvgPath d="M12 16.5V15" />
                <SvgPath d="m8 8 1.88 1.88" />
                <SvgPath d="M14.12 9.88 16 8" />
                <SvgPath d="m8 16 1.88-1.88" />
                <SvgPath d="M14.12 14.12 16 16" />
    </Svg>
    )


def Flower2(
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
                <SvgPath d="M12 5a3 3 0 1 1 3 3m-3-3a3 3 0 1 0-3 3m3-3v1M9 8a3 3 0 1 0 3 3M9 8h1m5 0a3 3 0 1 1-3 3m3-3h-1m-2 3v-1" />
                <SvgCircle cx={12} cy={8} r={2} />
                <SvgPath d="M12 10v12" />
                <SvgPath d="M12 22c4.2 0 7-1.667 7-5-4.2 0-7 1.667-7 5" />
                <SvgPath d="M12 22c-4.2 0-7-1.667-7-5 4.2 0 7 1.667 7 5" />
        </Svg>
        )
    if variant == "mini":
        size = 20
    if variant == "micro":
        size = 16
    if variant not in ("outline", "mini", "micro"):
        raise ValueError(
            f"Flower2 has no {variant!r} variant; available: outline, solid, mini, micro"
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
                <SvgPath d="M12 5a3 3 0 1 1 3 3m-3-3a3 3 0 1 0-3 3m3-3v1M9 8a3 3 0 1 0 3 3M9 8h1m5 0a3 3 0 1 1-3 3m3-3h-1m-2 3v-1" />
                <SvgCircle cx={12} cy={8} r={2} />
                <SvgPath d="M12 10v12" />
                <SvgPath d="M12 22c4.2 0 7-1.667 7-5-4.2 0-7 1.667-7 5" />
                <SvgPath d="M12 22c-4.2 0-7-1.667-7-5 4.2 0 7 1.667 7 5" />
    </Svg>
    )
