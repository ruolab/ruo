from __future__ import annotations

from typing import Any

from ruo import Element
from ruo.svg import Svg, SvgCircle, SvgPath

__all__ = ["Virus", "VirusOff"]


def Virus(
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
                <SvgPath d="M12 14.991h.01" />
                <SvgPath d="M12 22v-3" />
                <SvgPath d="M12 2v3" />
                <SvgPath d="M13 22h-2" />
                <SvgPath d="M13 2h-2" />
                <SvgPath d="M13.99 10H14" />
                <SvgPath d="m16.5 19.794-1-1.733" />
                <SvgPath d="m16.5 4.205-1 1.732" />
                <SvgPath d="m19.794 16.5-1.732-1" />
                <SvgPath d="m19.794 7.5-1.732 1" />
                <SvgPath d="M2 12h3" />
                <SvgPath d="M2 13v-2" />
                <SvgPath d="M22 12h-3" />
                <SvgPath d="M22 13v-2" />
                <SvgPath d="m4.206 16.5 1.732-1" />
                <SvgPath d="m4.206 7.5 1.732 1" />
                <SvgPath d="m7.5 19.794 1-1.733" />
                <SvgPath d="m7.5 4.205 1 1.732" />
                <SvgPath d="M9 12h.01" />
                <SvgCircle cx={12} cy={12} r={7} />
        </Svg>
        )
    if variant == "mini":
        size = 20
    if variant == "micro":
        size = 16
    if variant not in ("outline", "mini", "micro"):
        raise ValueError(
            f"Virus has no {variant!r} variant; available: outline, solid, mini, micro"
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
                <SvgPath d="M12 14.991h.01" />
                <SvgPath d="M12 22v-3" />
                <SvgPath d="M12 2v3" />
                <SvgPath d="M13 22h-2" />
                <SvgPath d="M13 2h-2" />
                <SvgPath d="M13.99 10H14" />
                <SvgPath d="m16.5 19.794-1-1.733" />
                <SvgPath d="m16.5 4.205-1 1.732" />
                <SvgPath d="m19.794 16.5-1.732-1" />
                <SvgPath d="m19.794 7.5-1.732 1" />
                <SvgPath d="M2 12h3" />
                <SvgPath d="M2 13v-2" />
                <SvgPath d="M22 12h-3" />
                <SvgPath d="M22 13v-2" />
                <SvgPath d="m4.206 16.5 1.732-1" />
                <SvgPath d="m4.206 7.5 1.732 1" />
                <SvgPath d="m7.5 19.794 1-1.733" />
                <SvgPath d="m7.5 4.205 1 1.732" />
                <SvgPath d="M9 12h.01" />
                <SvgCircle cx={12} cy={12} r={7} />
    </Svg>
    )


def VirusOff(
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
                <SvgPath d="M10.01 10h.01" />
                <SvgPath d="M12 14.991h.01" />
                <SvgPath d="M12 22v-3" />
                <SvgPath d="M12 2v3" />
                <SvgPath d="M13 22h-2" />
                <SvgPath d="M13 2h-2" />
                <SvgPath d="m16.5 19.794-1-1.733" />
                <SvgPath d="m16.5 4.205-1 1.732" />
                <SvgPath d="M18.891 13.235a7 7 0 0 0-8.126-8.126" />
                <SvgPath d="m19.794 7.5-1.732 1" />
                <SvgPath d="M2 12h3" />
                <SvgPath d="M2 13v-2" />
                <SvgPath d="m2 2 20 20" />
                <SvgPath d="M22 12h-3" />
                <SvgPath d="M22 13v-2" />
                <SvgPath d="m4.206 16.5 1.732-1" />
                <SvgPath d="m4.206 7.5 1.732 1" />
                <SvgPath d="M7.05 7.05a7 7 0 0 0 9.9 9.9" />
                <SvgPath d="m7.5 19.794 1-1.733" />
                <SvgPath d="M9 12h.01" />
        </Svg>
        )
    if variant == "mini":
        size = 20
    if variant == "micro":
        size = 16
    if variant not in ("outline", "mini", "micro"):
        raise ValueError(
            f"VirusOff has no {variant!r} variant; available: outline, solid, mini, micro"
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
                <SvgPath d="M10.01 10h.01" />
                <SvgPath d="M12 14.991h.01" />
                <SvgPath d="M12 22v-3" />
                <SvgPath d="M12 2v3" />
                <SvgPath d="M13 22h-2" />
                <SvgPath d="M13 2h-2" />
                <SvgPath d="m16.5 19.794-1-1.733" />
                <SvgPath d="m16.5 4.205-1 1.732" />
                <SvgPath d="M18.891 13.235a7 7 0 0 0-8.126-8.126" />
                <SvgPath d="m19.794 7.5-1.732 1" />
                <SvgPath d="M2 12h3" />
                <SvgPath d="M2 13v-2" />
                <SvgPath d="m2 2 20 20" />
                <SvgPath d="M22 12h-3" />
                <SvgPath d="M22 13v-2" />
                <SvgPath d="m4.206 16.5 1.732-1" />
                <SvgPath d="m4.206 7.5 1.732 1" />
                <SvgPath d="M7.05 7.05a7 7 0 0 0 9.9 9.9" />
                <SvgPath d="m7.5 19.794 1-1.733" />
                <SvgPath d="M9 12h.01" />
    </Svg>
    )
