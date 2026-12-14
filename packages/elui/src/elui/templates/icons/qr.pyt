from __future__ import annotations

from typing import Any

from ruo import Element
from ruo.svg import Svg, SvgPath, SvgRect

__all__ = ["QrCode"]


def QrCode(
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
                <SvgRect width={5} height={5} x={3} y={3} rx={1} />
                <SvgRect width={5} height={5} x={16} y={3} rx={1} />
                <SvgRect width={5} height={5} x={3} y={16} rx={1} />
                <SvgPath d="M21 16h-3a2 2 0 0 0-2 2v3" />
                <SvgPath d="M21 21v.01" />
                <SvgPath d="M12 7v3a2 2 0 0 1-2 2H7" />
                <SvgPath d="M3 12h.01" />
                <SvgPath d="M12 3h.01" />
                <SvgPath d="M12 16v.01" />
                <SvgPath d="M16 12h1" />
                <SvgPath d="M21 12v.01" />
                <SvgPath d="M12 21v-1" />
        </Svg>
        )
    if variant == "mini":
        size = 20
    if variant == "micro":
        size = 16
    if variant not in ("outline", "mini", "micro"):
        raise ValueError(
            f"QrCode has no {variant!r} variant; available: outline, solid, mini, micro"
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
                <SvgRect width={5} height={5} x={3} y={3} rx={1} />
                <SvgRect width={5} height={5} x={16} y={3} rx={1} />
                <SvgRect width={5} height={5} x={3} y={16} rx={1} />
                <SvgPath d="M21 16h-3a2 2 0 0 0-2 2v3" />
                <SvgPath d="M21 21v.01" />
                <SvgPath d="M12 7v3a2 2 0 0 1-2 2H7" />
                <SvgPath d="M3 12h.01" />
                <SvgPath d="M12 3h.01" />
                <SvgPath d="M12 16v.01" />
                <SvgPath d="M16 12h1" />
                <SvgPath d="M21 12v.01" />
                <SvgPath d="M12 21v-1" />
    </Svg>
    )
