from __future__ import annotations

from typing import Any

from ruo import Element
from ruo.svg import Svg, SvgCircle, SvgPath

__all__ = ["GraphHub", "GraphPath", "GraphRing", "GraphStar"]


def GraphHub(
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
                <SvgCircle cx={12} cy={7} r={4} />
                <SvgCircle cx={4} cy={19} r={2} />
                <SvgCircle cx={12} cy={19} r={2} />
                <SvgCircle cx={20} cy={19} r={2} />
                <SvgPath d="M8 7a4 4 0 0 0-4 4v6" />
                <SvgPath d="M12 11v6" />
                <SvgPath d="M16 7a4 4 0 0 1 4 4v6" />
        </Svg>
        )
    if variant == "mini":
        size = 20
    if variant == "micro":
        size = 16
    if variant not in ("outline", "mini", "micro"):
        raise ValueError(
            f"GraphHub has no {variant!r} variant; available: outline, solid, mini, micro"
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
                <SvgCircle cx={12} cy={7} r={4} />
                <SvgCircle cx={4} cy={19} r={2} />
                <SvgCircle cx={12} cy={19} r={2} />
                <SvgCircle cx={20} cy={19} r={2} />
                <SvgPath d="M8 7a4 4 0 0 0-4 4v6" />
                <SvgPath d="M12 11v6" />
                <SvgPath d="M16 7a4 4 0 0 1 4 4v6" />
    </Svg>
    )


def GraphPath(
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
                <SvgPath d="m10.628 11.163 3.744 2.674" />
                <SvgPath d="m16.895 13.21 2.21-4.42" />
                <SvgPath d="m5.163 15.372 2.674-3.744" />
                <SvgCircle cx={16} cy={15} r={2} />
                <SvgCircle cx={20} cy={7} r={2} />
                <SvgCircle cx={4} cy={17} r={2} />
                <SvgCircle cx={9} cy={10} r={2} />
        </Svg>
        )
    if variant == "mini":
        size = 20
    if variant == "micro":
        size = 16
    if variant not in ("outline", "mini", "micro"):
        raise ValueError(
            f"GraphPath has no {variant!r} variant; available: outline, solid, mini, micro"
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
                <SvgPath d="m10.628 11.163 3.744 2.674" />
                <SvgPath d="m16.895 13.21 2.21-4.42" />
                <SvgPath d="m5.163 15.372 2.674-3.744" />
                <SvgCircle cx={16} cy={15} r={2} />
                <SvgCircle cx={20} cy={7} r={2} />
                <SvgCircle cx={4} cy={17} r={2} />
                <SvgCircle cx={9} cy={10} r={2} />
    </Svg>
    )


def GraphRing(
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
                <SvgPath d="M17.006 19.241a8 8 0 0 1-10.011 0" />
                <SvgPath d="M19.919 14.143a8 8 0 0 0-4.971-8.583" />
                <SvgPath d="M4.081 14.143A8 8 0 0 1 9.052 5.56" />
                <SvgCircle cx={12} cy={5.001} r={3} />
                <SvgCircle cx={19} cy={17} r={3} />
                <SvgCircle cx={5} cy={17} r={3} />
        </Svg>
        )
    if variant == "mini":
        size = 20
    if variant == "micro":
        size = 16
    if variant not in ("outline", "mini", "micro"):
        raise ValueError(
            f"GraphRing has no {variant!r} variant; available: outline, solid, mini, micro"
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
                <SvgPath d="M17.006 19.241a8 8 0 0 1-10.011 0" />
                <SvgPath d="M19.919 14.143a8 8 0 0 0-4.971-8.583" />
                <SvgPath d="M4.081 14.143A8 8 0 0 1 9.052 5.56" />
                <SvgCircle cx={12} cy={5.001} r={3} />
                <SvgCircle cx={19} cy={17} r={3} />
                <SvgCircle cx={5} cy={17} r={3} />
    </Svg>
    )


def GraphStar(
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
                <SvgPath d="m12.342 9.316 1.764-3.527" />
                <SvgPath d="m12.59 14.545 2.35 3.759" />
                <SvgPath d="m13.982 12.332 4.03.447" />
                <SvgPath d="M5.414 17.586 8.88 14.12" />
                <SvgPath d="M9.025 9.742 5.317 5.505" />
                <SvgCircle cx={11} cy={12} r={3} />
                <SvgCircle cx={15} cy={4} r={2} />
                <SvgCircle cx={16} cy={20} r={2} />
                <SvgCircle cx={20} cy={13} r={2} />
                <SvgCircle cx={4} cy={19} r={2} />
                <SvgCircle cx={4} cy={4} r={2} />
        </Svg>
        )
    if variant == "mini":
        size = 20
    if variant == "micro":
        size = 16
    if variant not in ("outline", "mini", "micro"):
        raise ValueError(
            f"GraphStar has no {variant!r} variant; available: outline, solid, mini, micro"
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
                <SvgPath d="m12.342 9.316 1.764-3.527" />
                <SvgPath d="m12.59 14.545 2.35 3.759" />
                <SvgPath d="m13.982 12.332 4.03.447" />
                <SvgPath d="M5.414 17.586 8.88 14.12" />
                <SvgPath d="M9.025 9.742 5.317 5.505" />
                <SvgCircle cx={11} cy={12} r={3} />
                <SvgCircle cx={15} cy={4} r={2} />
                <SvgCircle cx={16} cy={20} r={2} />
                <SvgCircle cx={20} cy={13} r={2} />
                <SvgCircle cx={4} cy={19} r={2} />
                <SvgCircle cx={4} cy={4} r={2} />
    </Svg>
    )
