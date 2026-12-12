from __future__ import annotations

from typing import Any

from ruo import Element
from ruo.svg import Svg, SvgCircle, SvgPath

__all__ = ["Biohazard"]


def Biohazard(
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
                <SvgCircle cx={12} cy={11.9} r={2} />
                <SvgPath d="M6.7 3.4c-.9 2.5 0 5.2 2.2 6.7C6.5 9 3.7 9.6 2 11.6" />
                <SvgPath d="m8.9 10.1 1.4.8" />
                <SvgPath d="M17.3 3.4c.9 2.5 0 5.2-2.2 6.7 2.4-1.2 5.2-.6 6.9 1.5" />
                <SvgPath d="m15.1 10.1-1.4.8" />
                <SvgPath d="M16.7 20.8c-2.6-.4-4.6-2.6-4.7-5.3-.2 2.6-2.1 4.8-4.7 5.2" />
                <SvgPath d="M12 13.9v1.6" />
                <SvgPath d="M13.5 5.4q-1.5-.3-3 0" />
                <SvgPath d="M17 16.4c.7-.7 1.2-1.6 1.5-2.5" />
                <SvgPath d="M5.5 13.9c.3.9.8 1.8 1.5 2.5" />
        </Svg>
        )
    if variant == "mini":
        size = 20
    if variant == "micro":
        size = 16
    if variant not in ("outline", "mini", "micro"):
        raise ValueError(
            f"Biohazard has no {variant!r} variant; available: outline, solid, mini, micro"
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
                <SvgCircle cx={12} cy={11.9} r={2} />
                <SvgPath d="M6.7 3.4c-.9 2.5 0 5.2 2.2 6.7C6.5 9 3.7 9.6 2 11.6" />
                <SvgPath d="m8.9 10.1 1.4.8" />
                <SvgPath d="M17.3 3.4c.9 2.5 0 5.2-2.2 6.7 2.4-1.2 5.2-.6 6.9 1.5" />
                <SvgPath d="m15.1 10.1-1.4.8" />
                <SvgPath d="M16.7 20.8c-2.6-.4-4.6-2.6-4.7-5.3-.2 2.6-2.1 4.8-4.7 5.2" />
                <SvgPath d="M12 13.9v1.6" />
                <SvgPath d="M13.5 5.4q-1.5-.3-3 0" />
                <SvgPath d="M17 16.4c.7-.7 1.2-1.6 1.5-2.5" />
                <SvgPath d="M5.5 13.9c.3.9.8 1.8 1.5 2.5" />
    </Svg>
    )
