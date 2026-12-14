from __future__ import annotations

from typing import Any

from ruo import Element
from ruo.svg import Svg, SvgCircle, SvgPath

__all__ = ["ScatterChart"]


def ScatterChart(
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
                <SvgCircle cx={7.5} cy={7.5} r={0.5} fill="currentColor" />
                <SvgCircle cx={18.5} cy={5.5} r={0.5} fill="currentColor" />
                <SvgCircle cx={11.5} cy={11.5} r={0.5} fill="currentColor" />
                <SvgCircle cx={7.5} cy={16.5} r={0.5} fill="currentColor" />
                <SvgCircle cx={17.5} cy={14.5} r={0.5} fill="currentColor" />
                <SvgPath d="M3 3v16a2 2 0 0 0 2 2h16" />
        </Svg>
        )
    if variant == "mini":
        size = 20
    if variant == "micro":
        size = 16
    if variant not in ("outline", "mini", "micro"):
        raise ValueError(
            f"ScatterChart has no {variant!r} variant; available: outline, solid, mini, micro"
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
                <SvgCircle cx={7.5} cy={7.5} r={0.5} fill="currentColor" />
                <SvgCircle cx={18.5} cy={5.5} r={0.5} fill="currentColor" />
                <SvgCircle cx={11.5} cy={11.5} r={0.5} fill="currentColor" />
                <SvgCircle cx={7.5} cy={16.5} r={0.5} fill="currentColor" />
                <SvgCircle cx={17.5} cy={14.5} r={0.5} fill="currentColor" />
                <SvgPath d="M3 3v16a2 2 0 0 0 2 2h16" />
    </Svg>
    )
