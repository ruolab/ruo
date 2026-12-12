from __future__ import annotations

from typing import Any

from ruo import Element
from ruo.svg import Svg, SvgPath

__all__ = ["Squircle", "SquircleDashed"]


def Squircle(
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
                <SvgPath d="M12 3c7.2 0 9 1.8 9 9s-1.8 9-9 9-9-1.8-9-9 1.8-9 9-9" />
        </Svg>
        )
    if variant == "mini":
        size = 20
    if variant == "micro":
        size = 16
    if variant not in ("outline", "mini", "micro"):
        raise ValueError(
            f"Squircle has no {variant!r} variant; available: outline, solid, mini, micro"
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
                <SvgPath d="M12 3c7.2 0 9 1.8 9 9s-1.8 9-9 9-9-1.8-9-9 1.8-9 9-9" />
    </Svg>
    )


def SquircleDashed(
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
                <SvgPath d="M13.77 3.043a34 34 0 0 0-3.54 0" />
                <SvgPath d="M13.771 20.956a33 33 0 0 1-3.541.001" />
                <SvgPath d="M20.18 17.74c-.51 1.15-1.29 1.93-2.439 2.44" />
                <SvgPath d="M20.18 6.259c-.51-1.148-1.291-1.929-2.44-2.438" />
                <SvgPath d="M20.957 10.23a33 33 0 0 1 0 3.54" />
                <SvgPath d="M3.043 10.23a34 34 0 0 0 .001 3.541" />
                <SvgPath d="M6.26 20.179c-1.15-.508-1.93-1.29-2.44-2.438" />
                <SvgPath d="M6.26 3.82c-1.149.51-1.93 1.291-2.44 2.44" />
        </Svg>
        )
    if variant == "mini":
        size = 20
    if variant == "micro":
        size = 16
    if variant not in ("outline", "mini", "micro"):
        raise ValueError(
            f"SquircleDashed has no {variant!r} variant; available: outline, solid, mini, micro"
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
                <SvgPath d="M13.77 3.043a34 34 0 0 0-3.54 0" />
                <SvgPath d="M13.771 20.956a33 33 0 0 1-3.541.001" />
                <SvgPath d="M20.18 17.74c-.51 1.15-1.29 1.93-2.439 2.44" />
                <SvgPath d="M20.18 6.259c-.51-1.148-1.291-1.929-2.44-2.438" />
                <SvgPath d="M20.957 10.23a33 33 0 0 1 0 3.54" />
                <SvgPath d="M3.043 10.23a34 34 0 0 0 .001 3.541" />
                <SvgPath d="M6.26 20.179c-1.15-.508-1.93-1.29-2.44-2.438" />
                <SvgPath d="M6.26 3.82c-1.149.51-1.93 1.291-2.44 2.44" />
    </Svg>
    )
