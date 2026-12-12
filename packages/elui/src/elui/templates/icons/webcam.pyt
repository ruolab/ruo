from __future__ import annotations

from typing import Any

from ruo import Element
from ruo.svg import Svg, SvgCircle, SvgPath

__all__ = ["Webcam", "WebcamOff"]


def Webcam(
    size: int = 24,
    variant: str = "outline",
    color: str | None = None,
    strokeWidth: float = 1.5,
    className: str = "",
    **props: Any,
) -> Element:
    if variant != "outline":
        raise ValueError(
            f"Webcam has no {variant!r} variant; available: outline"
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
            <SvgCircle cx={12} cy={10} r={8} />
            <SvgCircle cx={12} cy={10} r={3} />
            <SvgPath d="M7 22h10" />
            <SvgPath d="M12 22v-4" />
    </Svg>
    )


def WebcamOff(
    size: int = 24,
    variant: str = "outline",
    color: str | None = None,
    strokeWidth: float = 1.5,
    className: str = "",
    **props: Any,
) -> Element:
    if variant != "outline":
        raise ValueError(
            f"WebcamOff has no {variant!r} variant; available: outline"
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
            <SvgPath d="M12 22v-4" />
            <SvgPath d="M12.754 7.096a3 3 0 0 1 2.15 2.15" />
            <SvgPath d="M12.863 12.873a3 3 0 0 1-3.736-3.735" />
            <SvgPath d="M16.566 16.57A8 8 0 0 1 5.43 5.433" />
            <SvgPath d="m2 2 20 20" />
            <SvgPath d="M7 22h10" />
            <SvgPath d="M8.478 2.817a8 8 0 0 1 10.705 10.705" />
    </Svg>
    )
