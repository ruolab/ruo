from __future__ import annotations

from typing import Any

from ruo import Element
from ruo.svg import Svg, SvgPath

__all__ = ["Fingerprint", "FingerprintPattern"]


def Fingerprint(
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
                <SvgPath d="M12 10a2 2 0 0 0-2 2c0 1.02-.1 2.51-.26 4" />
                <SvgPath d="M14 13.12c0 2.38 0 6.38-1 8.88" />
                <SvgPath d="M17.29 21.02c.12-.6.43-2.3.5-3.02" />
                <SvgPath d="M2 12a10 10 0 0 1 18-6" />
                <SvgPath d="M2 16h.01" />
                <SvgPath d="M21.8 16c.2-2 .131-5.354 0-6" />
                <SvgPath d="M5 19.5C5.5 18 6 15 6 12a6 6 0 0 1 .34-2" />
                <SvgPath d="M8.65 22c.21-.66.45-1.32.57-2" />
                <SvgPath d="M9 6.8a6 6 0 0 1 9 5.2v2" />
        </Svg>
        )
    if variant == "mini":
        size = 20
    if variant == "micro":
        size = 16
    if variant not in ("outline", "mini", "micro"):
        raise ValueError(
            f"Fingerprint has no {variant!r} variant; available: outline, solid, mini, micro"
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
                <SvgPath d="M12 10a2 2 0 0 0-2 2c0 1.02-.1 2.51-.26 4" />
                <SvgPath d="M14 13.12c0 2.38 0 6.38-1 8.88" />
                <SvgPath d="M17.29 21.02c.12-.6.43-2.3.5-3.02" />
                <SvgPath d="M2 12a10 10 0 0 1 18-6" />
                <SvgPath d="M2 16h.01" />
                <SvgPath d="M21.8 16c.2-2 .131-5.354 0-6" />
                <SvgPath d="M5 19.5C5.5 18 6 15 6 12a6 6 0 0 1 .34-2" />
                <SvgPath d="M8.65 22c.21-.66.45-1.32.57-2" />
                <SvgPath d="M9 6.8a6 6 0 0 1 9 5.2v2" />
    </Svg>
    )


def FingerprintPattern(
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
                <SvgPath d="M12 10a2 2 0 0 0-2 2c0 1.02-.1 2.51-.26 4" />
                <SvgPath d="M14 13.12c0 2.38 0 6.38-1 8.88" />
                <SvgPath d="M17.29 21.02c.12-.6.43-2.3.5-3.02" />
                <SvgPath d="M2 12a10 10 0 0 1 18-6" />
                <SvgPath d="M2 16h.01" />
                <SvgPath d="M21.8 16c.2-2 .131-5.354 0-6" />
                <SvgPath d="M5 19.5C5.5 18 6 15 6 12a6 6 0 0 1 .34-2" />
                <SvgPath d="M8.65 22c.21-.66.45-1.32.57-2" />
                <SvgPath d="M9 6.8a6 6 0 0 1 9 5.2v2" />
        </Svg>
        )
    if variant == "mini":
        size = 20
    if variant == "micro":
        size = 16
    if variant not in ("outline", "mini", "micro"):
        raise ValueError(
            f"FingerprintPattern has no {variant!r} variant; available: outline, solid, mini, micro"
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
                <SvgPath d="M12 10a2 2 0 0 0-2 2c0 1.02-.1 2.51-.26 4" />
                <SvgPath d="M14 13.12c0 2.38 0 6.38-1 8.88" />
                <SvgPath d="M17.29 21.02c.12-.6.43-2.3.5-3.02" />
                <SvgPath d="M2 12a10 10 0 0 1 18-6" />
                <SvgPath d="M2 16h.01" />
                <SvgPath d="M21.8 16c.2-2 .131-5.354 0-6" />
                <SvgPath d="M5 19.5C5.5 18 6 15 6 12a6 6 0 0 1 .34-2" />
                <SvgPath d="M8.65 22c.21-.66.45-1.32.57-2" />
                <SvgPath d="M9 6.8a6 6 0 0 1 9 5.2v2" />
    </Svg>
    )
