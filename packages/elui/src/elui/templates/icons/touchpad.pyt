from __future__ import annotations

from typing import Any

from ruo import Element
from ruo.svg import Svg, SvgPath, SvgRect

__all__ = ["Touchpad", "TouchpadOff"]


def Touchpad(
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
                <SvgRect width={20} height={16} x={2} y={4} rx={2} />
                <SvgPath d="M2 14h20" />
                <SvgPath d="M12 20v-6" />
        </Svg>
        )
    if variant == "mini":
        size = 20
    if variant == "micro":
        size = 16
    if variant not in ("outline", "mini", "micro"):
        raise ValueError(
            f"Touchpad has no {variant!r} variant; available: outline, solid, mini, micro"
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
                <SvgRect width={20} height={16} x={2} y={4} rx={2} />
                <SvgPath d="M2 14h20" />
                <SvgPath d="M12 20v-6" />
    </Svg>
    )


def TouchpadOff(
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
                <SvgPath d="M12 20v-6" />
                <SvgPath d="M19.656 14H22" />
                <SvgPath d="M2 14h12" />
                <SvgPath d="m2 2 20 20" />
                <SvgPath d="M20 20H4a2 2 0 0 1-2-2V6a2 2 0 0 1 2-2" />
                <SvgPath d="M9.656 4H20a2 2 0 0 1 2 2v10.344" />
        </Svg>
        )
    if variant == "mini":
        size = 20
    if variant == "micro":
        size = 16
    if variant not in ("outline", "mini", "micro"):
        raise ValueError(
            f"TouchpadOff has no {variant!r} variant; available: outline, solid, mini, micro"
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
                <SvgPath d="M12 20v-6" />
                <SvgPath d="M19.656 14H22" />
                <SvgPath d="M2 14h12" />
                <SvgPath d="m2 2 20 20" />
                <SvgPath d="M20 20H4a2 2 0 0 1-2-2V6a2 2 0 0 1 2-2" />
                <SvgPath d="M9.656 4H20a2 2 0 0 1 2 2v10.344" />
    </Svg>
    )
