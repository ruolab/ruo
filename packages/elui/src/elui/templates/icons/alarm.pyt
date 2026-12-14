from __future__ import annotations

from typing import Any

from ruo import Element
from ruo.svg import Svg, SvgCircle, SvgPath

__all__ = ["AlarmCheck", "AlarmClock", "AlarmClockCheck", "AlarmClockMinus", "AlarmClockOff", "AlarmClockPlus", "AlarmMinus", "AlarmPlus", "AlarmSmoke"]


def AlarmCheck(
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
                <SvgCircle cx={12} cy={13} r={8} />
                <SvgPath d="M5 3 2 6" />
                <SvgPath d="m22 6-3-3" />
                <SvgPath d="M6.38 18.7 4 21" />
                <SvgPath d="M17.64 18.67 20 21" />
                <SvgPath d="m9 13 2 2 4-4" />
        </Svg>
        )
    if variant == "mini":
        size = 20
    if variant == "micro":
        size = 16
    if variant not in ("outline", "mini", "micro"):
        raise ValueError(
            f"AlarmCheck has no {variant!r} variant; available: outline, solid, mini, micro"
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
                <SvgCircle cx={12} cy={13} r={8} />
                <SvgPath d="M5 3 2 6" />
                <SvgPath d="m22 6-3-3" />
                <SvgPath d="M6.38 18.7 4 21" />
                <SvgPath d="M17.64 18.67 20 21" />
                <SvgPath d="m9 13 2 2 4-4" />
    </Svg>
    )


def AlarmClock(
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
                <SvgCircle cx={12} cy={13} r={8} />
                <SvgPath d="M12 9v4l2 2" />
                <SvgPath d="M5 3 2 6" />
                <SvgPath d="m22 6-3-3" />
                <SvgPath d="M6.38 18.7 4 21" />
                <SvgPath d="M17.64 18.67 20 21" />
        </Svg>
        )
    if variant == "mini":
        size = 20
    if variant == "micro":
        size = 16
    if variant not in ("outline", "mini", "micro"):
        raise ValueError(
            f"AlarmClock has no {variant!r} variant; available: outline, solid, mini, micro"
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
                <SvgCircle cx={12} cy={13} r={8} />
                <SvgPath d="M12 9v4l2 2" />
                <SvgPath d="M5 3 2 6" />
                <SvgPath d="m22 6-3-3" />
                <SvgPath d="M6.38 18.7 4 21" />
                <SvgPath d="M17.64 18.67 20 21" />
    </Svg>
    )


def AlarmClockCheck(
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
                <SvgCircle cx={12} cy={13} r={8} />
                <SvgPath d="M5 3 2 6" />
                <SvgPath d="m22 6-3-3" />
                <SvgPath d="M6.38 18.7 4 21" />
                <SvgPath d="M17.64 18.67 20 21" />
                <SvgPath d="m9 13 2 2 4-4" />
        </Svg>
        )
    if variant == "mini":
        size = 20
    if variant == "micro":
        size = 16
    if variant not in ("outline", "mini", "micro"):
        raise ValueError(
            f"AlarmClockCheck has no {variant!r} variant; available: outline, solid, mini, micro"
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
                <SvgCircle cx={12} cy={13} r={8} />
                <SvgPath d="M5 3 2 6" />
                <SvgPath d="m22 6-3-3" />
                <SvgPath d="M6.38 18.7 4 21" />
                <SvgPath d="M17.64 18.67 20 21" />
                <SvgPath d="m9 13 2 2 4-4" />
    </Svg>
    )


def AlarmClockMinus(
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
                <SvgCircle cx={12} cy={13} r={8} />
                <SvgPath d="M5 3 2 6" />
                <SvgPath d="m22 6-3-3" />
                <SvgPath d="M6.38 18.7 4 21" />
                <SvgPath d="M17.64 18.67 20 21" />
                <SvgPath d="M9 13h6" />
        </Svg>
        )
    if variant == "mini":
        size = 20
    if variant == "micro":
        size = 16
    if variant not in ("outline", "mini", "micro"):
        raise ValueError(
            f"AlarmClockMinus has no {variant!r} variant; available: outline, solid, mini, micro"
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
                <SvgCircle cx={12} cy={13} r={8} />
                <SvgPath d="M5 3 2 6" />
                <SvgPath d="m22 6-3-3" />
                <SvgPath d="M6.38 18.7 4 21" />
                <SvgPath d="M17.64 18.67 20 21" />
                <SvgPath d="M9 13h6" />
    </Svg>
    )


def AlarmClockOff(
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
                <SvgPath d="M6.87 6.87a8 8 0 1 0 11.26 11.26" />
                <SvgPath d="M19.9 14.25a8 8 0 0 0-9.15-9.15" />
                <SvgPath d="m22 6-3-3" />
                <SvgPath d="M6.26 18.67 4 21" />
                <SvgPath d="m2 2 20 20" />
                <SvgPath d="M4 4 2 6" />
        </Svg>
        )
    if variant == "mini":
        size = 20
    if variant == "micro":
        size = 16
    if variant not in ("outline", "mini", "micro"):
        raise ValueError(
            f"AlarmClockOff has no {variant!r} variant; available: outline, solid, mini, micro"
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
                <SvgPath d="M6.87 6.87a8 8 0 1 0 11.26 11.26" />
                <SvgPath d="M19.9 14.25a8 8 0 0 0-9.15-9.15" />
                <SvgPath d="m22 6-3-3" />
                <SvgPath d="M6.26 18.67 4 21" />
                <SvgPath d="m2 2 20 20" />
                <SvgPath d="M4 4 2 6" />
    </Svg>
    )


