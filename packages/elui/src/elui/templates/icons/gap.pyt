from __future__ import annotations

from typing import Any

from ruo import Element
from ruo.svg import Svg, SvgPath

__all__ = ["GapHorizontal", "GapVertical"]


def GapHorizontal(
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
                <SvgPath d="M12 2v2" />
                <SvgPath d="M12 8v2" />
                <SvgPath d="M12 14v2" />
                <SvgPath d="M12 20v2" />
                <SvgPath d="M21 3h-3a2 2 0 0 0-2 2v14a2 2 0 0 0 2 2h3" />
                <SvgPath d="M3 3h3a2 2 0 0 1 2 2v14a2 2 0 0 1-2 2H3" />
        </Svg>
        )
    if variant == "mini":
        size = 20
    if variant == "micro":
        size = 16
    if variant not in ("outline", "mini", "micro"):
        raise ValueError(
            f"GapHorizontal has no {variant!r} variant; available: outline, solid, mini, micro"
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
                <SvgPath d="M12 2v2" />
                <SvgPath d="M12 8v2" />
                <SvgPath d="M12 14v2" />
                <SvgPath d="M12 20v2" />
                <SvgPath d="M21 3h-3a2 2 0 0 0-2 2v14a2 2 0 0 0 2 2h3" />
                <SvgPath d="M3 3h3a2 2 0 0 1 2 2v14a2 2 0 0 1-2 2H3" />
    </Svg>
    )


def GapVertical(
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
                <SvgPath d="M2 12h2" />
                <SvgPath d="M8 12h2" />
                <SvgPath d="M14 12h2" />
                <SvgPath d="M20 12h2" />
                <SvgPath d="M3 21v-3a2 2 0 0 1 2-2h14a2 2 0 0 1 2 2v3" />
                <SvgPath d="M3 3v3a2 2 0 0 0 2 2h14a2 2 0 0 0 2-2V3" />
        </Svg>
        )
    if variant == "mini":
        size = 20
    if variant == "micro":
        size = 16
    if variant not in ("outline", "mini", "micro"):
        raise ValueError(
            f"GapVertical has no {variant!r} variant; available: outline, solid, mini, micro"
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
                <SvgPath d="M2 12h2" />
                <SvgPath d="M8 12h2" />
                <SvgPath d="M14 12h2" />
                <SvgPath d="M20 12h2" />
                <SvgPath d="M3 21v-3a2 2 0 0 1 2-2h14a2 2 0 0 1 2 2v3" />
                <SvgPath d="M3 3v3a2 2 0 0 0 2 2h14a2 2 0 0 0 2-2V3" />
    </Svg>
    )
