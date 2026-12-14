from __future__ import annotations

from typing import Any

from ruo import Element
from ruo.svg import Svg, SvgPath

__all__ = ["FoldHorizontal", "FoldVertical"]


def FoldHorizontal(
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
                <SvgPath d="M12 10V8" />
                <SvgPath d="M12 16v-2" />
                <SvgPath d="M12 22v-2" />
                <SvgPath d="M12 4V2" />
                <SvgPath d="M16 12h6" />
                <SvgPath d="m19 15-3-3 3-3" />
                <SvgPath d="M2 12h6" />
                <SvgPath d="m5 15 3-3-3-3" />
        </Svg>
        )
    if variant == "mini":
        size = 20
    if variant == "micro":
        size = 16
    if variant not in ("outline", "mini", "micro"):
        raise ValueError(
            f"FoldHorizontal has no {variant!r} variant; available: outline, solid, mini, micro"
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
                <SvgPath d="M12 10V8" />
                <SvgPath d="M12 16v-2" />
                <SvgPath d="M12 22v-2" />
                <SvgPath d="M12 4V2" />
                <SvgPath d="M16 12h6" />
                <SvgPath d="m19 15-3-3 3-3" />
                <SvgPath d="M2 12h6" />
                <SvgPath d="m5 15 3-3-3-3" />
    </Svg>
    )


def FoldVertical(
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
                <SvgPath d="M10 12H8" />
                <SvgPath d="M12 22v-6" />
                <SvgPath d="M12 8V2" />
                <SvgPath d="m15 19-3-3-3 3" />
                <SvgPath d="m15 5-3 3-3-3" />
                <SvgPath d="M16 12h-2" />
                <SvgPath d="M22 12h-2" />
                <SvgPath d="M4 12H2" />
        </Svg>
        )
    if variant == "mini":
        size = 20
    if variant == "micro":
        size = 16
    if variant not in ("outline", "mini", "micro"):
        raise ValueError(
            f"FoldVertical has no {variant!r} variant; available: outline, solid, mini, micro"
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
                <SvgPath d="M10 12H8" />
                <SvgPath d="M12 22v-6" />
                <SvgPath d="M12 8V2" />
                <SvgPath d="m15 19-3-3-3 3" />
                <SvgPath d="m15 5-3 3-3-3" />
                <SvgPath d="M16 12h-2" />
                <SvgPath d="M22 12h-2" />
                <SvgPath d="M4 12H2" />
    </Svg>
    )
