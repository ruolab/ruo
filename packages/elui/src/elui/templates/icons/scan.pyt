from __future__ import annotations

from typing import Any

from ruo import Element
from ruo.svg import Svg, SvgCircle, SvgPath, SvgRect

__all__ = ["Scan", "ScanBarcode", "ScanBox", "ScanEye", "ScanFace", "ScanHeart", "ScanLine", "ScanQrCode", "ScanSearch", "ScanSquare", "ScanText"]


def Scan(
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
                <SvgPath d="M3 7V5a2 2 0 0 1 2-2h2" />
                <SvgPath d="M17 3h2a2 2 0 0 1 2 2v2" />
                <SvgPath d="M21 17v2a2 2 0 0 1-2 2h-2" />
                <SvgPath d="M7 21H5a2 2 0 0 1-2-2v-2" />
        </Svg>
        )
    if variant == "mini":
        size = 20
    if variant == "micro":
        size = 16
    if variant not in ("outline", "mini", "micro"):
        raise ValueError(
            f"Scan has no {variant!r} variant; available: outline, solid, mini, micro"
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
                <SvgPath d="M3 7V5a2 2 0 0 1 2-2h2" />
                <SvgPath d="M17 3h2a2 2 0 0 1 2 2v2" />
                <SvgPath d="M21 17v2a2 2 0 0 1-2 2h-2" />
                <SvgPath d="M7 21H5a2 2 0 0 1-2-2v-2" />
    </Svg>
    )


def ScanBarcode(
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
                <SvgPath d="M3 7V5a2 2 0 0 1 2-2h2" />
                <SvgPath d="M17 3h2a2 2 0 0 1 2 2v2" />
                <SvgPath d="M21 17v2a2 2 0 0 1-2 2h-2" />
                <SvgPath d="M7 21H5a2 2 0 0 1-2-2v-2" />
                <SvgPath d="M8 7v10" />
                <SvgPath d="M12 7v10" />
                <SvgPath d="M17 7v10" />
        </Svg>
        )
    if variant == "mini":
        size = 20
    if variant == "micro":
        size = 16
    if variant not in ("outline", "mini", "micro"):
        raise ValueError(
            f"ScanBarcode has no {variant!r} variant; available: outline, solid, mini, micro"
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
                <SvgPath d="M3 7V5a2 2 0 0 1 2-2h2" />
                <SvgPath d="M17 3h2a2 2 0 0 1 2 2v2" />
                <SvgPath d="M21 17v2a2 2 0 0 1-2 2h-2" />
                <SvgPath d="M7 21H5a2 2 0 0 1-2-2v-2" />
                <SvgPath d="M8 7v10" />
                <SvgPath d="M12 7v10" />
                <SvgPath d="M17 7v10" />
    </Svg>
    )


def ScanBox(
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
                <SvgPath d="M12 12v5.5" />
                <SvgPath d="M17 3h2a2 2 0 0 1 2 2v2" />
                <SvgPath d="M21 17v2a2 2 0 0 1-2 2h-2" />
                <SvgPath d="M3 7V5a2 2 0 0 1 2-2h2" />
                <SvgPath d="M7 21H5a2 2 0 0 1-2-2v-2" />
                <SvgPath d="M7.264 9.252 12 12l4.737-2.748" />
                <SvgPath d="M7.995 8.514A2 2 0 0 0 7 10.244v3.516a2 2 0 0 0 .996 1.73l3 1.74a2 2 0 0 0 2.008 0l3-1.74A2 2 0 0 0 17 13.76v-3.517a2 2 0 0 0-.995-1.73l-3-1.742a2 2 0 0 0-1.892-.064z" />
        </Svg>
        )
    if variant == "mini":
        size = 20
    if variant == "micro":
        size = 16
    if variant not in ("outline", "mini", "micro"):
        raise ValueError(
            f"ScanBox has no {variant!r} variant; available: outline, solid, mini, micro"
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
                <SvgPath d="M12 12v5.5" />
                <SvgPath d="M17 3h2a2 2 0 0 1 2 2v2" />
                <SvgPath d="M21 17v2a2 2 0 0 1-2 2h-2" />
                <SvgPath d="M3 7V5a2 2 0 0 1 2-2h2" />
                <SvgPath d="M7 21H5a2 2 0 0 1-2-2v-2" />
                <SvgPath d="M7.264 9.252 12 12l4.737-2.748" />
                <SvgPath d="M7.995 8.514A2 2 0 0 0 7 10.244v3.516a2 2 0 0 0 .996 1.73l3 1.74a2 2 0 0 0 2.008 0l3-1.74A2 2 0 0 0 17 13.76v-3.517a2 2 0 0 0-.995-1.73l-3-1.742a2 2 0 0 0-1.892-.064z" />
    </Svg>
    )


