from __future__ import annotations

from typing import Any

from ruo import Element
from ruo.svg import Svg, SvgCircle, SvgPath

__all__ = ["RobotArm", "RobotVacuum"]


def RobotArm(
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
                <SvgPath d="M12 21 7.5 8.322" />
                <SvgPath d="m14 7 1.75-3.767a.5.5 0 0 1 .662-.172L20 5.005" />
                <SvgPath d="m20 8.998-3.588 1.944a.5.5 0 0 1-.662-.172L14 7H8" />
                <SvgPath d="M3.486 21h10" />
                <SvgPath d="M5 21V8.732" />
                <SvgCircle cx={6} cy={7} r={2} />
        </Svg>
        )
    if variant == "mini":
        size = 20
    if variant == "micro":
        size = 16
    if variant not in ("outline", "mini", "micro"):
        raise ValueError(
            f"RobotArm has no {variant!r} variant; available: outline, solid, mini, micro"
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
                <SvgPath d="M12 21 7.5 8.322" />
                <SvgPath d="m14 7 1.75-3.767a.5.5 0 0 1 .662-.172L20 5.005" />
                <SvgPath d="m20 8.998-3.588 1.944a.5.5 0 0 1-.662-.172L14 7H8" />
                <SvgPath d="M3.486 21h10" />
                <SvgPath d="M5 21V8.732" />
                <SvgCircle cx={6} cy={7} r={2} />
    </Svg>
    )


def RobotVacuum(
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
                <SvgPath d="M11 17h2" />
                <SvgPath d="M12 12h.01" />
                <SvgPath d="M17 12a5 5 0 0 0-10 0" />
                <SvgPath d="M19 2v2.8" />
                <SvgPath d="M2 5h2.8" />
                <SvgPath d="M22 5h-2.8" />
                <SvgPath d="M5 2v2.8" />
                <SvgCircle cx={12} cy={12} r={10} />
        </Svg>
        )
    if variant == "mini":
        size = 20
    if variant == "micro":
        size = 16
    if variant not in ("outline", "mini", "micro"):
        raise ValueError(
            f"RobotVacuum has no {variant!r} variant; available: outline, solid, mini, micro"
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
                <SvgPath d="M11 17h2" />
                <SvgPath d="M12 12h.01" />
                <SvgPath d="M17 12a5 5 0 0 0-10 0" />
                <SvgPath d="M19 2v2.8" />
                <SvgPath d="M2 5h2.8" />
                <SvgPath d="M22 5h-2.8" />
                <SvgPath d="M5 2v2.8" />
                <SvgCircle cx={12} cy={12} r={10} />
    </Svg>
    )
