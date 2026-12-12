from __future__ import annotations

from typing import Any

from ruo import Element
from ruo.svg import Svg, SvgCircle, SvgEllipse, SvgPath

__all__ = ["Database", "DatabaseArrowDown", "DatabaseArrowUp", "DatabaseBackup", "DatabaseCheck", "DatabaseCog", "DatabaseMinus", "DatabasePlus", "DatabaseSearch", "DatabaseX", "DatabaseZap"]


def Database(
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
                <SvgEllipse cx={12} cy={5} rx={9} ry={3} />
                <SvgPath d="M3 5v14a9 3 0 0 0 18 0V5" />
                <SvgPath d="M3 12a9 3 0 0 0 18 0" />
        </Svg>
        )
    if variant == "mini":
        size = 20
    if variant == "micro":
        size = 16
    if variant not in ("outline", "mini", "micro"):
        raise ValueError(
            f"Database has no {variant!r} variant; available: outline, solid, mini, micro"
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
                <SvgEllipse cx={12} cy={5} rx={9} ry={3} />
                <SvgPath d="M3 5v14a9 3 0 0 0 18 0V5" />
                <SvgPath d="M3 12a9 3 0 0 0 18 0" />
    </Svg>
    )


def DatabaseArrowDown(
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
                <SvgPath d="m16 19 3 3 3-3" />
                <SvgPath d="M19 16v6" />
                <SvgPath d="M21 12.536V5" />
                <SvgPath d="M3 12a9 3 0 0 0 12.182 2.806" />
                <SvgPath d="M3 5v14a9 3 0 0 0 10.318 2.968" />
                <SvgEllipse cx={12} cy={5} rx={9} ry={3} />
        </Svg>
        )
    if variant == "mini":
        size = 20
    if variant == "micro":
        size = 16
    if variant not in ("outline", "mini", "micro"):
        raise ValueError(
            f"DatabaseArrowDown has no {variant!r} variant; available: outline, solid, mini, micro"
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
                <SvgPath d="m16 19 3 3 3-3" />
                <SvgPath d="M19 16v6" />
                <SvgPath d="M21 12.536V5" />
                <SvgPath d="M3 12a9 3 0 0 0 12.182 2.806" />
                <SvgPath d="M3 5v14a9 3 0 0 0 10.318 2.968" />
                <SvgEllipse cx={12} cy={5} rx={9} ry={3} />
    </Svg>
    )


def DatabaseArrowUp(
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
                <SvgPath d="M19 22v-6" />
                <SvgPath d="M21 12.536V5" />
                <SvgPath d="m22 19-3-3-3 3" />
                <SvgPath d="M3 12a9 3 0 0 0 11.457 2.886" />
                <SvgPath d="M3 5v14a9 3 0 0 0 10.318 2.968" />
                <SvgEllipse cx={12} cy={5} rx={9} ry={3} />
        </Svg>
        )
    if variant == "mini":
        size = 20
    if variant == "micro":
        size = 16
    if variant not in ("outline", "mini", "micro"):
        raise ValueError(
            f"DatabaseArrowUp has no {variant!r} variant; available: outline, solid, mini, micro"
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
                <SvgPath d="M19 22v-6" />
                <SvgPath d="M21 12.536V5" />
                <SvgPath d="m22 19-3-3-3 3" />
                <SvgPath d="M3 12a9 3 0 0 0 11.457 2.886" />
                <SvgPath d="M3 5v14a9 3 0 0 0 10.318 2.968" />
                <SvgEllipse cx={12} cy={5} rx={9} ry={3} />
    </Svg>
    )


def DatabaseBackup(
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
                <SvgEllipse cx={12} cy={5} rx={9} ry={3} />
                <SvgPath d="M3 12a9 3 0 0 0 5 2.69" />
                <SvgPath d="M21 9.3V5" />
                <SvgPath d="M3 5v14a9 3 0 0 0 6.47 2.88" />
                <SvgPath d="M12 12v4h4" />
                <SvgPath d="M13 20a5 5 0 0 0 9-3 4.5 4.5 0 0 0-4.5-4.5c-1.33 0-2.54.54-3.41 1.41L12 16" />
        </Svg>
        )
    if variant == "mini":
        size = 20
    if variant == "micro":
        size = 16
    if variant not in ("outline", "mini", "micro"):
        raise ValueError(
            f"DatabaseBackup has no {variant!r} variant; available: outline, solid, mini, micro"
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
                <SvgEllipse cx={12} cy={5} rx={9} ry={3} />
                <SvgPath d="M3 12a9 3 0 0 0 5 2.69" />
                <SvgPath d="M21 9.3V5" />
                <SvgPath d="M3 5v14a9 3 0 0 0 6.47 2.88" />
                <SvgPath d="M12 12v4h4" />
                <SvgPath d="M13 20a5 5 0 0 0 9-3 4.5 4.5 0 0 0-4.5-4.5c-1.33 0-2.54.54-3.41 1.41L12 16" />
    </Svg>
    )