def ScanEye(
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
                <SvgPath d="M3 7V5a2 2 0 0 1 2-2h2" />
                <SvgPath d="M17 3h2a2 2 0 0 1 2 2v2" />
                <SvgPath d="M21 17v2a2 2 0 0 1-2 2h-2" />
                <SvgPath d="M7 21H5a2 2 0 0 1-2-2v-2" />
                <SvgCircle cx={12} cy={12} r={1} />
                <SvgPath d="M18.944 12.33a1 1 0 0 0 0-.66 7.5 7.5 0 0 0-13.888 0 1 1 0 0 0 0 .66 7.5 7.5 0 0 0 13.888 0" />
        </Svg>
        )
    if variant == "mini":
        size = 20
    if variant == "micro":
        size = 16
    if variant not in ("outline", "mini", "micro"):
        raise ValueError(
            f"ScanEye has no {variant!r} variant; available: outline, solid, mini, micro"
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
                <SvgPath d="M3 7V5a2 2 0 0 1 2-2h2" />
                <SvgPath d="M17 3h2a2 2 0 0 1 2 2v2" />
                <SvgPath d="M21 17v2a2 2 0 0 1-2 2h-2" />
                <SvgPath d="M7 21H5a2 2 0 0 1-2-2v-2" />
                <SvgCircle cx={12} cy={12} r={1} />
                <SvgPath d="M18.944 12.33a1 1 0 0 0 0-.66 7.5 7.5 0 0 0-13.888 0 1 1 0 0 0 0 .66 7.5 7.5 0 0 0 13.888 0" />
    </Svg>
    )


def ScanFace(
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
                <SvgPath d="M3 7V5a2 2 0 0 1 2-2h2" />
                <SvgPath d="M17 3h2a2 2 0 0 1 2 2v2" />
                <SvgPath d="M21 17v2a2 2 0 0 1-2 2h-2" />
                <SvgPath d="M7 21H5a2 2 0 0 1-2-2v-2" />
                <SvgPath d="M8 14s1.5 2 4 2 4-2 4-2" />
                <SvgPath d="M9 9h.01" />
                <SvgPath d="M15 9h.01" />
        </Svg>
        )
    if variant == "mini":
        size = 20
    if variant == "micro":
        size = 16
    if variant not in ("outline", "mini", "micro"):
        raise ValueError(
            f"ScanFace has no {variant!r} variant; available: outline, solid, mini, micro"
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
                <SvgPath d="M3 7V5a2 2 0 0 1 2-2h2" />
                <SvgPath d="M17 3h2a2 2 0 0 1 2 2v2" />
                <SvgPath d="M21 17v2a2 2 0 0 1-2 2h-2" />
                <SvgPath d="M7 21H5a2 2 0 0 1-2-2v-2" />
                <SvgPath d="M8 14s1.5 2 4 2 4-2 4-2" />
                <SvgPath d="M9 9h.01" />
                <SvgPath d="M15 9h.01" />
    </Svg>
    )


