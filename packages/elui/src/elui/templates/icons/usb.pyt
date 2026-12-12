from __future__ import annotations

from typing import Any

from ruo import Element
from ruo.svg import Svg, SvgCircle, SvgPath, SvgRect

__all__ = ["Usb", "UsbCPort"]


def Usb(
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
                <SvgCircle cx={10} cy={7} r={1} />
                <SvgCircle cx={4} cy={20} r={1} />
                <SvgPath d="M4.7 19.3 19 5" />
                <SvgPath d="m21 3-3 1 2 2Z" />
                <SvgPath d="M9.26 7.68 5 12l2 5" />
                <SvgPath d="m10 14 5 2 3.5-3.5" />
                <SvgPath d="m18 12 1-1 1 1-1 1Z" />
        </Svg>
        )
    if variant == "mini":
        size = 20
    if variant == "micro":
        size = 16
    if variant not in ("outline", "mini", "micro"):
        raise ValueError(
            f"Usb has no {variant!r} variant; available: outline, solid, mini, micro"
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
                <SvgCircle cx={10} cy={7} r={1} />
                <SvgCircle cx={4} cy={20} r={1} />
                <SvgPath d="M4.7 19.3 19 5" />
                <SvgPath d="m21 3-3 1 2 2Z" />
                <SvgPath d="M9.26 7.68 5 12l2 5" />
                <SvgPath d="m10 14 5 2 3.5-3.5" />
                <SvgPath d="m18 12 1-1 1 1-1 1Z" />
    </Svg>
    )


def UsbCPort(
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
                <SvgPath d="M6 12h12" />
                <SvgRect x={2} y={8} width={20} height={8} rx={4} />
        </Svg>
        )
    if variant == "mini":
        size = 20
    if variant == "micro":
        size = 16
    if variant not in ("outline", "mini", "micro"):
        raise ValueError(
            f"UsbCPort has no {variant!r} variant; available: outline, solid, mini, micro"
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
                <SvgPath d="M6 12h12" />
                <SvgRect x={2} y={8} width={20} height={8} rx={4} />
    </Svg>
    )