def DatabaseCheck(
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
                <SvgPath d="m16 19 2 2 4-4" />
                <SvgPath d="M21 13.127V5" />
                <SvgPath d="M3 12a9 3 0 0 0 18 0" />
                <SvgPath d="M3 5v14a9 3 0 0 0 10.318 2.968" />
                <SvgEllipse cx={12} cy={5} rx={9} ry={3} />
        </Svg>
        )
    if variant == "mini":
        size = 20
    if variant == "micro":
        size = 16
    if variant not in ("outline", "mini", "micro"):
        raise ValueError(
            f"DatabaseCheck has no {variant!r} variant; available: outline, solid, mini, micro"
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
                <SvgPath d="m16 19 2 2 4-4" />
                <SvgPath d="M21 13.127V5" />
                <SvgPath d="M3 12a9 3 0 0 0 18 0" />
                <SvgPath d="M3 5v14a9 3 0 0 0 10.318 2.968" />
                <SvgEllipse cx={12} cy={5} rx={9} ry={3} />
    </Svg>
    )


def DatabaseCog(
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
                <SvgPath d="m20.772 16.852.924-.383" />
                <SvgPath d="m20.772 19.148.924.383" />
                <SvgPath d="M21 10.5V5" />
                <SvgPath d="M3 12a9 3 0 0 0 7.599 2.963" />
                <SvgPath d="M3 5v14a9 3 0 0 0 8.148 2.987" />
                <SvgCircle cx={18} cy={18} r={3} />
                <SvgEllipse cx={12} cy={5} rx={9} ry={3} />
        </Svg>
        )
    if variant == "mini":
        size = 20
    if variant == "micro":
        size = 16
    if variant not in ("outline", "mini", "micro"):
        raise ValueError(
            f"DatabaseCog has no {variant!r} variant; available: outline, solid, mini, micro"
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
                <SvgPath d="m20.772 16.852.924-.383" />
                <SvgPath d="m20.772 19.148.924.383" />
                <SvgPath d="M21 10.5V5" />
                <SvgPath d="M3 12a9 3 0 0 0 7.599 2.963" />
                <SvgPath d="M3 5v14a9 3 0 0 0 8.148 2.987" />
                <SvgCircle cx={18} cy={18} r={3} />
                <SvgEllipse cx={12} cy={5} rx={9} ry={3} />
    </Svg>
    )


def DatabaseMinus(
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
                <SvgPath d="M21 15V5" />
                <SvgPath d="M22 19h-6" />
                <SvgPath d="M3 12a9 3 0 0 0 18 0" />
                <SvgPath d="M3 5v14a9 3 0 0 0 10.318 2.968" />
                <SvgEllipse cx={12} cy={5} rx={9} ry={3} />
        </Svg>
        )
    if variant == "mini":
        size = 20
    if variant == "micro":
        size = 16
    if variant not in ("outline", "mini", "micro"):
        raise ValueError(
            f"DatabaseMinus has no {variant!r} variant; available: outline, solid, mini, micro"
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
                <SvgPath d="M21 15V5" />
                <SvgPath d="M22 19h-6" />
                <SvgPath d="M3 12a9 3 0 0 0 18 0" />
                <SvgPath d="M3 5v14a9 3 0 0 0 10.318 2.968" />
                <SvgEllipse cx={12} cy={5} rx={9} ry={3} />
    </Svg>
    )