def ScanHeart(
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
                <SvgPath d="M17 3h2a2 2 0 0 1 2 2v2" />
                <SvgPath d="M21 17v2a2 2 0 0 1-2 2h-2" />
                <SvgPath d="M3 7V5a2 2 0 0 1 2-2h2" />
                <SvgPath d="M7 21H5a2 2 0 0 1-2-2v-2" />
                <SvgPath d="M7.828 13.07A3 3 0 0 1 12 8.764a3 3 0 0 1 4.172 4.306l-3.447 3.62a1 1 0 0 1-1.449 0z" />
        </Svg>
        )
    if variant == "mini":
        size = 20
    if variant == "micro":
        size = 16
    if variant not in ("outline", "mini", "micro"):
        raise ValueError(
            f"ScanHeart has no {variant!r} variant; available: outline, solid, mini, micro"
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
                <SvgPath d="M17 3h2a2 2 0 0 1 2 2v2" />
                <SvgPath d="M21 17v2a2 2 0 0 1-2 2h-2" />
                <SvgPath d="M3 7V5a2 2 0 0 1 2-2h2" />
                <SvgPath d="M7 21H5a2 2 0 0 1-2-2v-2" />
                <SvgPath d="M7.828 13.07A3 3 0 0 1 12 8.764a3 3 0 0 1 4.172 4.306l-3.447 3.62a1 1 0 0 1-1.449 0z" />
    </Svg>
    )


def ScanLine(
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
                <SvgPath d="M3 7V5a2 2 0 0 1 2-2h2" />
                <SvgPath d="M17 3h2a2 2 0 0 1 2 2v2" />
                <SvgPath d="M21 17v2a2 2 0 0 1-2 2h-2" />
                <SvgPath d="M7 21H5a2 2 0 0 1-2-2v-2" />
                <SvgPath d="M7 12h10" />
        </Svg>
        )
    if variant == "mini":
        size = 20
    if variant == "micro":
        size = 16
    if variant not in ("outline", "mini", "micro"):
        raise ValueError(
            f"ScanLine has no {variant!r} variant; available: outline, solid, mini, micro"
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
                <SvgPath d="M3 7V5a2 2 0 0 1 2-2h2" />
                <SvgPath d="M17 3h2a2 2 0 0 1 2 2v2" />
                <SvgPath d="M21 17v2a2 2 0 0 1-2 2h-2" />
                <SvgPath d="M7 21H5a2 2 0 0 1-2-2v-2" />
                <SvgPath d="M7 12h10" />
    </Svg>
    )


def ScanQrCode(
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
                <SvgPath d="M17 12v4a1 1 0 0 1-1 1h-4" />
                <SvgPath d="M17 3h2a2 2 0 0 1 2 2v2" />
                <SvgPath d="M17 8V7" />
                <SvgPath d="M21 17v2a2 2 0 0 1-2 2h-2" />
                <SvgPath d="M3 7V5a2 2 0 0 1 2-2h2" />
                <SvgPath d="M7 17h.01" />
                <SvgPath d="M7 21H5a2 2 0 0 1-2-2v-2" />
                <SvgRect x={7} y={7} width={5} height={5} rx={1} />
        </Svg>
        )
    if variant == "mini":
        size = 20
    if variant == "micro":
        size = 16
    if variant not in ("outline", "mini", "micro"):
        raise ValueError(
            f"ScanQrCode has no {variant!r} variant; available: outline, solid, mini, micro"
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
                <SvgPath d="M17 12v4a1 1 0 0 1-1 1h-4" />
                <SvgPath d="M17 3h2a2 2 0 0 1 2 2v2" />
                <SvgPath d="M17 8V7" />
                <SvgPath d="M21 17v2a2 2 0 0 1-2 2h-2" />
                <SvgPath d="M3 7V5a2 2 0 0 1 2-2h2" />
                <SvgPath d="M7 17h.01" />
                <SvgPath d="M7 21H5a2 2 0 0 1-2-2v-2" />
                <SvgRect x={7} y={7} width={5} height={5} rx={1} />
    </Svg>
    )


