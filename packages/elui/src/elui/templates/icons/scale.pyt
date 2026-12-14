from __future__ import annotations

from typing import Any

from ruo import Element
from ruo.svg import Svg, SvgCircle, SvgPath

__all__ = ["Scale", "Scale3D", "Scale3d"]


def Scale(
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
                <SvgPath d="M12 3v18" />
                <SvgPath d="m19 8 3 8a5 5 0 0 1-6 0zV7" />
                <SvgPath d="M3 7h1a17 17 0 0 0 8-2 17 17 0 0 0 8 2h1" />
                <SvgPath d="m5 8 3 8a5 5 0 0 1-6 0zV7" />
                <SvgPath d="M7 21h10" />
        </Svg>
        )
    if variant == "mini":
        size = 20
    if variant == "micro":
        size = 16
    if variant not in ("outline", "mini", "micro"):
        raise ValueError(
            f"Scale has no {variant!r} variant; available: outline, solid, mini, micro"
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
                <SvgPath d="M12 3v18" />
                <SvgPath d="m19 8 3 8a5 5 0 0 1-6 0zV7" />
                <SvgPath d="M3 7h1a17 17 0 0 0 8-2 17 17 0 0 0 8 2h1" />
                <SvgPath d="m5 8 3 8a5 5 0 0 1-6 0zV7" />
                <SvgPath d="M7 21h10" />
    </Svg>
    )


def Scale3D(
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
                <SvgPath d="M5 7v11a1 1 0 0 0 1 1h11" />
                <SvgPath d="M5.293 18.707 11 13" />
                <SvgCircle cx={19} cy={19} r={2} />
                <SvgCircle cx={5} cy={5} r={2} />
        </Svg>
        )
    if variant == "mini":
        size = 20
    if variant == "micro":
        size = 16
    if variant not in ("outline", "mini", "micro"):
        raise ValueError(
            f"Scale3D has no {variant!r} variant; available: outline, solid, mini, micro"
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
                <SvgPath d="M5 7v11a1 1 0 0 0 1 1h11" />
                <SvgPath d="M5.293 18.707 11 13" />
                <SvgCircle cx={19} cy={19} r={2} />
                <SvgCircle cx={5} cy={5} r={2} />
    </Svg>
    )


def Scale3d(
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
                <SvgPath d="M5 7v11a1 1 0 0 0 1 1h11" />
                <SvgPath d="M5.293 18.707 11 13" />
                <SvgCircle cx={19} cy={19} r={2} />
                <SvgCircle cx={5} cy={5} r={2} />
        </Svg>
        )
    if variant == "mini":
        size = 20
    if variant == "micro":
        size = 16
    if variant not in ("outline", "mini", "micro"):
        raise ValueError(
            f"Scale3d has no {variant!r} variant; available: outline, solid, mini, micro"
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
                <SvgPath d="M5 7v11a1 1 0 0 0 1 1h11" />
                <SvgPath d="M5.293 18.707 11 13" />
                <SvgCircle cx={19} cy={19} r={2} />
                <SvgCircle cx={5} cy={5} r={2} />
    </Svg>
    )
