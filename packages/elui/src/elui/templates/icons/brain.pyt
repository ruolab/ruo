from __future__ import annotations

from typing import Any

from ruo import Element
from ruo.svg import Svg, SvgCircle, SvgPath

__all__ = ["Brain", "BrainCircuit", "BrainCog", "BrainOff"]


def Brain(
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
                <SvgPath d="M12 18V5" />
                <SvgPath d="M15 13a4.17 4.17 0 0 1-3-4 4.17 4.17 0 0 1-3 4" />
                <SvgPath d="M17.707 6.294A3 3 0 1 0 12 5a3 3 0 1 0-5.707 1.294" />
                <SvgPath d="M17.996 5.125a4 4 0 0 1 2.526 5.77" />
                <SvgPath d="M18 18a4 4 0 0 0 2-7.465" />
                <SvgPath d="M19.967 17.482a4 4 0 1 1-7.967.517 4 4 0 1 1-7.967-.517" />
                <SvgPath d="M6 18a4 4 0 0 1-2-7.465" />
                <SvgPath d="M6.004 5.125a4 4 0 0 0-2.526 5.77" />
        </Svg>
        )
    if variant == "mini":
        size = 20
    if variant == "micro":
        size = 16
    if variant not in ("outline", "mini", "micro"):
        raise ValueError(
            f"Brain has no {variant!r} variant; available: outline, solid, mini, micro"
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
                <SvgPath d="M12 18V5" />
                <SvgPath d="M15 13a4.17 4.17 0 0 1-3-4 4.17 4.17 0 0 1-3 4" />
                <SvgPath d="M17.707 6.294A3 3 0 1 0 12 5a3 3 0 1 0-5.707 1.294" />
                <SvgPath d="M17.996 5.125a4 4 0 0 1 2.526 5.77" />
                <SvgPath d="M18 18a4 4 0 0 0 2-7.465" />
                <SvgPath d="M19.967 17.482a4 4 0 1 1-7.967.517 4 4 0 1 1-7.967-.517" />
                <SvgPath d="M6 18a4 4 0 0 1-2-7.465" />
                <SvgPath d="M6.004 5.125a4 4 0 0 0-2.526 5.77" />
    </Svg>
    )


def BrainCircuit(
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
                <SvgPath d="M12 13h4" />
                <SvgPath d="M12 18h6a2 2 0 0 1 2 2v1" />
                <SvgPath d="M12 8h8" />
                <SvgPath d="M12 9a4.17 4.17 0 0 1-3 4" />
                <SvgPath d="M16 8V5a2 2 0 0 1 2-2" />
                <SvgPath d="M6 18a4 4 0 0 1-2-7.465" />
                <SvgPath d="M6.004 5.125a4 4 0 0 0-2.526 5.77" />
                <SvgPath d="M6.294 6.294A3 3 0 1 1 12 5v13a4 4 0 1 1-7.967-.518" />
                <SvgCircle cx={16} cy={13} r={0.5} fill="currentColor" />
                <SvgCircle cx={18} cy={3} r={0.5} fill="currentColor" />
                <SvgCircle cx={20} cy={21} r={0.5} fill="currentColor" />
                <SvgCircle cx={20} cy={8} r={0.5} fill="currentColor" />
        </Svg>
        )
    if variant == "mini":
        size = 20
    if variant == "micro":
        size = 16
    if variant not in ("outline", "mini", "micro"):
        raise ValueError(
            f"BrainCircuit has no {variant!r} variant; available: outline, solid, mini, micro"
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
                <SvgPath d="M12 13h4" />
                <SvgPath d="M12 18h6a2 2 0 0 1 2 2v1" />
                <SvgPath d="M12 8h8" />
                <SvgPath d="M12 9a4.17 4.17 0 0 1-3 4" />
                <SvgPath d="M16 8V5a2 2 0 0 1 2-2" />
                <SvgPath d="M6 18a4 4 0 0 1-2-7.465" />
                <SvgPath d="M6.004 5.125a4 4 0 0 0-2.526 5.77" />
                <SvgPath d="M6.294 6.294A3 3 0 1 1 12 5v13a4 4 0 1 1-7.967-.518" />
                <SvgCircle cx={16} cy={13} r={0.5} fill="currentColor" />
                <SvgCircle cx={18} cy={3} r={0.5} fill="currentColor" />
                <SvgCircle cx={20} cy={21} r={0.5} fill="currentColor" />
                <SvgCircle cx={20} cy={8} r={0.5} fill="currentColor" />
    </Svg>
    )


