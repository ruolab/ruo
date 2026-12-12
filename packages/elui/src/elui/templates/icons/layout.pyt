from __future__ import annotations

from typing import Any

from ruo import Element
from ruo.svg import Svg, SvgCircle, SvgPath, SvgRect

__all__ = ["Layout", "LayoutArrowDown", "LayoutArrowRight", "LayoutDashboard", "LayoutFreeform", "LayoutGrid", "LayoutGridCircles", "LayoutGridPlus", "LayoutList", "LayoutPanelLeft", "LayoutPanelTop", "LayoutTemplate"]


def Layout(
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
                <SvgRect width={18} height={18} x={3} y={3} rx={2} />
                <SvgPath d="M3 9h18" />
                <SvgPath d="M9 21V9" />
        </Svg>
        )
    if variant == "mini":
        size = 20
    if variant == "micro":
        size = 16
    if variant not in ("outline", "mini", "micro"):
        raise ValueError(
            f"Layout has no {variant!r} variant; available: outline, solid, mini, micro"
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
                <SvgPath d="M3 9h18" />
                <SvgPath d="M9 21V9" />
    </Svg>
    )


def LayoutArrowDown(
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
                <SvgRect width={7} height={7} x={3} y={3} rx={1} />
                <SvgRect width={7} height={7} x={3} y={14} rx={1} />
                <SvgPath d="M18 3v18" />
                <SvgPath d="m21 18-3 3-3-3" />
        </Svg>
        )
    if variant == "mini":
        size = 20
    if variant == "micro":
        size = 16
    if variant not in ("outline", "mini", "micro"):
        raise ValueError(
            f"LayoutArrowDown has no {variant!r} variant; available: outline, solid, mini, micro"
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
                <SvgRect width={7} height={7} x={3} y={3} rx={1} />
                <SvgRect width={7} height={7} x={3} y={14} rx={1} />
                <SvgPath d="M18 3v18" />
                <SvgPath d="m21 18-3 3-3-3" />
    </Svg>
    )


def LayoutArrowRight(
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
                <SvgRect width={7} height={7} x={3} y={3} rx={1} />
                <SvgRect width={7} height={7} x={14} y={3} rx={1} />
                <SvgPath d="M3 18h18" />
                <SvgPath d="m18 21 3-3-3-3" />
        </Svg>
        )
    if variant == "mini":
        size = 20
    if variant == "micro":
        size = 16
    if variant not in ("outline", "mini", "micro"):
        raise ValueError(
            f"LayoutArrowRight has no {variant!r} variant; available: outline, solid, mini, micro"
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
                <SvgRect width={7} height={7} x={3} y={3} rx={1} />
                <SvgRect width={7} height={7} x={14} y={3} rx={1} />
                <SvgPath d="M3 18h18" />
                <SvgPath d="m18 21 3-3-3-3" />
    </Svg>
    )


def LayoutDashboard(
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
                <SvgRect width={7} height={9} x={3} y={3} rx={1} />
                <SvgRect width={7} height={5} x={14} y={3} rx={1} />
                <SvgRect width={7} height={9} x={14} y={12} rx={1} />
                <SvgRect width={7} height={5} x={3} y={16} rx={1} />
        </Svg>
        )
    if variant == "mini":
        size = 20
    if variant == "micro":
        size = 16
    if variant not in ("outline", "mini", "micro"):
        raise ValueError(
            f"LayoutDashboard has no {variant!r} variant; available: outline, solid, mini, micro"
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
                <SvgRect width={7} height={9} x={3} y={3} rx={1} />
                <SvgRect width={7} height={5} x={14} y={3} rx={1} />
                <SvgRect width={7} height={9} x={14} y={12} rx={1} />
                <SvgRect width={7} height={5} x={3} y={16} rx={1} />
    </Svg>
    )


def LayoutFreeform(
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
                <SvgRect width={7} height={7} x={3} y={3} rx={1} />
                <SvgRect width={7} height={7} x={14} y={4} rx={1} />
                <SvgRect width={7} height={7} x={4} y={14} rx={1} />
        </Svg>
        )
    if variant == "mini":
        size = 20
    if variant == "micro":
        size = 16
    if variant not in ("outline", "mini", "micro"):
        raise ValueError(
            f"LayoutFreeform has no {variant!r} variant; available: outline, solid, mini, micro"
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
                <SvgRect width={7} height={7} x={3} y={3} rx={1} />
                <SvgRect width={7} height={7} x={14} y={4} rx={1} />
                <SvgRect width={7} height={7} x={4} y={14} rx={1} />
    </Svg>
    )


def LayoutGrid(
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
                <SvgRect width={7} height={7} x={3} y={3} rx={1} />
                <SvgRect width={7} height={7} x={14} y={3} rx={1} />
                <SvgRect width={7} height={7} x={14} y={14} rx={1} />
                <SvgRect width={7} height={7} x={3} y={14} rx={1} />
        </Svg>
        )
    if variant == "mini":
        size = 20
    if variant == "micro":
        size = 16
    if variant not in ("outline", "mini", "micro"):
        raise ValueError(
            f"LayoutGrid has no {variant!r} variant; available: outline, solid, mini, micro"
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
                <SvgRect width={7} height={7} x={3} y={3} rx={1} />
                <SvgRect width={7} height={7} x={14} y={3} rx={1} />
                <SvgRect width={7} height={7} x={14} y={14} rx={1} />
                <SvgRect width={7} height={7} x={3} y={14} rx={1} />
    </Svg>
    )