def AlarmClockPlus(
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
                <SvgCircle cx={12} cy={13} r={8} />
                <SvgPath d="M5 3 2 6" />
                <SvgPath d="m22 6-3-3" />
                <SvgPath d="M6.38 18.7 4 21" />
                <SvgPath d="M17.64 18.67 20 21" />
                <SvgPath d="M12 10v6" />
                <SvgPath d="M9 13h6" />
        </Svg>
        )
    if variant == "mini":
        size = 20
    if variant == "micro":
        size = 16
    if variant not in ("outline", "mini", "micro"):
        raise ValueError(
            f"AlarmClockPlus has no {variant!r} variant; available: outline, solid, mini, micro"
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
                <SvgCircle cx={12} cy={13} r={8} />
                <SvgPath d="M5 3 2 6" />
                <SvgPath d="m22 6-3-3" />
                <SvgPath d="M6.38 18.7 4 21" />
                <SvgPath d="M17.64 18.67 20 21" />
                <SvgPath d="M12 10v6" />
                <SvgPath d="M9 13h6" />
    </Svg>
    )


def AlarmMinus(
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
                <SvgCircle cx={12} cy={13} r={8} />
                <SvgPath d="M5 3 2 6" />
                <SvgPath d="m22 6-3-3" />
                <SvgPath d="M6.38 18.7 4 21" />
                <SvgPath d="M17.64 18.67 20 21" />
                <SvgPath d="M9 13h6" />
        </Svg>
        )
    if variant == "mini":
        size = 20
    if variant == "micro":
        size = 16
    if variant not in ("outline", "mini", "micro"):
        raise ValueError(
            f"AlarmMinus has no {variant!r} variant; available: outline, solid, mini, micro"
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
                <SvgCircle cx={12} cy={13} r={8} />
                <SvgPath d="M5 3 2 6" />
                <SvgPath d="m22 6-3-3" />
                <SvgPath d="M6.38 18.7 4 21" />
                <SvgPath d="M17.64 18.67 20 21" />
                <SvgPath d="M9 13h6" />
    </Svg>
    )


def AlarmPlus(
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
                <SvgCircle cx={12} cy={13} r={8} />
                <SvgPath d="M5 3 2 6" />
                <SvgPath d="m22 6-3-3" />
                <SvgPath d="M6.38 18.7 4 21" />
                <SvgPath d="M17.64 18.67 20 21" />
                <SvgPath d="M12 10v6" />
                <SvgPath d="M9 13h6" />
        </Svg>
        )
    if variant == "mini":
        size = 20
    if variant == "micro":
        size = 16
    if variant not in ("outline", "mini", "micro"):
        raise ValueError(
            f"AlarmPlus has no {variant!r} variant; available: outline, solid, mini, micro"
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
                <SvgCircle cx={12} cy={13} r={8} />
                <SvgPath d="M5 3 2 6" />
                <SvgPath d="m22 6-3-3" />
                <SvgPath d="M6.38 18.7 4 21" />
                <SvgPath d="M17.64 18.67 20 21" />
                <SvgPath d="M12 10v6" />
                <SvgPath d="M9 13h6" />
    </Svg>
    )


def AlarmSmoke(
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
                <SvgPath d="M11 21c0-2.5 2-2.5 2-5" />
                <SvgPath d="M16 21c0-2.5 2-2.5 2-5" />
                <SvgPath d="m19 8-.8 3a1.25 1.25 0 0 1-1.2 1H7a1.25 1.25 0 0 1-1.2-1L5 8" />
                <SvgPath d="M21 3a1 1 0 0 1 1 1v2a2 2 0 0 1-2 2H4a2 2 0 0 1-2-2V4a1 1 0 0 1 1-1z" />
                <SvgPath d="M6 21c0-2.5 2-2.5 2-5" />
        </Svg>
        )
    if variant == "mini":
        size = 20
    if variant == "micro":
        size = 16
    if variant not in ("outline", "mini", "micro"):
        raise ValueError(
            f"AlarmSmoke has no {variant!r} variant; available: outline, solid, mini, micro"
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
                <SvgPath d="M11 21c0-2.5 2-2.5 2-5" />
                <SvgPath d="M16 21c0-2.5 2-2.5 2-5" />
                <SvgPath d="m19 8-.8 3a1.25 1.25 0 0 1-1.2 1H7a1.25 1.25 0 0 1-1.2-1L5 8" />
                <SvgPath d="M21 3a1 1 0 0 1 1 1v2a2 2 0 0 1-2 2H4a2 2 0 0 1-2-2V4a1 1 0 0 1 1-1z" />
                <SvgPath d="M6 21c0-2.5 2-2.5 2-5" />
    </Svg>
    )
