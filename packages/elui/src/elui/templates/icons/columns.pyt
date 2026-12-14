from __future__ import annotations

from typing import Any

from ruo import Element
from ruo.svg import Svg, SvgCircle, SvgPath, SvgRect

__all__ = ["Columns", "Columns2", "Columns2PlusLeft", "Columns2PlusRight", "Columns3", "Columns3Cog", "Columns4", "ColumnsSettings"]


def Columns(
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
                <SvgPath d="M12 3v18" />
        </Svg>
        )
    if variant == "mini":
        size = 20
    if variant == "micro":
        size = 16
    if variant not in ("outline", "mini", "micro"):
        raise ValueError(
            f"Columns has no {variant!r} variant; available: outline, solid, mini, micro"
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
                <SvgPath d="M12 3v18" />
    </Svg>
    )


def Columns2(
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
                <SvgPath d="M12 3v18" />
        </Svg>
        )
    if variant == "mini":
        size = 20
    if variant == "micro":
        size = 16
    if variant not in ("outline", "mini", "micro"):
        raise ValueError(
            f"Columns2 has no {variant!r} variant; available: outline, solid, mini, micro"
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
                <SvgPath d="M12 3v18" />
    </Svg>
    )


def Columns2PlusLeft(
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
                <SvgPath d="M12 3v18" />
                <SvgPath d="M3 5.536V5a2 2 0 0 1 2-2h14a2 2 0 0 1 2 2v14a2 2 0 0 1-2 2H5a2 2 0 0 1-2-2v-.535" />
                <SvgPath d="M5 15V9" />
                <SvgPath d="M8 12H2" />
        </Svg>
        )
    if variant == "mini":
        size = 20
    if variant == "micro":
        size = 16
    if variant not in ("outline", "mini", "micro"):
        raise ValueError(
            f"Columns2PlusLeft has no {variant!r} variant; available: outline, solid, mini, micro"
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
                <SvgPath d="M12 3v18" />
                <SvgPath d="M3 5.536V5a2 2 0 0 1 2-2h14a2 2 0 0 1 2 2v14a2 2 0 0 1-2 2H5a2 2 0 0 1-2-2v-.535" />
                <SvgPath d="M5 15V9" />
                <SvgPath d="M8 12H2" />
    </Svg>
    )


def Columns2PlusRight(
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
                <SvgPath d="M12 3v18" />
                <SvgPath d="M16 12h6" />
                <SvgPath d="M19 15V9" />
                <SvgPath d="M21 5.536V5a2 2 0 0 0-2-2H5a2 2 0 0 0-2 2v14a2 2 0 0 0 2 2h14a2 2 0 0 0 2-2v-.535" />
        </Svg>
        )
    if variant == "mini":
        size = 20
    if variant == "micro":
        size = 16
    if variant not in ("outline", "mini", "micro"):
        raise ValueError(
            f"Columns2PlusRight has no {variant!r} variant; available: outline, solid, mini, micro"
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
                <SvgPath d="M12 3v18" />
                <SvgPath d="M16 12h6" />
                <SvgPath d="M19 15V9" />
                <SvgPath d="M21 5.536V5a2 2 0 0 0-2-2H5a2 2 0 0 0-2 2v14a2 2 0 0 0 2 2h14a2 2 0 0 0 2-2v-.535" />
    </Svg>
    )


def Columns3(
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
                <SvgPath d="M9 3v18" />
                <SvgPath d="M15 3v18" />
        </Svg>
        )
    if variant == "mini":
        size = 20
    if variant == "micro":
        size = 16
    if variant not in ("outline", "mini", "micro"):
        raise ValueError(
            f"Columns3 has no {variant!r} variant; available: outline, solid, mini, micro"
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
                <SvgPath d="M9 3v18" />
                <SvgPath d="M15 3v18" />
    </Svg>
    )


