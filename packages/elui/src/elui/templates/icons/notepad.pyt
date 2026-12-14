from __future__ import annotations

from typing import Any

from ruo import Element
from ruo.svg import Svg, SvgPath, SvgRect

__all__ = ["NotepadText", "NotepadTextDashed"]


def NotepadText(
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
                <SvgPath d="M8 2v4" />
                <SvgPath d="M12 2v4" />
                <SvgPath d="M16 2v4" />
                <SvgRect width={16} height={18} x={4} y={4} rx={2} />
                <SvgPath d="M8 10h6" />
                <SvgPath d="M8 14h8" />
                <SvgPath d="M8 18h5" />
        </Svg>
        )
    if variant == "mini":
        size = 20
    if variant == "micro":
        size = 16
    if variant not in ("outline", "mini", "micro"):
        raise ValueError(
            f"NotepadText has no {variant!r} variant; available: outline, solid, mini, micro"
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
                <SvgPath d="M8 2v4" />
                <SvgPath d="M12 2v4" />
                <SvgPath d="M16 2v4" />
                <SvgRect width={16} height={18} x={4} y={4} rx={2} />
                <SvgPath d="M8 10h6" />
                <SvgPath d="M8 14h8" />
                <SvgPath d="M8 18h5" />
    </Svg>
    )


def NotepadTextDashed(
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
                <SvgPath d="M8 2v4" />
                <SvgPath d="M12 2v4" />
                <SvgPath d="M16 2v4" />
                <SvgPath d="M16 4h2a2 2 0 0 1 2 2v2" />
                <SvgPath d="M20 12v2" />
                <SvgPath d="M20 18v2a2 2 0 0 1-2 2h-1" />
                <SvgPath d="M13 22h-2" />
                <SvgPath d="M7 22H6a2 2 0 0 1-2-2v-2" />
                <SvgPath d="M4 14v-2" />
                <SvgPath d="M4 8V6a2 2 0 0 1 2-2h2" />
                <SvgPath d="M8 10h6" />
                <SvgPath d="M8 14h8" />
                <SvgPath d="M8 18h5" />
        </Svg>
        )
    if variant == "mini":
        size = 20
    if variant == "micro":
        size = 16
    if variant not in ("outline", "mini", "micro"):
        raise ValueError(
            f"NotepadTextDashed has no {variant!r} variant; available: outline, solid, mini, micro"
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
                <SvgPath d="M8 2v4" />
                <SvgPath d="M12 2v4" />
                <SvgPath d="M16 2v4" />
                <SvgPath d="M16 4h2a2 2 0 0 1 2 2v2" />
                <SvgPath d="M20 12v2" />
                <SvgPath d="M20 18v2a2 2 0 0 1-2 2h-1" />
                <SvgPath d="M13 22h-2" />
                <SvgPath d="M7 22H6a2 2 0 0 1-2-2v-2" />
                <SvgPath d="M4 14v-2" />
                <SvgPath d="M4 8V6a2 2 0 0 1 2-2h2" />
                <SvgPath d="M8 10h6" />
                <SvgPath d="M8 14h8" />
                <SvgPath d="M8 18h5" />
    </Svg>
    )
