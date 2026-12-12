from __future__ import annotations

from typing import Any

from ruo import Element
from ruo.svg import Svg, SvgCircle, SvgPath

__all__ = ["TicTacToe"]


def TicTacToe(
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
                <SvgPath d="M12 2v20" />
                <SvgPath d="m21 16-5 5" />
                <SvgPath d="m21 21-5-5" />
                <SvgPath d="M22 12H2" />
                <SvgPath d="M8 3 3 8" />
                <SvgPath d="M8 8 3 3" />
                <SvgCircle cx={18.5} cy={5.5} r={2.5} />
                <SvgCircle cx={5.5} cy={18.5} r={2.5} />
        </Svg>
        )
    if variant == "mini":
        size = 20
    if variant == "micro":
        size = 16
    if variant not in ("outline", "mini", "micro"):
        raise ValueError(
            f"TicTacToe has no {variant!r} variant; available: outline, solid, mini, micro"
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
                <SvgPath d="M12 2v20" />
                <SvgPath d="m21 16-5 5" />
                <SvgPath d="m21 21-5-5" />
                <SvgPath d="M22 12H2" />
                <SvgPath d="M8 3 3 8" />
                <SvgPath d="M8 8 3 3" />
                <SvgCircle cx={18.5} cy={5.5} r={2.5} />
                <SvgCircle cx={5.5} cy={18.5} r={2.5} />
    </Svg>
    )
