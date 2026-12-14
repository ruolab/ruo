from __future__ import annotations

from typing import Any

from ruo import Element
from ruo.svg import Svg, SvgCircle, SvgPath

__all__ = ["Grape"]


def Grape(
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
                <SvgPath d="M22 5V2l-5.89 5.89" />
                <SvgCircle cx={16.6} cy={15.89} r={3} />
                <SvgCircle cx={8.11} cy={7.4} r={3} />
                <SvgCircle cx={12.35} cy={11.65} r={3} />
                <SvgCircle cx={13.91} cy={5.85} r={3} />
                <SvgCircle cx={18.15} cy={10.09} r={3} />
                <SvgCircle cx={6.56} cy={13.2} r={3} />
                <SvgCircle cx={10.8} cy={17.44} r={3} />
                <SvgCircle cx={5} cy={19} r={3} />
        </Svg>
        )
    if variant == "mini":
        size = 20
    if variant == "micro":
        size = 16
    if variant not in ("outline", "mini", "micro"):
        raise ValueError(
            f"Grape has no {variant!r} variant; available: outline, solid, mini, micro"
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
                <SvgPath d="M22 5V2l-5.89 5.89" />
                <SvgCircle cx={16.6} cy={15.89} r={3} />
                <SvgCircle cx={8.11} cy={7.4} r={3} />
                <SvgCircle cx={12.35} cy={11.65} r={3} />
                <SvgCircle cx={13.91} cy={5.85} r={3} />
                <SvgCircle cx={18.15} cy={10.09} r={3} />
                <SvgCircle cx={6.56} cy={13.2} r={3} />
                <SvgCircle cx={10.8} cy={17.44} r={3} />
                <SvgCircle cx={5} cy={19} r={3} />
    </Svg>
    )
