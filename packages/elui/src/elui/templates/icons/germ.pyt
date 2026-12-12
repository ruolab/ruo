from __future__ import annotations

from typing import Any

from ruo import Element
from ruo.svg import Svg, SvgCircle, SvgPath

__all__ = ["Germ", "GermOff"]


def Germ(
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
                <SvgPath d="m11 2 .925 1.848" />
                <SvgPath d="M13 15h.01" />
                <SvgPath d="m16 21-1-2.472" />
                <SvgPath d="m19 2-1 1.804" />
                <SvgPath d="m2 19 2.746-1.373" />
                <SvgPath d="m22 16-2.474-2.13" />
                <SvgPath d="m22 5-1.804 1" />
                <SvgPath d="m3 10 2 2" />
                <SvgPath d="M9 16h.01" />
                <SvgPath d="M9 20v2" />
                <SvgPath d="M9.33 7.035c-.51 1.478-1.786 2.93-3.09 3.794A5 5 0 0 0 9 20a12.1 12.1 0 0 0 11.902-9.916A6 6 0 0 0 9.33 7.035" />
                <SvgCircle cx={15} cy={9} r={2} />
        </Svg>
        )
    if variant == "mini":
        size = 20
    if variant == "micro":
        size = 16
    if variant not in ("outline", "mini", "micro"):
        raise ValueError(
            f"Germ has no {variant!r} variant; available: outline, solid, mini, micro"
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
                <SvgPath d="m11 2 .925 1.848" />
                <SvgPath d="M13 15h.01" />
                <SvgPath d="m16 21-1-2.472" />
                <SvgPath d="m19 2-1 1.804" />
                <SvgPath d="m2 19 2.746-1.373" />
                <SvgPath d="m22 16-2.474-2.13" />
                <SvgPath d="m22 5-1.804 1" />
                <SvgPath d="m3 10 2 2" />
                <SvgPath d="M9 16h.01" />
                <SvgPath d="M9 20v2" />
                <SvgPath d="M9.33 7.035c-.51 1.478-1.786 2.93-3.09 3.794A5 5 0 0 0 9 20a12.1 12.1 0 0 0 11.902-9.916A6 6 0 0 0 9.33 7.035" />
                <SvgCircle cx={15} cy={9} r={2} />
    </Svg>
    )


def GermOff(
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
                <SvgPath d="m11 2 .925 1.848" />
                <SvgPath d="M13 15h.01" />
                <SvgPath d="M13.424 7.768a2 2 0 1 1 2.808 2.808" />
                <SvgPath d="m16 21-1-2.472" />
                <SvgPath d="M16.988 16.988A12 12 0 0 1 9 20a5 5 0 0 1-2.759-9.171 8.8 8.8 0 0 0 2.307-2.28" />
                <SvgPath d="m19 2-1 1.804" />
                <SvgPath d="m2 19 2.746-1.373" />
                <SvgPath d="m2 2 20 20" />
                <SvgPath d="m22 16-2.474-2.13a12 12 0 0 0 1.376-3.786 6 6 0 0 0-10.313-5.151" />
                <SvgPath d="m22 5-1.804 1" />
                <SvgPath d="m3 10 2 2" />
                <SvgPath d="M9 16h.01" />
                <SvgPath d="M9 20v2" />
        </Svg>
        )
    if variant == "mini":
        size = 20
    if variant == "micro":
        size = 16
    if variant not in ("outline", "mini", "micro"):
        raise ValueError(
            f"GermOff has no {variant!r} variant; available: outline, solid, mini, micro"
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
                <SvgPath d="m11 2 .925 1.848" />
                <SvgPath d="M13 15h.01" />
                <SvgPath d="M13.424 7.768a2 2 0 1 1 2.808 2.808" />
                <SvgPath d="m16 21-1-2.472" />
                <SvgPath d="M16.988 16.988A12 12 0 0 1 9 20a5 5 0 0 1-2.759-9.171 8.8 8.8 0 0 0 2.307-2.28" />
                <SvgPath d="m19 2-1 1.804" />
                <SvgPath d="m2 19 2.746-1.373" />
                <SvgPath d="m2 2 20 20" />
                <SvgPath d="m22 16-2.474-2.13a12 12 0 0 0 1.376-3.786 6 6 0 0 0-10.313-5.151" />
                <SvgPath d="m22 5-1.804 1" />
                <SvgPath d="m3 10 2 2" />
                <SvgPath d="M9 16h.01" />
                <SvgPath d="M9 20v2" />
    </Svg>
    )