def DatabasePlus(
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
                <SvgPath d="M19 16v6" />
                <SvgPath d="M21 12.536V5" />
                <SvgPath d="M22 19h-6" />
                <SvgPath d="M3 12a9 3 0 0 0 12.182 2.806" />
                <SvgPath d="M3 5v14a9 3 0 0 0 10.318 2.968" />
                <SvgEllipse cx={12} cy={5} rx={9} ry={3} />
        </Svg>
        )
    if variant == "mini":
        size = 20
    if variant == "micro":
        size = 16
    if variant not in ("outline", "mini", "micro"):
        raise ValueError(
            f"DatabasePlus has no {variant!r} variant; available: outline, solid, mini, micro"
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
                <SvgPath d="M19 16v6" />
                <SvgPath d="M21 12.536V5" />
                <SvgPath d="M22 19h-6" />
                <SvgPath d="M3 12a9 3 0 0 0 12.182 2.806" />
                <SvgPath d="M3 5v14a9 3 0 0 0 10.318 2.968" />
                <SvgEllipse cx={12} cy={5} rx={9} ry={3} />
    </Svg>
    )


def DatabaseSearch(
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
                <SvgPath d="M21 11.693V5" />
                <SvgPath d="m22 22-1.875-1.875" />
                <SvgPath d="M3 12a9 3 0 0 0 8.697 2.998" />
                <SvgPath d="M3 5v14a9 3 0 0 0 9.28 2.999" />
                <SvgCircle cx={18} cy={18} r={3} />
                <SvgEllipse cx={12} cy={5} rx={9} ry={3} />
        </Svg>
        )
    if variant == "mini":
        size = 20
    if variant == "micro":
        size = 16
    if variant not in ("outline", "mini", "micro"):
        raise ValueError(
            f"DatabaseSearch has no {variant!r} variant; available: outline, solid, mini, micro"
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
                <SvgPath d="M21 11.693V5" />
                <SvgPath d="m22 22-1.875-1.875" />
                <SvgPath d="M3 12a9 3 0 0 0 8.697 2.998" />
                <SvgPath d="M3 5v14a9 3 0 0 0 9.28 2.999" />
                <SvgCircle cx={18} cy={18} r={3} />
                <SvgEllipse cx={12} cy={5} rx={9} ry={3} />
    </Svg>
    )


def DatabaseX(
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
                <SvgPath d="m17 17 5 5" />
                <SvgPath d="M19.323 13.744A9 3 0 0 0 21 12" />
                <SvgPath d="M21 13.127V5" />
                <SvgPath d="m22 17-5 5" />
                <SvgPath d="M3 12a9 3 0 0 0 10.563 2.954" />
                <SvgPath d="M3 5v14a9 3 0 0 0 10 2.981" />
                <SvgEllipse cx={12} cy={5} rx={9} ry={3} />
        </Svg>
        )
    if variant == "mini":
        size = 20
    if variant == "micro":
        size = 16
    if variant not in ("outline", "mini", "micro"):
        raise ValueError(
            f"DatabaseX has no {variant!r} variant; available: outline, solid, mini, micro"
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
                <SvgPath d="m17 17 5 5" />
                <SvgPath d="M19.323 13.744A9 3 0 0 0 21 12" />
                <SvgPath d="M21 13.127V5" />
                <SvgPath d="m22 17-5 5" />
                <SvgPath d="M3 12a9 3 0 0 0 10.563 2.954" />
                <SvgPath d="M3 5v14a9 3 0 0 0 10 2.981" />
                <SvgEllipse cx={12} cy={5} rx={9} ry={3} />
    </Svg>
    )


def DatabaseZap(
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
                <SvgEllipse cx={12} cy={5} rx={9} ry={3} />
                <SvgPath d="M3 5v14a9 3 0 0 0 12 2.84" />
                <SvgPath d="M21 5v3" />
                <SvgPath d="m21 12-3 5h4l-3 5" />
                <SvgPath d="M3 12a9 3 0 0 0 11.59 2.87" />
        </Svg>
        )
    if variant == "mini":
        size = 20
    if variant == "micro":
        size = 16
    if variant not in ("outline", "mini", "micro"):
        raise ValueError(
            f"DatabaseZap has no {variant!r} variant; available: outline, solid, mini, micro"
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
                <SvgEllipse cx={12} cy={5} rx={9} ry={3} />
                <SvgPath d="M3 5v14a9 3 0 0 0 12 2.84" />
                <SvgPath d="M21 5v3" />
                <SvgPath d="m21 12-3 5h4l-3 5" />
                <SvgPath d="M3 12a9 3 0 0 0 11.59 2.87" />
    </Svg>
    )
