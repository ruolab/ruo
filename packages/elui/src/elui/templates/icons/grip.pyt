from __future__ import annotations

from typing import Any

from ruo import Element
from ruo.svg import Svg, SvgCircle

__all__ = ["Grip", "GripHorizontal", "GripVertical"]


def Grip(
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
                <SvgCircle cx={12} cy={5} r={1} />
                <SvgCircle cx={19} cy={5} r={1} />
                <SvgCircle cx={5} cy={5} r={1} />
                <SvgCircle cx={12} cy={12} r={1} />
                <SvgCircle cx={19} cy={12} r={1} />
                <SvgCircle cx={5} cy={12} r={1} />
                <SvgCircle cx={12} cy={19} r={1} />
                <SvgCircle cx={19} cy={19} r={1} />
                <SvgCircle cx={5} cy={19} r={1} />
        </Svg>
        )
    if variant == "mini":
        size = 20
    if variant == "micro":
        size = 16
    if variant not in ("outline", "mini", "micro"):
        raise ValueError(
            f"Grip has no {variant!r} variant; available: outline, solid, mini, micro"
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
                <SvgCircle cx={12} cy={5} r={1} />
                <SvgCircle cx={19} cy={5} r={1} />
                <SvgCircle cx={5} cy={5} r={1} />
                <SvgCircle cx={12} cy={12} r={1} />
                <SvgCircle cx={19} cy={12} r={1} />
                <SvgCircle cx={5} cy={12} r={1} />
                <SvgCircle cx={12} cy={19} r={1} />
                <SvgCircle cx={19} cy={19} r={1} />
                <SvgCircle cx={5} cy={19} r={1} />
    </Svg>
    )


def GripHorizontal(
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
                <SvgCircle cx={12} cy={9} r={1} />
                <SvgCircle cx={19} cy={9} r={1} />
                <SvgCircle cx={5} cy={9} r={1} />
                <SvgCircle cx={12} cy={15} r={1} />
                <SvgCircle cx={19} cy={15} r={1} />
                <SvgCircle cx={5} cy={15} r={1} />
        </Svg>
        )
    if variant == "mini":
        size = 20
    if variant == "micro":
        size = 16
    if variant not in ("outline", "mini", "micro"):
        raise ValueError(
            f"GripHorizontal has no {variant!r} variant; available: outline, solid, mini, micro"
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
                <SvgCircle cx={12} cy={9} r={1} />
                <SvgCircle cx={19} cy={9} r={1} />
                <SvgCircle cx={5} cy={9} r={1} />
                <SvgCircle cx={12} cy={15} r={1} />
                <SvgCircle cx={19} cy={15} r={1} />
                <SvgCircle cx={5} cy={15} r={1} />
    </Svg>
    )


def GripVertical(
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
                <SvgCircle cx={9} cy={12} r={1} />
                <SvgCircle cx={9} cy={5} r={1} />
                <SvgCircle cx={9} cy={19} r={1} />
                <SvgCircle cx={15} cy={12} r={1} />
                <SvgCircle cx={15} cy={5} r={1} />
                <SvgCircle cx={15} cy={19} r={1} />
        </Svg>
        )
    if variant == "mini":
        size = 20
    if variant == "micro":
        size = 16
    if variant not in ("outline", "mini", "micro"):
        raise ValueError(
            f"GripVertical has no {variant!r} variant; available: outline, solid, mini, micro"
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
                <SvgCircle cx={9} cy={12} r={1} />
                <SvgCircle cx={9} cy={5} r={1} />
                <SvgCircle cx={9} cy={19} r={1} />
                <SvgCircle cx={15} cy={12} r={1} />
                <SvgCircle cx={15} cy={5} r={1} />
                <SvgCircle cx={15} cy={19} r={1} />
    </Svg>
    )
