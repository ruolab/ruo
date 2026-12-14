from __future__ import annotations

from typing import Any

from ruo import Element
from ruo.svg import Svg, SvgCircle, SvgPath, SvgRect

__all__ = ["Wifi", "WifiCog", "WifiHigh", "WifiLock", "WifiLow", "WifiOff", "WifiPen", "WifiSync", "WifiZero"]


def Wifi(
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
                <SvgPath d="M12 20h.01" />
                <SvgPath d="M2 8.82a15 15 0 0 1 20 0" />
                <SvgPath d="M5 12.859a10 10 0 0 1 14 0" />
                <SvgPath d="M8.5 16.429a5 5 0 0 1 7 0" />
        </Svg>
        )
    if variant == "mini":
        size = 20
    if variant == "micro":
        size = 16
    if variant not in ("outline", "mini", "micro"):
        raise ValueError(
            f"Wifi has no {variant!r} variant; available: outline, solid, mini, micro"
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
                <SvgPath d="M12 20h.01" />
                <SvgPath d="M2 8.82a15 15 0 0 1 20 0" />
                <SvgPath d="M5 12.859a10 10 0 0 1 14 0" />
                <SvgPath d="M8.5 16.429a5 5 0 0 1 7 0" />
    </Svg>
    )


def WifiCog(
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
                <SvgPath d="m15.228 16.852-.923-.383" />
                <SvgPath d="m16.852 15.228-.383-.923" />
                <SvgPath d="m16.852 20.772-.383.924" />
                <SvgPath d="m19.148 15.228.383-.923" />
                <SvgPath d="m19.53 21.696-.382-.924" />
                <SvgPath d="M2 8.82a15 15 0 0 1 20 0" />
                <SvgPath d="m20.772 16.852.924-.383" />
                <SvgPath d="m20.772 19.148.924.383" />
                <SvgPath d="M5 12.859a10 10 0 0 1 10.18-2.342" />
                <SvgPath d="M8.5 16.429a5 5 0 0 1 1.998-1.2" />
                <SvgCircle cx={18} cy={18} r={3} />
        </Svg>
        )
    if variant == "mini":
        size = 20
    if variant == "micro":
        size = 16
    if variant not in ("outline", "mini", "micro"):
        raise ValueError(
            f"WifiCog has no {variant!r} variant; available: outline, solid, mini, micro"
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
                <SvgPath d="m15.228 16.852-.923-.383" />
                <SvgPath d="m16.852 15.228-.383-.923" />
                <SvgPath d="m16.852 20.772-.383.924" />
                <SvgPath d="m19.148 15.228.383-.923" />
                <SvgPath d="m19.53 21.696-.382-.924" />
                <SvgPath d="M2 8.82a15 15 0 0 1 20 0" />
                <SvgPath d="m20.772 16.852.924-.383" />
                <SvgPath d="m20.772 19.148.924.383" />
                <SvgPath d="M5 12.859a10 10 0 0 1 10.18-2.342" />
                <SvgPath d="M8.5 16.429a5 5 0 0 1 1.998-1.2" />
                <SvgCircle cx={18} cy={18} r={3} />
    </Svg>
    )


def WifiHigh(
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
                <SvgPath d="M12 20h.01" />
                <SvgPath d="M5 12.859a10 10 0 0 1 14 0" />
                <SvgPath d="M8.5 16.429a5 5 0 0 1 7 0" />
        </Svg>
        )
    if variant == "mini":
        size = 20
    if variant == "micro":
        size = 16
    if variant not in ("outline", "mini", "micro"):
        raise ValueError(
            f"WifiHigh has no {variant!r} variant; available: outline, solid, mini, micro"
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
                <SvgPath d="M12 20h.01" />
                <SvgPath d="M5 12.859a10 10 0 0 1 14 0" />
                <SvgPath d="M8.5 16.429a5 5 0 0 1 7 0" />
    </Svg>
    )


def WifiLock(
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
                <SvgPath d="M2 8.82a15 15 0 0 1 20 0" />
                <SvgPath d="M20 16v-2a2 2 0 0 0-4 0v2" />
                <SvgPath d="M5 12.859a10 10 0 0 1 8.436-2.756" />
                <SvgPath d="M8.5 16.429a5 5 0 0 1 1.794-1.13" />
                <SvgRect x={14} y={16} width={8} height={5} rx={1} />
        </Svg>
        )
    if variant == "mini":
        size = 20
    if variant == "micro":
        size = 16
    if variant not in ("outline", "mini", "micro"):
        raise ValueError(
            f"WifiLock has no {variant!r} variant; available: outline, solid, mini, micro"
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
                <SvgPath d="M2 8.82a15 15 0 0 1 20 0" />
                <SvgPath d="M20 16v-2a2 2 0 0 0-4 0v2" />
                <SvgPath d="M5 12.859a10 10 0 0 1 8.436-2.756" />
                <SvgPath d="M8.5 16.429a5 5 0 0 1 1.794-1.13" />
                <SvgRect x={14} y={16} width={8} height={5} rx={1} />
    </Svg>
    )


