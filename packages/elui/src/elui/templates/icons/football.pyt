from __future__ import annotations

from typing import Any

from ruo import Element
from ruo.svg import Svg, SvgCircle, SvgPath

__all__ = ["Football", "FootballHelmet"]


def Football(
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
                <SvgPath d="m12 7.055-4.703 3.417-2.905-.944" />
                <SvgPath d="m15.651 21.312 1.051-2.84-1.795-2.471 1.797-5.53L12 7.056V4" />
                <SvgPath d="m16.702 18.472 3.026-.122" />
                <SvgPath d="m16.704 10.472 2.905-.944.819-2.915" />
                <SvgPath d="m19.609 9.528 2.376 1.877" />
                <SvgPath d="m3.573 6.612.819 2.916-2.376 1.877" />
                <SvgPath d="M7.297 10.472 9.094 16h5.813" />
                <SvgPath d="m8.35 21.312-1.052-2.84-3.026-.122" />
                <SvgPath d="m9.094 16-1.796 2.472" />
                <SvgPath d="M9.48 2.32 12 4l2.52-1.68" />
                <SvgCircle cx={12} cy={12} r={10} />
        </Svg>
        )
    if variant == "mini":
        size = 20
    if variant == "micro":
        size = 16
    if variant not in ("outline", "mini", "micro"):
        raise ValueError(
            f"Football has no {variant!r} variant; available: outline, solid, mini, micro"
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
                <SvgPath d="m12 7.055-4.703 3.417-2.905-.944" />
                <SvgPath d="m15.651 21.312 1.051-2.84-1.795-2.471 1.797-5.53L12 7.056V4" />
                <SvgPath d="m16.702 18.472 3.026-.122" />
                <SvgPath d="m16.704 10.472 2.905-.944.819-2.915" />
                <SvgPath d="m19.609 9.528 2.376 1.877" />
                <SvgPath d="m3.573 6.612.819 2.916-2.376 1.877" />
                <SvgPath d="M7.297 10.472 9.094 16h5.813" />
                <SvgPath d="m8.35 21.312-1.052-2.84-3.026-.122" />
                <SvgPath d="m9.094 16-1.796 2.472" />
                <SvgPath d="M9.48 2.32 12 4l2.52-1.68" />
                <SvgCircle cx={12} cy={12} r={10} />
    </Svg>
    )


def FootballHelmet(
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
                <SvgPath d="M11 13a3 3 0 0 1 3-3h6.577c.632 0 1.107-.582.906-1.181A10 10 0 1 0 4.797 18.936 3.63 3.63 0 0 0 11 16.368z" />
                <SvgPath d="M11 14h9a2 2 0 0 1 2 2v4a2 2 0 0 1-2 2 5 5 0 0 1-5-5v-3" />
                <SvgPath d="M22 18H10.7" />
                <SvgPath d="M7 14h.01" />
        </Svg>
        )
    if variant == "mini":
        size = 20
    if variant == "micro":
        size = 16
    if variant not in ("outline", "mini", "micro"):
        raise ValueError(
            f"FootballHelmet has no {variant!r} variant; available: outline, solid, mini, micro"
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
                <SvgPath d="M11 13a3 3 0 0 1 3-3h6.577c.632 0 1.107-.582.906-1.181A10 10 0 1 0 4.797 18.936 3.63 3.63 0 0 0 11 16.368z" />
                <SvgPath d="M11 14h9a2 2 0 0 1 2 2v4a2 2 0 0 1-2 2 5 5 0 0 1-5-5v-3" />
                <SvgPath d="M22 18H10.7" />
                <SvgPath d="M7 14h.01" />
    </Svg>
    )
