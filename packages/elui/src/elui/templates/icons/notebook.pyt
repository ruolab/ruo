from __future__ import annotations

from typing import Any

from ruo import Element
from ruo.svg import Svg, SvgCircle, SvgPath, SvgRect

__all__ = ["Notebook", "NotebookDot", "NotebookPen", "NotebookTabs", "NotebookText"]


def Notebook(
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
                <SvgPath d="M2 6h4" />
                <SvgPath d="M2 10h4" />
                <SvgPath d="M2 14h4" />
                <SvgPath d="M2 18h4" />
                <SvgRect width={16} height={20} x={4} y={2} rx={2} />
                <SvgPath d="M16 2v20" />
        </Svg>
        )
    if variant == "mini":
        size = 20
    if variant == "micro":
        size = 16
    if variant not in ("outline", "mini", "micro"):
        raise ValueError(
            f"Notebook has no {variant!r} variant; available: outline, solid, mini, micro"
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
                <SvgPath d="M2 6h4" />
                <SvgPath d="M2 10h4" />
                <SvgPath d="M2 14h4" />
                <SvgPath d="M2 18h4" />
                <SvgRect width={16} height={20} x={4} y={2} rx={2} />
                <SvgPath d="M16 2v20" />
    </Svg>
    )


def NotebookDot(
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
                <SvgPath d="M16 11.75V22" />
                <SvgPath d="M2 10h4" />
                <SvgPath d="M2 14h4" />
                <SvgPath d="M2 18h4" />
                <SvgPath d="M2 6h4" />
                <SvgPath d="M20 11.75V20a2 2 0 0 1-2 2H6a2 2 0 0 1-2-2V4a2 2 0 0 1 2-2h5.65" />
                <SvgCircle cx={18} cy={5} r={3} />
        </Svg>
        )
    if variant == "mini":
        size = 20
    if variant == "micro":
        size = 16
    if variant not in ("outline", "mini", "micro"):
        raise ValueError(
            f"NotebookDot has no {variant!r} variant; available: outline, solid, mini, micro"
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
                <SvgPath d="M16 11.75V22" />
                <SvgPath d="M2 10h4" />
                <SvgPath d="M2 14h4" />
                <SvgPath d="M2 18h4" />
                <SvgPath d="M2 6h4" />
                <SvgPath d="M20 11.75V20a2 2 0 0 1-2 2H6a2 2 0 0 1-2-2V4a2 2 0 0 1 2-2h5.65" />
                <SvgCircle cx={18} cy={5} r={3} />
    </Svg>
    )


def NotebookPen(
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
                <SvgPath d="M13.4 2H6a2 2 0 0 0-2 2v16a2 2 0 0 0 2 2h12a2 2 0 0 0 2-2v-7.4" />
                <SvgPath d="M2 6h4" />
                <SvgPath d="M2 10h4" />
                <SvgPath d="M2 14h4" />
                <SvgPath d="M2 18h4" />
                <SvgPath d="M21.378 5.626a1 1 0 1 0-3.004-3.004l-5.01 5.012a2 2 0 0 0-.506.854l-.837 2.87a.5.5 0 0 0 .62.62l2.87-.837a2 2 0 0 0 .854-.506z" />
        </Svg>
        )
    if variant == "mini":
        size = 20
    if variant == "micro":
        size = 16
    if variant not in ("outline", "mini", "micro"):
        raise ValueError(
            f"NotebookPen has no {variant!r} variant; available: outline, solid, mini, micro"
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
                <SvgPath d="M13.4 2H6a2 2 0 0 0-2 2v16a2 2 0 0 0 2 2h12a2 2 0 0 0 2-2v-7.4" />
                <SvgPath d="M2 6h4" />
                <SvgPath d="M2 10h4" />
                <SvgPath d="M2 14h4" />
                <SvgPath d="M2 18h4" />
                <SvgPath d="M21.378 5.626a1 1 0 1 0-3.004-3.004l-5.01 5.012a2 2 0 0 0-.506.854l-.837 2.87a.5.5 0 0 0 .62.62l2.87-.837a2 2 0 0 0 .854-.506z" />
    </Svg>
    )


def NotebookTabs(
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
                <SvgPath d="M2 6h4" />
                <SvgPath d="M2 10h4" />
                <SvgPath d="M2 14h4" />
                <SvgPath d="M2 18h4" />
                <SvgRect width={16} height={20} x={4} y={2} rx={2} />
                <SvgPath d="M15 2v20" />
                <SvgPath d="M15 7h5" />
                <SvgPath d="M15 12h5" />
                <SvgPath d="M15 17h5" />
        </Svg>
        )
    if variant == "mini":
        size = 20
    if variant == "micro":
        size = 16
    if variant not in ("outline", "mini", "micro"):
        raise ValueError(
            f"NotebookTabs has no {variant!r} variant; available: outline, solid, mini, micro"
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
                <SvgPath d="M2 6h4" />
                <SvgPath d="M2 10h4" />
                <SvgPath d="M2 14h4" />
                <SvgPath d="M2 18h4" />
                <SvgRect width={16} height={20} x={4} y={2} rx={2} />
                <SvgPath d="M15 2v20" />
                <SvgPath d="M15 7h5" />
                <SvgPath d="M15 12h5" />
                <SvgPath d="M15 17h5" />
    </Svg>
    )


def NotebookText(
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
                <SvgPath d="M2 6h4" />
                <SvgPath d="M2 10h4" />
                <SvgPath d="M2 14h4" />
                <SvgPath d="M2 18h4" />
                <SvgRect width={16} height={20} x={4} y={2} rx={2} />
                <SvgPath d="M9.5 8h5" />
                <SvgPath d="M9.5 12H16" />
                <SvgPath d="M9.5 16H14" />
        </Svg>
        )
    if variant == "mini":
        size = 20
    if variant == "micro":
        size = 16
    if variant not in ("outline", "mini", "micro"):
        raise ValueError(
            f"NotebookText has no {variant!r} variant; available: outline, solid, mini, micro"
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
                <SvgPath d="M2 6h4" />
                <SvgPath d="M2 10h4" />
                <SvgPath d="M2 14h4" />
                <SvgPath d="M2 18h4" />
                <SvgRect width={16} height={20} x={4} y={2} rx={2} />
                <SvgPath d="M9.5 8h5" />
                <SvgPath d="M9.5 12H16" />
                <SvgPath d="M9.5 16H14" />
    </Svg>
    )