def WifiLow(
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
                <SvgPath d="M12 20h.01" />
                <SvgPath d="M8.5 16.429a5 5 0 0 1 7 0" />
        </Svg>
        )
    if variant == "mini":
        size = 20
    if variant == "micro":
        size = 16
    if variant not in ("outline", "mini", "micro"):
        raise ValueError(
            f"WifiLow has no {variant!r} variant; available: outline, solid, mini, micro"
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
                <SvgPath d="M12 20h.01" />
                <SvgPath d="M8.5 16.429a5 5 0 0 1 7 0" />
    </Svg>
    )


def WifiOff(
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
                <SvgPath d="M12 20h.01" />
                <SvgPath d="M8.5 16.429a5 5 0 0 1 7 0" />
                <SvgPath d="M5 12.859a10 10 0 0 1 5.17-2.69" />
                <SvgPath d="M19 12.859a10 10 0 0 0-2.007-1.523" />
                <SvgPath d="M2 8.82a15 15 0 0 1 4.177-2.643" />
                <SvgPath d="M22 8.82a15 15 0 0 0-11.288-3.764" />
                <SvgPath d="m2 2 20 20" />
        </Svg>
        )
    if variant == "mini":
        size = 20
    if variant == "micro":
        size = 16
    if variant not in ("outline", "mini", "micro"):
        raise ValueError(
            f"WifiOff has no {variant!r} variant; available: outline, solid, mini, micro"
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
                <SvgPath d="M12 20h.01" />
                <SvgPath d="M8.5 16.429a5 5 0 0 1 7 0" />
                <SvgPath d="M5 12.859a10 10 0 0 1 5.17-2.69" />
                <SvgPath d="M19 12.859a10 10 0 0 0-2.007-1.523" />
                <SvgPath d="M2 8.82a15 15 0 0 1 4.177-2.643" />
                <SvgPath d="M22 8.82a15 15 0 0 0-11.288-3.764" />
                <SvgPath d="m2 2 20 20" />
    </Svg>
    )


def WifiPen(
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
                <SvgPath d="M2 8.82a15 15 0 0 1 20 0" />
                <SvgPath d="M21.378 16.626a1 1 0 0 0-3.004-3.004l-4.01 4.012a2 2 0 0 0-.506.854l-.837 2.87a.5.5 0 0 0 .62.62l2.87-.837a2 2 0 0 0 .854-.506z" />
                <SvgPath d="M5 12.859a10 10 0 0 1 10.5-2.222" />
                <SvgPath d="M8.5 16.429a5 5 0 0 1 3-1.406" />
        </Svg>
        )
    if variant == "mini":
        size = 20
    if variant == "micro":
        size = 16
    if variant not in ("outline", "mini", "micro"):
        raise ValueError(
            f"WifiPen has no {variant!r} variant; available: outline, solid, mini, micro"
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
                <SvgPath d="M2 8.82a15 15 0 0 1 20 0" />
                <SvgPath d="M21.378 16.626a1 1 0 0 0-3.004-3.004l-4.01 4.012a2 2 0 0 0-.506.854l-.837 2.87a.5.5 0 0 0 .62.62l2.87-.837a2 2 0 0 0 .854-.506z" />
                <SvgPath d="M5 12.859a10 10 0 0 1 10.5-2.222" />
                <SvgPath d="M8.5 16.429a5 5 0 0 1 3-1.406" />
    </Svg>
    )


def WifiSync(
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
                <SvgPath d="M11.965 10.105v4L13.5 12.5a5 5 0 0 1 8 1.5" />
                <SvgPath d="M11.965 14.105h4" />
                <SvgPath d="M17.965 18.105h4L20.43 19.71a5 5 0 0 1-8-1.5" />
                <SvgPath d="M2 8.82a15 15 0 0 1 20 0" />
                <SvgPath d="M21.965 22.105v-4" />
                <SvgPath d="M5 12.86a10 10 0 0 1 3-2.032" />
                <SvgPath d="M8.5 16.429h.01" />
        </Svg>
        )
    if variant == "mini":
        size = 20
    if variant == "micro":
        size = 16
    if variant not in ("outline", "mini", "micro"):
        raise ValueError(
            f"WifiSync has no {variant!r} variant; available: outline, solid, mini, micro"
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
                <SvgPath d="M11.965 10.105v4L13.5 12.5a5 5 0 0 1 8 1.5" />
                <SvgPath d="M11.965 14.105h4" />
                <SvgPath d="M17.965 18.105h4L20.43 19.71a5 5 0 0 1-8-1.5" />
                <SvgPath d="M2 8.82a15 15 0 0 1 20 0" />
                <SvgPath d="M21.965 22.105v-4" />
                <SvgPath d="M5 12.86a10 10 0 0 1 3-2.032" />
                <SvgPath d="M8.5 16.429h.01" />
    </Svg>
    )


def WifiZero(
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
                <SvgPath d="M12 20h.01" />
        </Svg>
        )
    if variant == "mini":
        size = 20
    if variant == "micro":
        size = 16
    if variant not in ("outline", "mini", "micro"):
        raise ValueError(
            f"WifiZero has no {variant!r} variant; available: outline, solid, mini, micro"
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
                <SvgPath d="M12 20h.01" />
    </Svg>
    )