def ScanSearch(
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
                <SvgPath d="M3 7V5a2 2 0 0 1 2-2h2" />
                <SvgPath d="M17 3h2a2 2 0 0 1 2 2v2" />
                <SvgPath d="M21 17v2a2 2 0 0 1-2 2h-2" />
                <SvgPath d="M7 21H5a2 2 0 0 1-2-2v-2" />
                <SvgCircle cx={12} cy={12} r={3} />
                <SvgPath d="m16 16-1.9-1.9" />
        </Svg>
        )
    if variant == "mini":
        size = 20
    if variant == "micro":
        size = 16
    if variant not in ("outline", "mini", "micro"):
        raise ValueError(
            f"ScanSearch has no {variant!r} variant; available: outline, solid, mini, micro"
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
                <SvgPath d="M3 7V5a2 2 0 0 1 2-2h2" />
                <SvgPath d="M17 3h2a2 2 0 0 1 2 2v2" />
                <SvgPath d="M21 17v2a2 2 0 0 1-2 2h-2" />
                <SvgPath d="M7 21H5a2 2 0 0 1-2-2v-2" />
                <SvgCircle cx={12} cy={12} r={3} />
                <SvgPath d="m16 16-1.9-1.9" />
    </Svg>
    )


def ScanSquare(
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
                <SvgPath d="M3 7V5a2 2 0 0 1 2-2h2" />
                <SvgPath d="M17 3h2a2 2 0 0 1 2 2v2" />
                <SvgPath d="M21 17v2a2 2 0 0 1-2 2h-2" />
                <SvgPath d="M7 21H5a2 2 0 0 1-2-2v-2" />
                <SvgRect width={8} height={8} x={8} y={8} rx={1} />
        </Svg>
        )
    if variant == "mini":
        size = 20
    if variant == "micro":
        size = 16
    if variant not in ("outline", "mini", "micro"):
        raise ValueError(
            f"ScanSquare has no {variant!r} variant; available: outline, solid, mini, micro"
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
                <SvgPath d="M3 7V5a2 2 0 0 1 2-2h2" />
                <SvgPath d="M17 3h2a2 2 0 0 1 2 2v2" />
                <SvgPath d="M21 17v2a2 2 0 0 1-2 2h-2" />
                <SvgPath d="M7 21H5a2 2 0 0 1-2-2v-2" />
                <SvgRect width={8} height={8} x={8} y={8} rx={1} />
    </Svg>
    )


def ScanText(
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
                <SvgPath d="M3 7V5a2 2 0 0 1 2-2h2" />
                <SvgPath d="M17 3h2a2 2 0 0 1 2 2v2" />
                <SvgPath d="M21 17v2a2 2 0 0 1-2 2h-2" />
                <SvgPath d="M7 21H5a2 2 0 0 1-2-2v-2" />
                <SvgPath d="M7 8h8" />
                <SvgPath d="M7 12h10" />
                <SvgPath d="M7 16h6" />
        </Svg>
        )
    if variant == "mini":
        size = 20
    if variant == "micro":
        size = 16
    if variant not in ("outline", "mini", "micro"):
        raise ValueError(
            f"ScanText has no {variant!r} variant; available: outline, solid, mini, micro"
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
                <SvgPath d="M3 7V5a2 2 0 0 1 2-2h2" />
                <SvgPath d="M17 3h2a2 2 0 0 1 2 2v2" />
                <SvgPath d="M21 17v2a2 2 0 0 1-2 2h-2" />
                <SvgPath d="M7 21H5a2 2 0 0 1-2-2v-2" />
                <SvgPath d="M7 8h8" />
                <SvgPath d="M7 12h10" />
                <SvgPath d="M7 16h6" />
    </Svg>
    )
