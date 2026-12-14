from __future__ import annotations

from typing import Any

from ruo import Element
from ruo.svg import Svg, SvgCircle, SvgPath, SvgRect

__all__ = ["PerfumeBottle"]


def PerfumeBottle(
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
                <SvgPath d="M5 22h6.072" />
                <SvgPath d="M15 5c8-1 8.328 7.676 5 9.536" />
                <SvgPath d="M15.802 10.308C14.776 9.465 14 8.496 14 7" />
                <SvgPath d="M2 2h.01" />
                <SvgPath d="M2 7h.01" />
                <SvgPath d="M5 4.5h.01" />
                <SvgPath d="M8.127 22A8 8 0 0 1 4 15a3 3 0 0 1 .879-2.121C6.879 10.879 10 10 10 7" />
                <SvgCircle cx={18} cy={18} r={4} />
                <SvgRect x={9} y={2} width={6} height={5} rx={1} />
        </Svg>
        )
    if variant == "mini":
        size = 20
    if variant == "micro":
        size = 16
    if variant not in ("outline", "mini", "micro"):
        raise ValueError(
            f"PerfumeBottle has no {variant!r} variant; available: outline, solid, mini, micro"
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
                <SvgPath d="M5 22h6.072" />
                <SvgPath d="M15 5c8-1 8.328 7.676 5 9.536" />
                <SvgPath d="M15.802 10.308C14.776 9.465 14 8.496 14 7" />
                <SvgPath d="M2 2h.01" />
                <SvgPath d="M2 7h.01" />
                <SvgPath d="M5 4.5h.01" />
                <SvgPath d="M8.127 22A8 8 0 0 1 4 15a3 3 0 0 1 .879-2.121C6.879 10.879 10 10 10 7" />
                <SvgCircle cx={18} cy={18} r={4} />
                <SvgRect x={9} y={2} width={6} height={5} rx={1} />
    </Svg>
    )