def LayoutGridCircles(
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
                <SvgCircle cx={17.5} cy={17.5} r={3.5} />
                <SvgCircle cx={17.5} cy={6.5} r={3.5} />
                <SvgCircle cx={6.5} cy={17.5} r={3.5} />
                <SvgCircle cx={6.5} cy={6.5} r={3.5} />
        </Svg>
        )
    if variant == "mini":
        size = 20
    if variant == "micro":
        size = 16
    if variant not in ("outline", "mini", "micro"):
        raise ValueError(
            f"LayoutGridCircles has no {variant!r} variant; available: outline, solid, mini, micro"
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
                <SvgCircle cx={17.5} cy={17.5} r={3.5} />
                <SvgCircle cx={17.5} cy={6.5} r={3.5} />
                <SvgCircle cx={6.5} cy={17.5} r={3.5} />
                <SvgCircle cx={6.5} cy={6.5} r={3.5} />
    </Svg>
    )


def LayoutGridPlus(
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
                <SvgPath d="M15 18h6" />
                <SvgPath d="M18 15v6" />
                <SvgRect x={14} y={3} width={7} height={7} rx={1} />
                <SvgRect x={3} y={14} width={7} height={7} rx={1} />
                <SvgRect x={3} y={3} width={7} height={7} rx={1} />
        </Svg>
        )
    if variant == "mini":
        size = 20
    if variant == "micro":
        size = 16
    if variant not in ("outline", "mini", "micro"):
        raise ValueError(
            f"LayoutGridPlus has no {variant!r} variant; available: outline, solid, mini, micro"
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
                <SvgPath d="M15 18h6" />
                <SvgPath d="M18 15v6" />
                <SvgRect x={14} y={3} width={7} height={7} rx={1} />
                <SvgRect x={3} y={14} width={7} height={7} rx={1} />
                <SvgRect x={3} y={3} width={7} height={7} rx={1} />
    </Svg>
    )


def LayoutList(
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
                <SvgRect width={7} height={7} x={3} y={3} rx={1} />
                <SvgRect width={7} height={7} x={3} y={14} rx={1} />
                <SvgPath d="M14 4h7" />
                <SvgPath d="M14 9h7" />
                <SvgPath d="M14 15h7" />
                <SvgPath d="M14 20h7" />
        </Svg>
        )
    if variant == "mini":
        size = 20
    if variant == "micro":
        size = 16
    if variant not in ("outline", "mini", "micro"):
        raise ValueError(
            f"LayoutList has no {variant!r} variant; available: outline, solid, mini, micro"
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
                <SvgRect width={7} height={7} x={3} y={3} rx={1} />
                <SvgRect width={7} height={7} x={3} y={14} rx={1} />
                <SvgPath d="M14 4h7" />
                <SvgPath d="M14 9h7" />
                <SvgPath d="M14 15h7" />
                <SvgPath d="M14 20h7" />
    </Svg>
    )


def LayoutPanelLeft(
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
                <SvgRect width={7} height={18} x={3} y={3} rx={1} />
                <SvgRect width={7} height={7} x={14} y={3} rx={1} />
                <SvgRect width={7} height={7} x={14} y={14} rx={1} />
        </Svg>
        )
    if variant == "mini":
        size = 20
    if variant == "micro":
        size = 16
    if variant not in ("outline", "mini", "micro"):
        raise ValueError(
            f"LayoutPanelLeft has no {variant!r} variant; available: outline, solid, mini, micro"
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
                <SvgRect width={7} height={18} x={3} y={3} rx={1} />
                <SvgRect width={7} height={7} x={14} y={3} rx={1} />
                <SvgRect width={7} height={7} x={14} y={14} rx={1} />
    </Svg>
    )


def LayoutPanelTop(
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
                <SvgRect width={18} height={7} x={3} y={3} rx={1} />
                <SvgRect width={7} height={7} x={3} y={14} rx={1} />
                <SvgRect width={7} height={7} x={14} y={14} rx={1} />
        </Svg>
        )
    if variant == "mini":
        size = 20
    if variant == "micro":
        size = 16
    if variant not in ("outline", "mini", "micro"):
        raise ValueError(
            f"LayoutPanelTop has no {variant!r} variant; available: outline, solid, mini, micro"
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
                <SvgRect width={18} height={7} x={3} y={3} rx={1} />
                <SvgRect width={7} height={7} x={3} y={14} rx={1} />
                <SvgRect width={7} height={7} x={14} y={14} rx={1} />
    </Svg>
    )


def LayoutTemplate(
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
                <SvgRect width={18} height={7} x={3} y={3} rx={1} />
                <SvgRect width={9} height={7} x={3} y={14} rx={1} />
                <SvgRect width={5} height={7} x={16} y={14} rx={1} />
        </Svg>
        )
    if variant == "mini":
        size = 20
    if variant == "micro":
        size = 16
    if variant not in ("outline", "mini", "micro"):
        raise ValueError(
            f"LayoutTemplate has no {variant!r} variant; available: outline, solid, mini, micro"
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
                <SvgRect width={18} height={7} x={3} y={3} rx={1} />
                <SvgRect width={9} height={7} x={3} y={14} rx={1} />
                <SvgRect width={5} height={7} x={16} y={14} rx={1} />
    </Svg>
    )
