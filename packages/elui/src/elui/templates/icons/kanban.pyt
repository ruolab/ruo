from __future__ import annotations

from typing import Any

from ruo import Element
from ruo.svg import Svg, SvgPath, SvgRect

__all__ = ["Kanban", "KanbanSquare", "KanbanSquareDashed"]


def Kanban(
    size: int = 24,
    variant: str = "outline",
    color: str | None = None,
    strokeWidth: float = 1.5,
    className: str = "",
    **props: Any,
) -> Element:
    if variant != "outline":
        raise ValueError(
            f"Kanban has no {variant!r} variant; available: outline"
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
            <SvgPath d="M5 3v14" />
            <SvgPath d="M12 3v8" />
            <SvgPath d="M19 3v18" />
    </Svg>
    )


def KanbanSquare(
    size: int = 24,
    variant: str = "outline",
    color: str | None = None,
    strokeWidth: float = 1.5,
    className: str = "",
    **props: Any,
) -> Element:
    if variant != "outline":
        raise ValueError(
            f"KanbanSquare has no {variant!r} variant; available: outline"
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
            <SvgRect width={18} height={18} x={3} y={3} rx={2} />
            <SvgPath d="M8 7v7" />
            <SvgPath d="M12 7v4" />
            <SvgPath d="M16 7v9" />
    </Svg>
    )


def KanbanSquareDashed(
    size: int = 24,
    variant: str = "outline",
    color: str | None = None,
    strokeWidth: float = 1.5,
    className: str = "",
    **props: Any,
) -> Element:
    if variant != "outline":
        raise ValueError(
            f"KanbanSquareDashed has no {variant!r} variant; available: outline"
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
            <SvgPath d="M8 7v7" />
            <SvgPath d="M12 7v4" />
            <SvgPath d="M16 7v9" />
            <SvgPath d="M5 3a2 2 0 0 0-2 2" />
            <SvgPath d="M9 3h1" />
            <SvgPath d="M14 3h1" />
            <SvgPath d="M19 3a2 2 0 0 1 2 2" />
            <SvgPath d="M21 9v1" />
            <SvgPath d="M21 14v1" />
            <SvgPath d="M21 19a2 2 0 0 1-2 2" />
            <SvgPath d="M14 21h1" />
            <SvgPath d="M9 21h1" />
            <SvgPath d="M5 21a2 2 0 0 1-2-2" />
            <SvgPath d="M3 14v1" />
            <SvgPath d="M3 9v1" />
    </Svg>
    )