def BrainCog(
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
                <SvgPath d="m10.852 14.772-.383.923" />
                <SvgPath d="m10.852 9.228-.383-.923" />
                <SvgPath d="m13.148 14.772.382.924" />
                <SvgPath d="m13.53 8.305-.382.923" />
                <SvgPath d="m14.772 10.852.923-.383" />
                <SvgPath d="m14.772 13.148.923.383" />
                <SvgPath d="M17.997 5.125a4 4 0 0 1 2.526 5.77" />
                <SvgPath d="M18 18a4 4 0 0 0 2-7.464" />
                <SvgPath d="M4.033 17.483A4 4 0 0 0 11.46 20c.184-.31.896-.31 1.076 0a4 4 0 0 0 7.43-2.517" />
                <SvgPath d="M6 18a4 4 0 0 1-2-7.464" />
                <SvgPath d="M6.002 5.125a4 4 0 0 0-2.525 5.77" />
                <SvgPath d="M6.293 6.294a3 3 0 0 1-.287-1.098l-.004-.07a3 3 0 0 1 5.968-.543c.05.02.057.01.059 0a3 3 0 0 1 5.968.542l-.004.071a3 3 0 0 1-.287 1.098" />
                <SvgPath d="m9.228 10.852-.923-.383" />
                <SvgPath d="m9.228 13.148-.923.383" />
                <SvgCircle cx={12} cy={12} r={3} />
        </Svg>
        )
    if variant == "mini":
        size = 20
    if variant == "micro":
        size = 16
    if variant not in ("outline", "mini", "micro"):
        raise ValueError(
            f"BrainCog has no {variant!r} variant; available: outline, solid, mini, micro"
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
                <SvgPath d="m10.852 14.772-.383.923" />
                <SvgPath d="m10.852 9.228-.383-.923" />
                <SvgPath d="m13.148 14.772.382.924" />
                <SvgPath d="m13.53 8.305-.382.923" />
                <SvgPath d="m14.772 10.852.923-.383" />
                <SvgPath d="m14.772 13.148.923.383" />
                <SvgPath d="M17.997 5.125a4 4 0 0 1 2.526 5.77" />
                <SvgPath d="M18 18a4 4 0 0 0 2-7.464" />
                <SvgPath d="M4.033 17.483A4 4 0 0 0 11.46 20c.184-.31.896-.31 1.076 0a4 4 0 0 0 7.43-2.517" />
                <SvgPath d="M6 18a4 4 0 0 1-2-7.464" />
                <SvgPath d="M6.002 5.125a4 4 0 0 0-2.525 5.77" />
                <SvgPath d="M6.293 6.294a3 3 0 0 1-.287-1.098l-.004-.07a3 3 0 0 1 5.968-.543c.05.02.057.01.059 0a3 3 0 0 1 5.968.542l-.004.071a3 3 0 0 1-.287 1.098" />
                <SvgPath d="m9.228 10.852-.923-.383" />
                <SvgPath d="m9.228 13.148-.923.383" />
                <SvgCircle cx={12} cy={12} r={3} />
    </Svg>
    )


def BrainOff(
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
                <SvgPath d="M12 18v-6" />
                <SvgPath d="M12 5v1.344" />
                <SvgPath d="M17.707 6.293A3 3 0 1 0 12 5a3 3 0 0 0-4.124-2.781" />
                <SvgPath d="M17.997 5.125a4 4 0 0 1 2.526 5.77" />
                <SvgPath d="M19.644 19.644A4 4 0 0 1 12 18a4 4 0 1 1-7.967-.517" />
                <SvgPath d="m2 2 20 20" />
                <SvgPath d="M20 10.536a4 4 0 0 1 1.533 5.34" />
                <SvgPath d="M3.477 10.895a4 4 0 0 1 1.876-5.542" />
                <SvgPath d="M6 18a4 4 0 0 1-2-7.464" />
                <SvgPath d="M9 13a4.17 4.17 0 0 0 2.166-1.5 4 4 0 0 0 .138-.196" />
        </Svg>
        )
    if variant == "mini":
        size = 20
    if variant == "micro":
        size = 16
    if variant not in ("outline", "mini", "micro"):
        raise ValueError(
            f"BrainOff has no {variant!r} variant; available: outline, solid, mini, micro"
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
                <SvgPath d="M12 18v-6" />
                <SvgPath d="M12 5v1.344" />
                <SvgPath d="M17.707 6.293A3 3 0 1 0 12 5a3 3 0 0 0-4.124-2.781" />
                <SvgPath d="M17.997 5.125a4 4 0 0 1 2.526 5.77" />
                <SvgPath d="M19.644 19.644A4 4 0 0 1 12 18a4 4 0 1 1-7.967-.517" />
                <SvgPath d="m2 2 20 20" />
                <SvgPath d="M20 10.536a4 4 0 0 1 1.533 5.34" />
                <SvgPath d="M3.477 10.895a4 4 0 0 1 1.876-5.542" />
                <SvgPath d="M6 18a4 4 0 0 1-2-7.464" />
                <SvgPath d="M9 13a4.17 4.17 0 0 0 2.166-1.5 4 4 0 0 0 .138-.196" />
    </Svg>
    )
