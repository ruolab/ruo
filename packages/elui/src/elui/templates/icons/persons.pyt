from __future__ import annotations

from typing import Any

from ruo import Element
from ruo.svg import Svg, SvgCircle, SvgPath

__all__ = ["PersonsHoldingHands"]


def PersonsHoldingHands(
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
                <SvgPath d="m10 21-.578-1.734A26.6 26.6 0 0 0 7 14a26.6 26.6 0 0 0-2.422 5.266L4 21" />
                <SvgPath d="M17 8v6" />
                <SvgPath d="M2 13s2.415-5 5-5 5 5 5 5 2.415-5 5-5 5 5 5 5" />
                <SvgPath d="m20 21-.578-1.734A26.6 26.6 0 0 0 17 14a26.6 26.6 0 0 0-2.422 5.266L14 21" />
                <SvgPath d="M7 8v6" />
                <SvgCircle cx={17} cy={4} r={1} fill="currentColor" />
                <SvgCircle cx={7} cy={4} r={1} fill="currentColor" />
        </Svg>
        )
    if variant == "mini":
        size = 20
    if variant == "micro":
        size = 16
    if variant not in ("outline", "mini", "micro"):
        raise ValueError(
            f"PersonsHoldingHands has no {variant!r} variant; available: outline, solid, mini, micro"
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
                <SvgPath d="m10 21-.578-1.734A26.6 26.6 0 0 0 7 14a26.6 26.6 0 0 0-2.422 5.266L4 21" />
                <SvgPath d="M17 8v6" />
                <SvgPath d="M2 13s2.415-5 5-5 5 5 5 5 2.415-5 5-5 5 5 5 5" />
                <SvgPath d="m20 21-.578-1.734A26.6 26.6 0 0 0 17 14a26.6 26.6 0 0 0-2.422 5.266L14 21" />
                <SvgPath d="M7 8v6" />
                <SvgCircle cx={17} cy={4} r={1} fill="currentColor" />
                <SvgCircle cx={7} cy={4} r={1} fill="currentColor" />
    </Svg>
    )
