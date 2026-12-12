from __future__ import annotations

from typing import Any

from ruo import Element
from ruo.svg import Svg, SvgPath, SvgRect

__all__ = ["StrokeLineCapButt", "StrokeLineCapRound", "StrokeLineCapSquare", "StrokeLineJoinBevel", "StrokeLineJoinMiter", "StrokeLineJoinRound", "StrokeWidth"]


def StrokeLineCapButt(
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
                <SvgPath d="M14 12h2" />
                <SvgPath d="M2 12h2" />
                <SvgPath d="M2 4h18a2 2 0 0 1 2 2v12a2 2 0 0 1-2 2H2" />
                <SvgPath d="M20 12h2" />
                <SvgPath d="M8 12h2" />
        </Svg>
        )
    if variant == "mini":
        size = 20
    if variant == "micro":
        size = 16
    if variant not in ("outline", "mini", "micro"):
        raise ValueError(
            f"StrokeLineCapButt has no {variant!r} variant; available: outline, solid, mini, micro"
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
                <SvgPath d="M14 12h2" />
                <SvgPath d="M2 12h2" />
                <SvgPath d="M2 4h18a2 2 0 0 1 2 2v12a2 2 0 0 1-2 2H2" />
                <SvgPath d="M20 12h2" />
                <SvgPath d="M8 12h2" />
    </Svg>
    )


def StrokeLineCapRound(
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
                <SvgPath d="M13.99 12H14" />
                <SvgPath d="M2 12h2" />
                <SvgPath d="M2 4h12a8 8 0 0 1 0 16H2" />
                <SvgPath d="M8 12h2" />
        </Svg>
        )
    if variant == "mini":
        size = 20
    if variant == "micro":
        size = 16
    if variant not in ("outline", "mini", "micro"):
        raise ValueError(
            f"StrokeLineCapRound has no {variant!r} variant; available: outline, solid, mini, micro"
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
                <SvgPath d="M13.99 12H14" />
                <SvgPath d="M2 12h2" />
                <SvgPath d="M2 4h12a8 8 0 0 1 0 16H2" />
                <SvgPath d="M8 12h2" />
    </Svg>
    )


def StrokeLineCapSquare(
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
                <SvgPath d="M13.99 12H14" />
                <SvgPath d="M2 12h2" />
                <SvgPath d="M2 4h18a2 2 0 0 1 2 2v12a2 2 0 0 1-2 2H2" />
                <SvgPath d="M8 12h2" />
        </Svg>
        )
    if variant == "mini":
        size = 20
    if variant == "micro":
        size = 16
    if variant not in ("outline", "mini", "micro"):
        raise ValueError(
            f"StrokeLineCapSquare has no {variant!r} variant; available: outline, solid, mini, micro"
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
                <SvgPath d="M13.99 12H14" />
                <SvgPath d="M2 12h2" />
                <SvgPath d="M2 4h18a2 2 0 0 1 2 2v12a2 2 0 0 1-2 2H2" />
                <SvgPath d="M8 12h2" />
    </Svg>
    )


def StrokeLineJoinBevel(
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
                <SvgPath d="M11 21v-2.002" />
                <SvgPath d="M3 3h8.002a2.4 2.4 0 0 1 1.704.706l7.588 7.588A2.4 2.4 0 0 1 21 12.998V21" />
                <SvgPath d="M5 13H3" />
                <SvgPath d="M9 13h1a1 1 0 0 1 1 1v1" />
        </Svg>
        )
    if variant == "mini":
        size = 20
    if variant == "micro":
        size = 16
    if variant not in ("outline", "mini", "micro"):
        raise ValueError(
            f"StrokeLineJoinBevel has no {variant!r} variant; available: outline, solid, mini, micro"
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
                <SvgPath d="M11 21v-2.002" />
                <SvgPath d="M3 3h8.002a2.4 2.4 0 0 1 1.704.706l7.588 7.588A2.4 2.4 0 0 1 21 12.998V21" />
                <SvgPath d="M5 13H3" />
                <SvgPath d="M9 13h1a1 1 0 0 1 1 1v1" />
    </Svg>
    )


def StrokeLineJoinMiter(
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
                <SvgPath d="M11 21v-2.002" />
                <SvgPath d="M3 3h16a2 2 0 0 1 2 2v16" />
                <SvgPath d="M5 13H3" />
                <SvgPath d="M9 13h1a1 1 0 0 1 1 1v1" />
        </Svg>
        )
    if variant == "mini":
        size = 20
    if variant == "micro":
        size = 16
    if variant not in ("outline", "mini", "micro"):
        raise ValueError(
            f"StrokeLineJoinMiter has no {variant!r} variant; available: outline, solid, mini, micro"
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
                <SvgPath d="M11 21v-2.002" />
                <SvgPath d="M3 3h16a2 2 0 0 1 2 2v16" />
                <SvgPath d="M5 13H3" />
                <SvgPath d="M9 13h1a1 1 0 0 1 1 1v1" />
    </Svg>
    )


def StrokeLineJoinRound(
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
                <SvgPath d="M11 21v-2.002" />
                <SvgPath d="M3 3h8a10 10 0 0 1 10 10v8" />
                <SvgPath d="M5 13H3" />
                <SvgPath d="M9 13h1a1 1 0 0 1 1 1v1" />
        </Svg>
        )
    if variant == "mini":
        size = 20
    if variant == "micro":
        size = 16
    if variant not in ("outline", "mini", "micro"):
        raise ValueError(
            f"StrokeLineJoinRound has no {variant!r} variant; available: outline, solid, mini, micro"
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
                <SvgPath d="M11 21v-2.002" />
                <SvgPath d="M3 3h8a10 10 0 0 1 10 10v8" />
                <SvgPath d="M5 13H3" />
                <SvgPath d="M9 13h1a1 1 0 0 1 1 1v1" />
    </Svg>
    )


def StrokeWidth(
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
                <SvgPath d="M3.25 3h17.5" />
                <SvgRect x={3} y={7} width={18} height={4} rx={1} />
                <SvgRect x={3} y={15} width={18} height={6} rx={1} />
        </Svg>
        )
    if variant == "mini":
        size = 20
    if variant == "micro":
        size = 16
    if variant not in ("outline", "mini", "micro"):
        raise ValueError(
            f"StrokeWidth has no {variant!r} variant; available: outline, solid, mini, micro"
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
                <SvgPath d="M3.25 3h17.5" />
                <SvgRect x={3} y={7} width={18} height={4} rx={1} />
                <SvgRect x={3} y={15} width={18} height={6} rx={1} />
    </Svg>
    )
