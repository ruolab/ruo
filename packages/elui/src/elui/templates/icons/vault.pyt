from __future__ import annotations

from typing import Any

from ruo import Element
from ruo.svg import Svg, SvgCircle, SvgPath, SvgRect

__all__ = ["Vault"]


def Vault(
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
                <SvgRect width={18} height={18} x={3} y={3} rx={2} />
                <SvgCircle cx={7.5} cy={7.5} r={0.5} fill="currentColor" />
                <SvgPath d="m7.9 7.9 2.7 2.7" />
                <SvgCircle cx={16.5} cy={7.5} r={0.5} fill="currentColor" />
                <SvgPath d="m13.4 10.6 2.7-2.7" />
                <SvgCircle cx={7.5} cy={16.5} r={0.5} fill="currentColor" />
                <SvgPath d="m7.9 16.1 2.7-2.7" />
                <SvgCircle cx={16.5} cy={16.5} r={0.5} fill="currentColor" />
                <SvgPath d="m13.4 13.4 2.7 2.7" />
                <SvgCircle cx={12} cy={12} r={2} />
        </Svg>
        )
    if variant == "mini":
        size = 20
    if variant == "micro":
        size = 16
    if variant not in ("outline", "mini", "micro"):
        raise ValueError(
            f"Vault has no {variant!r} variant; available: outline, solid, mini, micro"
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
                <SvgRect width={18} height={18} x={3} y={3} rx={2} />
                <SvgCircle cx={7.5} cy={7.5} r={0.5} fill="currentColor" />
                <SvgPath d="m7.9 7.9 2.7 2.7" />
                <SvgCircle cx={16.5} cy={7.5} r={0.5} fill="currentColor" />
                <SvgPath d="m13.4 10.6 2.7-2.7" />
                <SvgCircle cx={7.5} cy={16.5} r={0.5} fill="currentColor" />
                <SvgPath d="m7.9 16.1 2.7-2.7" />
                <SvgCircle cx={16.5} cy={16.5} r={0.5} fill="currentColor" />
                <SvgPath d="m13.4 13.4 2.7 2.7" />
                <SvgCircle cx={12} cy={12} r={2} />
    </Svg>
    )
