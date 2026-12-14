from __future__ import annotations

from typing import Any

from ruo import Element
from ruo.svg import Svg, SvgCircle, SvgPath

__all__ = ["VectorPolygon", "VectorSquare"]


def VectorPolygon(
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
                <SvgPath d="m12.828 4.813 5.344 2.375" />
                <SvgPath d="m15.769 18.153 3.461-8.306" />
                <SvgPath d="m5.687 14.074 7.625 4.852" />
                <SvgPath d="M9.772 5.579 5.228 11.42" />
                <SvgCircle cx={11} cy={4} r={2} />
                <SvgCircle cx={15} cy={20} r={2} />
                <SvgCircle cx={20} cy={8} r={2} />
                <SvgCircle cx={4} cy={13} r={2} />
        </Svg>
        )
    if variant == "mini":
        size = 20
    if variant == "micro":
        size = 16
    if variant not in ("outline", "mini", "micro"):
        raise ValueError(
            f"VectorPolygon has no {variant!r} variant; available: outline, solid, mini, micro"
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
                <SvgPath d="m12.828 4.813 5.344 2.375" />
                <SvgPath d="m15.769 18.153 3.461-8.306" />
                <SvgPath d="m5.687 14.074 7.625 4.852" />
                <SvgPath d="M9.772 5.579 5.228 11.42" />
                <SvgCircle cx={11} cy={4} r={2} />
                <SvgCircle cx={15} cy={20} r={2} />
                <SvgCircle cx={20} cy={8} r={2} />
                <SvgCircle cx={4} cy={13} r={2} />
    </Svg>
    )


def VectorSquare(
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
                <SvgPath d="M17.055 4.533a24 24 0 0 0-10.11 0" />
                <SvgPath d="M19.467 17.055a24 24 0 0 0 0-10.11" />
                <SvgPath d="M4.533 6.945a24 24 0 0 0 0 10.11" />
                <SvgPath d="M6.945 19.467a24 24 0 0 0 10.11 0" />
                <SvgCircle cx={19} cy={19} r={2} />
                <SvgCircle cx={19} cy={5} r={2} />
                <SvgCircle cx={5} cy={19} r={2} />
                <SvgCircle cx={5} cy={5} r={2} />
        </Svg>
        )
    if variant == "mini":
        size = 20
    if variant == "micro":
        size = 16
    if variant not in ("outline", "mini", "micro"):
        raise ValueError(
            f"VectorSquare has no {variant!r} variant; available: outline, solid, mini, micro"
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
                <SvgPath d="M17.055 4.533a24 24 0 0 0-10.11 0" />
                <SvgPath d="M19.467 17.055a24 24 0 0 0 0-10.11" />
                <SvgPath d="M4.533 6.945a24 24 0 0 0 0 10.11" />
                <SvgPath d="M6.945 19.467a24 24 0 0 0 10.11 0" />
                <SvgCircle cx={19} cy={19} r={2} />
                <SvgCircle cx={19} cy={5} r={2} />
                <SvgCircle cx={5} cy={19} r={2} />
                <SvgCircle cx={5} cy={5} r={2} />
    </Svg>
    )
