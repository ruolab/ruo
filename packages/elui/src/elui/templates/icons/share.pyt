from __future__ import annotations

from typing import Any

from ruo import Element
from ruo.svg import Svg, SvgCircle, SvgLine, SvgPath

__all__ = ["Share", "Share2"]


def Share(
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
                <SvgPath d="M12 2v13" />
                <SvgPath d="m16 6-4-4-4 4" />
                <SvgPath d="M4 12v8a2 2 0 0 0 2 2h12a2 2 0 0 0 2-2v-8" />
        </Svg>
        )
    if variant == "mini":
        size = 20
    if variant == "micro":
        size = 16
    if variant not in ("outline", "mini", "micro"):
        raise ValueError(
            f"Share has no {variant!r} variant; available: outline, solid, mini, micro"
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
                <SvgPath d="M12 2v13" />
                <SvgPath d="m16 6-4-4-4 4" />
                <SvgPath d="M4 12v8a2 2 0 0 0 2 2h12a2 2 0 0 0 2-2v-8" />
    </Svg>
    )


def Share2(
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
                <SvgCircle cx={18} cy={5} r={3} />
                <SvgCircle cx={6} cy={12} r={3} />
                <SvgCircle cx={18} cy={19} r={3} />
                <SvgLine x1={8.59} x2={15.42} y1={13.51} y2={17.49} />
                <SvgLine x1={15.41} x2={8.59} y1={6.51} y2={10.49} />
        </Svg>
        )
    if variant == "mini":
        size = 20
    if variant == "micro":
        size = 16
    if variant not in ("outline", "mini", "micro"):
        raise ValueError(
            f"Share2 has no {variant!r} variant; available: outline, solid, mini, micro"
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
                <SvgCircle cx={18} cy={5} r={3} />
                <SvgCircle cx={6} cy={12} r={3} />
                <SvgCircle cx={18} cy={19} r={3} />
                <SvgLine x1={8.59} x2={15.42} y1={13.51} y2={17.49} />
                <SvgLine x1={15.41} x2={8.59} y1={6.51} y2={10.49} />
    </Svg>
    )
