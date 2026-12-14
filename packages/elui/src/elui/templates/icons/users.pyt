from __future__ import annotations

from typing import Any

from ruo import Element
from ruo.svg import Svg, SvgCircle, SvgPath

__all__ = ["Users", "Users2", "UsersCollaboration", "UsersRound", "UsersRoundCollaboration"]


def Users(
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
                <SvgPath d="M16 21v-2a4 4 0 0 0-4-4H6a4 4 0 0 0-4 4v2" />
                <SvgPath d="M16 3.128a4 4 0 0 1 0 7.744" />
                <SvgPath d="M22 21v-2a4 4 0 0 0-3-3.87" />
                <SvgCircle cx={9} cy={7} r={4} />
        </Svg>
        )
    if variant == "mini":
        size = 20
    if variant == "micro":
        size = 16
    if variant not in ("outline", "mini", "micro"):
        raise ValueError(
            f"Users has no {variant!r} variant; available: outline, solid, mini, micro"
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
                <SvgPath d="M16 21v-2a4 4 0 0 0-4-4H6a4 4 0 0 0-4 4v2" />
                <SvgPath d="M16 3.128a4 4 0 0 1 0 7.744" />
                <SvgPath d="M22 21v-2a4 4 0 0 0-3-3.87" />
                <SvgCircle cx={9} cy={7} r={4} />
    </Svg>
    )


def Users2(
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
                <SvgPath d="M18 21a8 8 0 0 0-16 0" />
                <SvgCircle cx={10} cy={8} r={5} />
                <SvgPath d="M22 20c0-3.37-2-6.5-4-8a5 5 0 0 0-.45-8.3" />
        </Svg>
        )
    if variant == "mini":
        size = 20
    if variant == "micro":
        size = 16
    if variant not in ("outline", "mini", "micro"):
        raise ValueError(
            f"Users2 has no {variant!r} variant; available: outline, solid, mini, micro"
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
                <SvgPath d="M18 21a8 8 0 0 0-16 0" />
                <SvgCircle cx={10} cy={8} r={5} />
                <SvgPath d="M22 20c0-3.37-2-6.5-4-8a5 5 0 0 0-.45-8.3" />
    </Svg>
    )


def UsersCollaboration(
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
                <SvgPath d="M12.925 3.047a9 9 0 0 1 7.616 6.11" />
                <SvgPath d="M13 22a2 2 0 0 1 2-2h4a2 2 0 0 1 2 2" />
                <SvgPath d="M3 12a2 2 0 0 1 2-2h4a2 2 0 0 1 2 2" />
                <SvgPath d="M3.889 15.9a9 9 0 0 0 5.247 4.632" />
                <SvgCircle cx={17} cy={14} r={2} />
                <SvgCircle cx={7} cy={4} r={2} />
        </Svg>
        )
    if variant == "mini":
        size = 20
    if variant == "micro":
        size = 16
    if variant not in ("outline", "mini", "micro"):
        raise ValueError(
            f"UsersCollaboration has no {variant!r} variant; available: outline, solid, mini, micro"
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
                <SvgPath d="M12.925 3.047a9 9 0 0 1 7.616 6.11" />
                <SvgPath d="M13 22a2 2 0 0 1 2-2h4a2 2 0 0 1 2 2" />
                <SvgPath d="M3 12a2 2 0 0 1 2-2h4a2 2 0 0 1 2 2" />
                <SvgPath d="M3.889 15.9a9 9 0 0 0 5.247 4.632" />
                <SvgCircle cx={17} cy={14} r={2} />
                <SvgCircle cx={7} cy={4} r={2} />
    </Svg>
    )


def UsersRound(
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
                <SvgPath d="M18 21a8 8 0 0 0-16 0" />
                <SvgCircle cx={10} cy={8} r={5} />
                <SvgPath d="M22 20c0-3.37-2-6.5-4-8a5 5 0 0 0-.45-8.3" />
        </Svg>
        )
    if variant == "mini":
        size = 20
    if variant == "micro":
        size = 16
    if variant not in ("outline", "mini", "micro"):
        raise ValueError(
            f"UsersRound has no {variant!r} variant; available: outline, solid, mini, micro"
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
                <SvgPath d="M18 21a8 8 0 0 0-16 0" />
                <SvgCircle cx={10} cy={8} r={5} />
                <SvgPath d="M22 20c0-3.37-2-6.5-4-8a5 5 0 0 0-.45-8.3" />
    </Svg>
    )


def UsersRoundCollaboration(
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
                <SvgPath d="M20.453 8.911a9 9 0 0 0-6.696-5.738" />
                <SvgPath d="M21 22a4 4 0 0 0-8 0" />
                <SvgPath d="M3 12a4 4 0 0 1 7.963-.543" />
                <SvgPath d="M3.889 15.9a9 9 0 0 0 5.247 4.632" />
                <SvgCircle cx={17} cy={15} r={3} />
                <SvgCircle cx={7} cy={5} r={3} />
        </Svg>
        )
    if variant == "mini":
        size = 20
    if variant == "micro":
        size = 16
    if variant not in ("outline", "mini", "micro"):
        raise ValueError(
            f"UsersRoundCollaboration has no {variant!r} variant; available: outline, solid, mini, micro"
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
                <SvgPath d="M20.453 8.911a9 9 0 0 0-6.696-5.738" />
                <SvgPath d="M21 22a4 4 0 0 0-8 0" />
                <SvgPath d="M3 12a4 4 0 0 1 7.963-.543" />
                <SvgPath d="M3.889 15.9a9 9 0 0 0 5.247 4.632" />
                <SvgCircle cx={17} cy={15} r={3} />
                <SvgCircle cx={7} cy={5} r={3} />
    </Svg>
    )
