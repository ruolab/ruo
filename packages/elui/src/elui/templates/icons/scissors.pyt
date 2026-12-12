from __future__ import annotations

from typing import Any

from ruo import Element
from ruo.svg import Svg, SvgCircle, SvgPath, SvgRect

__all__ = ["Scissors", "ScissorsLineDashed", "ScissorsSquare", "ScissorsSquareDashedBottom"]


def Scissors(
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
                <SvgCircle cx={6} cy={6} r={3} />
                <SvgPath d="M8.12 8.12 12 12" />
                <SvgPath d="M20 4 8.12 15.88" />
                <SvgCircle cx={6} cy={18} r={3} />
                <SvgPath d="M14.8 14.8 20 20" />
        </Svg>
        )
    if variant == "mini":
        size = 20
    if variant == "micro":
        size = 16
    if variant not in ("outline", "mini", "micro"):
        raise ValueError(
            f"Scissors has no {variant!r} variant; available: outline, solid, mini, micro"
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
                <SvgCircle cx={6} cy={6} r={3} />
                <SvgPath d="M8.12 8.12 12 12" />
                <SvgPath d="M20 4 8.12 15.88" />
                <SvgCircle cx={6} cy={18} r={3} />
                <SvgPath d="M14.8 14.8 20 20" />
    </Svg>
    )


def ScissorsLineDashed(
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
                <SvgPath d="M5.42 9.42 8 12" />
                <SvgCircle cx={4} cy={8} r={2} />
                <SvgPath d="m14 6-8.58 8.58" />
                <SvgCircle cx={4} cy={16} r={2} />
                <SvgPath d="M10.8 14.8 14 18" />
                <SvgPath d="M16 12h-2" />
                <SvgPath d="M22 12h-2" />
        </Svg>
        )
    if variant == "mini":
        size = 20
    if variant == "micro":
        size = 16
    if variant not in ("outline", "mini", "micro"):
        raise ValueError(
            f"ScissorsLineDashed has no {variant!r} variant; available: outline, solid, mini, micro"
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
                <SvgPath d="M5.42 9.42 8 12" />
                <SvgCircle cx={4} cy={8} r={2} />
                <SvgPath d="m14 6-8.58 8.58" />
                <SvgCircle cx={4} cy={16} r={2} />
                <SvgPath d="M10.8 14.8 14 18" />
                <SvgPath d="M16 12h-2" />
                <SvgPath d="M22 12h-2" />
    </Svg>
    )


def ScissorsSquare(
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
                <SvgPath d="m17 17-2.18-2.18" />
                <SvgPath d="M9.56 14.44 17 7" />
                <SvgPath d="M9.56 9.56 12 12" />
                <SvgCircle cx={8.5} cy={15.5} r={1.5} />
                <SvgCircle cx={8.5} cy={8.5} r={1.5} />
                <SvgRect x={3} y={3} width={18} height={18} rx={2} />
        </Svg>
        )
    if variant == "mini":
        size = 20
    if variant == "micro":
        size = 16
    if variant not in ("outline", "mini", "micro"):
        raise ValueError(
            f"ScissorsSquare has no {variant!r} variant; available: outline, solid, mini, micro"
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
                <SvgPath d="m17 17-2.18-2.18" />
                <SvgPath d="M9.56 14.44 17 7" />
                <SvgPath d="M9.56 9.56 12 12" />
                <SvgCircle cx={8.5} cy={15.5} r={1.5} />
                <SvgCircle cx={8.5} cy={8.5} r={1.5} />
                <SvgRect x={3} y={3} width={18} height={18} rx={2} />
    </Svg>
    )


def ScissorsSquareDashedBottom(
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
                <SvgPath d="M14 21h1" />
                <SvgPath d="m17 17-2.18-2.18" />
                <SvgPath d="M5 21a2 2 0 0 1-2-2V5a2 2 0 0 1 2-2h14a2 2 0 0 1 2 2v14a2 2 0 0 1-2 2" />
                <SvgPath d="M9 21h1" />
                <SvgPath d="M9.56 14.44 17 7" />
                <SvgPath d="M9.56 9.56 12 12" />
                <SvgCircle cx={8.5} cy={15.5} r={1.5} />
                <SvgCircle cx={8.5} cy={8.5} r={1.5} />
        </Svg>
        )
    if variant == "mini":
        size = 20
    if variant == "micro":
        size = 16
    if variant not in ("outline", "mini", "micro"):
        raise ValueError(
            f"ScissorsSquareDashedBottom has no {variant!r} variant; available: outline, solid, mini, micro"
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
                <SvgPath d="M14 21h1" />
                <SvgPath d="m17 17-2.18-2.18" />
                <SvgPath d="M5 21a2 2 0 0 1-2-2V5a2 2 0 0 1 2-2h14a2 2 0 0 1 2 2v14a2 2 0 0 1-2 2" />
                <SvgPath d="M9 21h1" />
                <SvgPath d="M9.56 14.44 17 7" />
                <SvgPath d="M9.56 9.56 12 12" />
                <SvgCircle cx={8.5} cy={15.5} r={1.5} />
                <SvgCircle cx={8.5} cy={8.5} r={1.5} />
    </Svg>
    )
