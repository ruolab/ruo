from __future__ import annotations

from typing import Any

from ruo import Element
from ruo.svg import Svg, SvgCircle, SvgPath

__all__ = ["Faucet"]


def Faucet(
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
                <SvgPath d="M10.083 5.428 5.57 4.083a2 2 0 1 0 .001 3.834l4.512-1.345" />
                <SvgPath d="M12 8v3" />
                <SvgPath d="m13.917 5.428 4.511-1.345a2 2 0 1 1 0 3.834l-4.51-1.345" />
                <SvgPath d="M18 17v-4.006" />
                <SvgPath d="M22 11v8" />
                <SvgPath d="M22 12h-3a1 1 0 0 0-1 .994h-2.539a4 4 0 0 0-6.915-.012L7 13a5 5 0 0 0-5 5v1a1 1 0 0 0 1 1h2a1 1 0 0 0 1-1v-1a1 1 0 0 1 .995-1l1.552.018a4 4 0 0 0 6.907 0L18 17a1 1 0 0 0 1 1h3" />
                <SvgCircle cx={12} cy={6} r={2} />
        </Svg>
        )
    if variant == "mini":
        size = 20
    if variant == "micro":
        size = 16
    if variant not in ("outline", "mini", "micro"):
        raise ValueError(
            f"Faucet has no {variant!r} variant; available: outline, solid, mini, micro"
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
                <SvgPath d="M10.083 5.428 5.57 4.083a2 2 0 1 0 .001 3.834l4.512-1.345" />
                <SvgPath d="M12 8v3" />
                <SvgPath d="m13.917 5.428 4.511-1.345a2 2 0 1 1 0 3.834l-4.51-1.345" />
                <SvgPath d="M18 17v-4.006" />
                <SvgPath d="M22 11v8" />
                <SvgPath d="M22 12h-3a1 1 0 0 0-1 .994h-2.539a4 4 0 0 0-6.915-.012L7 13a5 5 0 0 0-5 5v1a1 1 0 0 0 1 1h2a1 1 0 0 0 1-1v-1a1 1 0 0 1 .995-1l1.552.018a4 4 0 0 0 6.907 0L18 17a1 1 0 0 0 1 1h3" />
                <SvgCircle cx={12} cy={6} r={2} />
    </Svg>
    )
