from __future__ import annotations

from typing import Any

from ruo import Element
from ruo.svg import Svg, SvgCircle, SvgPath

__all__ = ["MidiPort"]


def MidiPort(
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
                <SvgPath d="M12 18h.01" />
                <SvgPath d="M15 2.458V5a1 1 0 0 1-1 1h-4a1 1 0 0 1-1-1V2.458" />
                <SvgPath d="M16 16h.01" />
                <SvgPath d="M18 12h.01" />
                <SvgPath d="M6 12h.01" />
                <SvgPath d="M8 16h.01" />
                <SvgCircle cx={12} cy={12} r={10} />
        </Svg>
        )
    if variant == "mini":
        size = 20
    if variant == "micro":
        size = 16
    if variant not in ("outline", "mini", "micro"):
        raise ValueError(
            f"MidiPort has no {variant!r} variant; available: outline, solid, mini, micro"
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
                <SvgPath d="M12 18h.01" />
                <SvgPath d="M15 2.458V5a1 1 0 0 1-1 1h-4a1 1 0 0 1-1-1V2.458" />
                <SvgPath d="M16 16h.01" />
                <SvgPath d="M18 12h.01" />
                <SvgPath d="M6 12h.01" />
                <SvgPath d="M8 16h.01" />
                <SvgCircle cx={12} cy={12} r={10} />
    </Svg>
    )
