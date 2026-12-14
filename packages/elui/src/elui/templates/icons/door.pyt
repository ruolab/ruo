from __future__ import annotations

from typing import Any

from ruo import Element
from ruo.svg import Svg, SvgCircle, SvgPath, SvgRect

__all__ = ["DoorClosed", "DoorClosedCog", "DoorClosedLocked", "DoorClosedPackage", "DoorOpen", "DoorStairwell"]


def DoorClosed(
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
                <SvgPath d="M19 21V5a2 2 0 0 0-2-2H7a2 2 0 0 0-2 2v16" />
                <SvgPath d="M2 21h20" />
                <SvgPath d="M9 12h.01" />
        </Svg>
        )
    if variant == "mini":
        size = 20
    if variant == "micro":
        size = 16
    if variant not in ("outline", "mini", "micro"):
        raise ValueError(
            f"DoorClosed has no {variant!r} variant; available: outline, solid, mini, micro"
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
                <SvgPath d="M19 21V5a2 2 0 0 0-2-2H7a2 2 0 0 0-2 2v16" />
                <SvgPath d="M2 21h20" />
                <SvgPath d="M9 12h.01" />
    </Svg>
    )


def DoorClosedCog(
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
                <SvgPath d="m14.305 19.53.923-.382" />
                <SvgPath d="m15.229 16.852-.924-.383" />
                <SvgPath d="m16.852 15.228-.383-.923" />
                <SvgPath d="m16.852 20.773-.383.924" />
                <SvgPath d="M19 10.35V5a2 2 0 0 0-2-2H7a2 2 0 0 0-2 2v16" />
                <SvgPath d="m19.148 15.228.383-.923" />
                <SvgPath d="m19.53 21.697-.382-.924" />
                <SvgPath d="M2 21h8.58" />
                <SvgPath d="m20.773 16.852.922-.383" />
                <SvgPath d="m20.773 19.148.922.383" />
                <SvgPath d="M9 12h.01" />
                <SvgCircle cx={18} cy={18} r={3} />
        </Svg>
        )
    if variant == "mini":
        size = 20
    if variant == "micro":
        size = 16
    if variant not in ("outline", "mini", "micro"):
        raise ValueError(
            f"DoorClosedCog has no {variant!r} variant; available: outline, solid, mini, micro"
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
                <SvgPath d="m14.305 19.53.923-.382" />
                <SvgPath d="m15.229 16.852-.924-.383" />
                <SvgPath d="m16.852 15.228-.383-.923" />
                <SvgPath d="m16.852 20.773-.383.924" />
                <SvgPath d="M19 10.35V5a2 2 0 0 0-2-2H7a2 2 0 0 0-2 2v16" />
                <SvgPath d="m19.148 15.228.383-.923" />
                <SvgPath d="m19.53 21.697-.382-.924" />
                <SvgPath d="M2 21h8.58" />
                <SvgPath d="m20.773 16.852.922-.383" />
                <SvgPath d="m20.773 19.148.922.383" />
                <SvgPath d="M9 12h.01" />
                <SvgCircle cx={18} cy={18} r={3} />
    </Svg>
    )


def DoorClosedLocked(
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
                <SvgPath d="M19 8V5a2 2 0 0 0-2-2H7a2 2 0 0 0-2 2v16" />
                <SvgPath d="M2 21h8" />
                <SvgPath d="M20 16v-2a2 2 0 0 0-4 0v2" />
                <SvgPath d="M9 12h.01" />
                <SvgRect x={14} y={16} width={8} height={5} rx={1} />
        </Svg>
        )
    if variant == "mini":
        size = 20
    if variant == "micro":
        size = 16
    if variant not in ("outline", "mini", "micro"):
        raise ValueError(
            f"DoorClosedLocked has no {variant!r} variant; available: outline, solid, mini, micro"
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
                <SvgPath d="M19 8V5a2 2 0 0 0-2-2H7a2 2 0 0 0-2 2v16" />
                <SvgPath d="M2 21h8" />
                <SvgPath d="M20 16v-2a2 2 0 0 0-4 0v2" />
                <SvgPath d="M9 12h.01" />
                <SvgRect x={14} y={16} width={8} height={5} rx={1} />
    </Svg>
    )


def DoorClosedPackage(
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
                <SvgPath d="M18 13v3" />
                <SvgPath d="M19 9V5a2 2 0 0 0-2-2H7a2 2 0 0 0-2 2v16" />
                <SvgPath d="M2 21h8" />
                <SvgPath d="M9 12h.01" />
                <SvgRect x={14} y={13} width={8} height={8} rx={1} />
        </Svg>
        )
    if variant == "mini":
        size = 20
    if variant == "micro":
        size = 16
    if variant not in ("outline", "mini", "micro"):
        raise ValueError(
            f"DoorClosedPackage has no {variant!r} variant; available: outline, solid, mini, micro"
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
                <SvgPath d="M18 13v3" />
                <SvgPath d="M19 9V5a2 2 0 0 0-2-2H7a2 2 0 0 0-2 2v16" />
                <SvgPath d="M2 21h8" />
                <SvgPath d="M9 12h.01" />
                <SvgRect x={14} y={13} width={8} height={8} rx={1} />
    </Svg>
    )


def DoorOpen(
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
                <SvgPath d="M10 21H2" />
                <SvgPath d="M10 3H7a2 2 0 0 0-2 2v16" />
                <SvgPath d="M14 12h.01" />
                <SvgPath d="M19 21V5a2 2 0 0 0-1.675-1.974l-6.163-1.013A1 1 0 0 0 10 3v18a1 1 0 0 0 1.124.992z" />
                <SvgPath d="M22 21h-3" />
        </Svg>
        )
    if variant == "mini":
        size = 20
    if variant == "micro":
        size = 16
    if variant not in ("outline", "mini", "micro"):
        raise ValueError(
            f"DoorOpen has no {variant!r} variant; available: outline, solid, mini, micro"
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
                <SvgPath d="M10 21H2" />
                <SvgPath d="M10 3H7a2 2 0 0 0-2 2v16" />
                <SvgPath d="M14 12h.01" />
                <SvgPath d="M19 21V5a2 2 0 0 0-1.675-1.974l-6.163-1.013A1 1 0 0 0 10 3v18a1 1 0 0 0 1.124.992z" />
                <SvgPath d="M22 21h-3" />
    </Svg>
    )


def DoorStairwell(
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
                <SvgPath d="M12 17v-3a1 1 0 0 1 1-1h6" />
                <SvgPath d="M19 17h-9a1 1 0 0 0-1 1v3" />
                <SvgPath d="M19 21V5a2 2 0 0 0-2-2H7a2 2 0 0 0-2 2v16" />
                <SvgPath d="M19 9h-3a1 1 0 0 0-1 1v3" />
                <SvgPath d="M22 21H2" />
        </Svg>
        )
    if variant == "mini":
        size = 20
    if variant == "micro":
        size = 16
    if variant not in ("outline", "mini", "micro"):
        raise ValueError(
            f"DoorStairwell has no {variant!r} variant; available: outline, solid, mini, micro"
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
                <SvgPath d="M12 17v-3a1 1 0 0 1 1-1h6" />
                <SvgPath d="M19 17h-9a1 1 0 0 0-1 1v3" />
                <SvgPath d="M19 21V5a2 2 0 0 0-2-2H7a2 2 0 0 0-2 2v16" />
                <SvgPath d="M19 9h-3a1 1 0 0 0-1 1v3" />
                <SvgPath d="M22 21H2" />
    </Svg>
    )
