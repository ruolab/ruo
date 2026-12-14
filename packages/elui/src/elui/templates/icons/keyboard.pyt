from __future__ import annotations

from typing import Any

from ruo import Element
from ruo.svg import Svg, SvgPath, SvgRect

__all__ = ["Keyboard", "KeyboardMusic", "KeyboardOff"]


def Keyboard(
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
                <SvgPath d="M10 8h.01" />
                <SvgPath d="M12 12h.01" />
                <SvgPath d="M14 8h.01" />
                <SvgPath d="M16 12h.01" />
                <SvgPath d="M18 8h.01" />
                <SvgPath d="M6 8h.01" />
                <SvgPath d="M7 16h10" />
                <SvgPath d="M8 12h.01" />
                <SvgRect width={20} height={16} x={2} y={4} rx={2} />
        </Svg>
        )
    if variant == "mini":
        size = 20
    if variant == "micro":
        size = 16
    if variant not in ("outline", "mini", "micro"):
        raise ValueError(
            f"Keyboard has no {variant!r} variant; available: outline, solid, mini, micro"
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
                <SvgPath d="M10 8h.01" />
                <SvgPath d="M12 12h.01" />
                <SvgPath d="M14 8h.01" />
                <SvgPath d="M16 12h.01" />
                <SvgPath d="M18 8h.01" />
                <SvgPath d="M6 8h.01" />
                <SvgPath d="M7 16h10" />
                <SvgPath d="M8 12h.01" />
                <SvgRect width={20} height={16} x={2} y={4} rx={2} />
    </Svg>
    )


def KeyboardMusic(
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
                <SvgPath d="M6 8h4" />
                <SvgPath d="M14 8h.01" />
                <SvgPath d="M18 8h.01" />
                <SvgPath d="M2 12h20" />
                <SvgPath d="M6 12v4" />
                <SvgPath d="M10 12v4" />
                <SvgPath d="M14 12v4" />
                <SvgPath d="M18 12v4" />
        </Svg>
        )
    if variant == "mini":
        size = 20
    if variant == "micro":
        size = 16
    if variant not in ("outline", "mini", "micro"):
        raise ValueError(
            f"KeyboardMusic has no {variant!r} variant; available: outline, solid, mini, micro"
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
                <SvgPath d="M6 8h4" />
                <SvgPath d="M14 8h.01" />
                <SvgPath d="M18 8h.01" />
                <SvgPath d="M2 12h20" />
                <SvgPath d="M6 12v4" />
                <SvgPath d="M10 12v4" />
                <SvgPath d="M14 12v4" />
                <SvgPath d="M18 12v4" />
    </Svg>
    )


def KeyboardOff(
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
                <SvgPath d="M20 4a2 2 0 0 1 2 2" />
                <SvgPath d="M22 6v10.41" />
                <SvgPath d="M7 16h9" />
                <SvgPath d="M9.69 4H20" />
                <SvgPath d="M14 8h.01" />
                <SvgPath d="M18 8h.01" />
                <SvgPath d="m2 2 20 20" />
                <SvgPath d="M20 20H4a2 2 0 0 1-2-2V6a2 2 0 0 1 2-2" />
                <SvgPath d="M6 8h.01" />
                <SvgPath d="M8 12h.01" />
        </Svg>
        )
    if variant == "mini":
        size = 20
    if variant == "micro":
        size = 16
    if variant not in ("outline", "mini", "micro"):
        raise ValueError(
            f"KeyboardOff has no {variant!r} variant; available: outline, solid, mini, micro"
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
                <SvgPath d="M20 4a2 2 0 0 1 2 2" />
                <SvgPath d="M22 6v10.41" />
                <SvgPath d="M7 16h9" />
                <SvgPath d="M9.69 4H20" />
                <SvgPath d="M14 8h.01" />
                <SvgPath d="M18 8h.01" />
                <SvgPath d="m2 2 20 20" />
                <SvgPath d="M20 20H4a2 2 0 0 1-2-2V6a2 2 0 0 1 2-2" />
                <SvgPath d="M6 8h.01" />
                <SvgPath d="M8 12h.01" />
    </Svg>
    )
