from __future__ import annotations

from typing import Any

from ruo import Element
from ruo.svg import Svg, SvgCircle, SvgPath

__all__ = ["Hourglass", "HourglassCog"]


def Hourglass(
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
                <SvgPath d="M5 22h14" />
                <SvgPath d="M5 2h14" />
                <SvgPath d="M17 22v-4.172a2 2 0 0 0-.586-1.414L12 12l-4.414 4.414A2 2 0 0 0 7 17.828V22" />
                <SvgPath d="M7 2v4.172a2 2 0 0 0 .586 1.414L12 12l4.414-4.414A2 2 0 0 0 17 6.172V2" />
        </Svg>
        )
    if variant == "mini":
        size = 20
    if variant == "micro":
        size = 16
    if variant not in ("outline", "mini", "micro"):
        raise ValueError(
            f"Hourglass has no {variant!r} variant; available: outline, solid, mini, micro"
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
                <SvgPath d="M5 22h14" />
                <SvgPath d="M5 2h14" />
                <SvgPath d="M17 22v-4.172a2 2 0 0 0-.586-1.414L12 12l-4.414 4.414A2 2 0 0 0 7 17.828V22" />
                <SvgPath d="M7 2v4.172a2 2 0 0 0 .586 1.414L12 12l4.414-4.414A2 2 0 0 0 17 6.172V2" />
    </Svg>
    )


def HourglassCog(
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
                <SvgPath d="m14.305 19.53.923-.382" />
                <SvgPath d="m15.228 16.852-.923-.383" />
                <SvgPath d="m16.852 15.228-.383-.923" />
                <SvgPath d="m16.852 20.772-.383.924" />
                <SvgPath d="M17 2v4.172a2 2 0 0 1-.586 1.414l-8.828 8.828A2 2 0 0 0 7 17.828V22" />
                <SvgPath d="m19.148 15.228.383-.923" />
                <SvgPath d="m19.53 21.696-.382-.924" />
                <SvgPath d="m20.772 16.852.924-.383" />
                <SvgPath d="m20.772 19.148.924.383" />
                <SvgPath d="M5 22h6.159" />
                <SvgPath d="M5 2h14" />
                <SvgPath d="M7 2v4.172a2 2 0 0 0 .586 1.414l5.188 5.188" />
                <SvgCircle cx={18} cy={18} r={3} />
        </Svg>
        )
    if variant == "mini":
        size = 20
    if variant == "micro":
        size = 16
    if variant not in ("outline", "mini", "micro"):
        raise ValueError(
            f"HourglassCog has no {variant!r} variant; available: outline, solid, mini, micro"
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
                <SvgPath d="m14.305 19.53.923-.382" />
                <SvgPath d="m15.228 16.852-.923-.383" />
                <SvgPath d="m16.852 15.228-.383-.923" />
                <SvgPath d="m16.852 20.772-.383.924" />
                <SvgPath d="M17 2v4.172a2 2 0 0 1-.586 1.414l-8.828 8.828A2 2 0 0 0 7 17.828V22" />
                <SvgPath d="m19.148 15.228.383-.923" />
                <SvgPath d="m19.53 21.696-.382-.924" />
                <SvgPath d="m20.772 16.852.924-.383" />
                <SvgPath d="m20.772 19.148.924.383" />
                <SvgPath d="M5 22h6.159" />
                <SvgPath d="M5 2h14" />
                <SvgPath d="M7 2v4.172a2 2 0 0 0 .586 1.414l5.188 5.188" />
                <SvgCircle cx={18} cy={18} r={3} />
    </Svg>
    )