def Columns3Cog(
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
                <SvgPath d="M10.6 21H5a2 2 0 0 1-2-2V5a2 2 0 0 1 2-2h14a2 2 0 0 1 2 2v5.6" />
                <SvgPath d="m14.305 19.53.923-.382" />
                <SvgPath d="M15 3v7.6" />
                <SvgPath d="m15.229 16.852-.924-.383" />
                <SvgPath d="m16.852 15.228-.383-.923" />
                <SvgPath d="m16.852 20.772-.383.924" />
                <SvgPath d="m19.148 15.228.383-.923" />
                <SvgPath d="m19.53 21.696-.382-.924" />
                <SvgPath d="m20.773 16.852.922-.383" />
                <SvgPath d="m20.773 19.148.922.383" />
                <SvgPath d="M9 3v18" />
                <SvgCircle cx={18} cy={18} r={3} />
        </Svg>
        )
    if variant == "mini":
        size = 20
    if variant == "micro":
        size = 16
    if variant not in ("outline", "mini", "micro"):
        raise ValueError(
            f"Columns3Cog has no {variant!r} variant; available: outline, solid, mini, micro"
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
                <SvgPath d="M10.6 21H5a2 2 0 0 1-2-2V5a2 2 0 0 1 2-2h14a2 2 0 0 1 2 2v5.6" />
                <SvgPath d="m14.305 19.53.923-.382" />
                <SvgPath d="M15 3v7.6" />
                <SvgPath d="m15.229 16.852-.924-.383" />
                <SvgPath d="m16.852 15.228-.383-.923" />
                <SvgPath d="m16.852 20.772-.383.924" />
                <SvgPath d="m19.148 15.228.383-.923" />
                <SvgPath d="m19.53 21.696-.382-.924" />
                <SvgPath d="m20.773 16.852.922-.383" />
                <SvgPath d="m20.773 19.148.922.383" />
                <SvgPath d="M9 3v18" />
                <SvgCircle cx={18} cy={18} r={3} />
    </Svg>
    )


def Columns4(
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
                <SvgPath d="M7.5 3v18" />
                <SvgPath d="M12 3v18" />
                <SvgPath d="M16.5 3v18" />
        </Svg>
        )
    if variant == "mini":
        size = 20
    if variant == "micro":
        size = 16
    if variant not in ("outline", "mini", "micro"):
        raise ValueError(
            f"Columns4 has no {variant!r} variant; available: outline, solid, mini, micro"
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
                <SvgPath d="M7.5 3v18" />
                <SvgPath d="M12 3v18" />
                <SvgPath d="M16.5 3v18" />
    </Svg>
    )


def ColumnsSettings(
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
                <SvgPath d="M10.6 21H5a2 2 0 0 1-2-2V5a2 2 0 0 1 2-2h14a2 2 0 0 1 2 2v5.6" />
                <SvgPath d="m14.305 19.53.923-.382" />
                <SvgPath d="M15 3v7.6" />
                <SvgPath d="m15.229 16.852-.924-.383" />
                <SvgPath d="m16.852 15.228-.383-.923" />
                <SvgPath d="m16.852 20.772-.383.924" />
                <SvgPath d="m19.148 15.228.383-.923" />
                <SvgPath d="m19.53 21.696-.382-.924" />
                <SvgPath d="m20.773 16.852.922-.383" />
                <SvgPath d="m20.773 19.148.922.383" />
                <SvgPath d="M9 3v18" />
                <SvgCircle cx={18} cy={18} r={3} />
        </Svg>
        )
    if variant == "mini":
        size = 20
    if variant == "micro":
        size = 16
    if variant not in ("outline", "mini", "micro"):
        raise ValueError(
            f"ColumnsSettings has no {variant!r} variant; available: outline, solid, mini, micro"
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
                <SvgPath d="M10.6 21H5a2 2 0 0 1-2-2V5a2 2 0 0 1 2-2h14a2 2 0 0 1 2 2v5.6" />
                <SvgPath d="m14.305 19.53.923-.382" />
                <SvgPath d="M15 3v7.6" />
                <SvgPath d="m15.229 16.852-.924-.383" />
                <SvgPath d="m16.852 15.228-.383-.923" />
                <SvgPath d="m16.852 20.772-.383.924" />
                <SvgPath d="m19.148 15.228.383-.923" />
                <SvgPath d="m19.53 21.696-.382-.924" />
                <SvgPath d="m20.773 16.852.922-.383" />
                <SvgPath d="m20.773 19.148.922.383" />
                <SvgPath d="M9 3v18" />
                <SvgCircle cx={18} cy={18} r={3} />
    </Svg>
    )
