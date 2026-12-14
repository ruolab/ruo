from __future__ import annotations

from typing import Any

from ruo import Element
from ruo.svg import Svg, SvgCircle, SvgLine, SvgPath

__all__ = ["Locate", "LocateFixed", "LocateOff"]


def Locate(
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
                <SvgLine x1={2} x2={5} y1={12} y2={12} />
                <SvgLine x1={19} x2={22} y1={12} y2={12} />
                <SvgLine x1={12} x2={12} y1={2} y2={5} />
                <SvgLine x1={12} x2={12} y1={19} y2={22} />
                <SvgCircle cx={12} cy={12} r={7} />
        </Svg>
        )
    if variant == "mini":
        size = 20
    if variant == "micro":
        size = 16
    if variant not in ("outline", "mini", "micro"):
        raise ValueError(
            f"Locate has no {variant!r} variant; available: outline, solid, mini, micro"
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
                <SvgLine x1={2} x2={5} y1={12} y2={12} />
                <SvgLine x1={19} x2={22} y1={12} y2={12} />
                <SvgLine x1={12} x2={12} y1={2} y2={5} />
                <SvgLine x1={12} x2={12} y1={19} y2={22} />
                <SvgCircle cx={12} cy={12} r={7} />
    </Svg>
    )


def LocateFixed(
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
                <SvgLine x1={2} x2={5} y1={12} y2={12} />
                <SvgLine x1={19} x2={22} y1={12} y2={12} />
                <SvgLine x1={12} x2={12} y1={2} y2={5} />
                <SvgLine x1={12} x2={12} y1={19} y2={22} />
                <SvgCircle cx={12} cy={12} r={7} />
                <SvgCircle cx={12} cy={12} r={3} />
        </Svg>
        )
    if variant == "mini":
        size = 20
    if variant == "micro":
        size = 16
    if variant not in ("outline", "mini", "micro"):
        raise ValueError(
            f"LocateFixed has no {variant!r} variant; available: outline, solid, mini, micro"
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
                <SvgLine x1={2} x2={5} y1={12} y2={12} />
                <SvgLine x1={19} x2={22} y1={12} y2={12} />
                <SvgLine x1={12} x2={12} y1={2} y2={5} />
                <SvgLine x1={12} x2={12} y1={19} y2={22} />
                <SvgCircle cx={12} cy={12} r={7} />
                <SvgCircle cx={12} cy={12} r={3} />
    </Svg>
    )


def LocateOff(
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
                <SvgPath d="M12 19v3" />
                <SvgPath d="M12 2v3" />
                <SvgPath d="M18.89 13.24a7 7 0 0 0-8.13-8.13" />
                <SvgPath d="M19 12h3" />
                <SvgPath d="M2 12h3" />
                <SvgPath d="m2 2 20 20" />
                <SvgPath d="M7.05 7.05a7 7 0 0 0 9.9 9.9" />
        </Svg>
        )
    if variant == "mini":
        size = 20
    if variant == "micro":
        size = 16
    if variant not in ("outline", "mini", "micro"):
        raise ValueError(
            f"LocateOff has no {variant!r} variant; available: outline, solid, mini, micro"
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
                <SvgPath d="M12 19v3" />
                <SvgPath d="M12 2v3" />
                <SvgPath d="M18.89 13.24a7 7 0 0 0-8.13-8.13" />
                <SvgPath d="M19 12h3" />
                <SvgPath d="M2 12h3" />
                <SvgPath d="m2 2 20 20" />
                <SvgPath d="M7.05 7.05a7 7 0 0 0 9.9 9.9" />
    </Svg>
    )
