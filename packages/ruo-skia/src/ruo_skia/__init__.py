"""Skia renderer backend for Ruo.

This backend renders the laid-out Ruo tree with Skia. Unlike the Toga backend,
it uses the frames computed by the Ruo layout engine, so positioning, sizing,
clipping and painting are controlled by Ruo.
"""

from __future__ import annotations

import contextlib
import itertools
import math
import os
import re
import time
import unicodedata
import weakref
from collections.abc import Callable, Mapping
from dataclasses import dataclass, field, fields, replace
from pathlib import Path
from typing import Any, TypeGuard

from ruo import DEFAULT_THEME, Element, Root, Style, StyleSheet, Theme, mergeStyles
from ruo.css import styleFromMapping
from ruo.events import (
    AnimationEvent,
    DragEvent,
    FocusEvent,
    KeyboardEvent,
    PointerEvent,
    ScrollEvent,
    TransitionEvent,
)
from ruo.layout import Frame, Size
from ruo.source import readSourceBytes, sourceScheme

__all__ = ["SkiaBackend", "run"]

try:
    import skia
except Exception:  # pragma: no cover - optional dependency
    skia = None

_NAMED_COLORS: dict[str, tuple[int, int, int, int]] = {
    "transparent": (0, 0, 0, 0),
    "antiquewhite": (250, 235, 215, 255),
    "aqua": (0, 255, 255, 255),
    "aquamarine": (127, 255, 212, 255),
    "azure": (240, 255, 255, 255),
    "beige": (245, 245, 220, 255),
    "bisque": (255, 228, 196, 255),
    "black": (0, 0, 0, 255),
    "blanchedalmond": (255, 235, 205, 255),
    "blue": (0, 0, 255, 255),
    "blueviolet": (138, 43, 226, 255),
    "brown": (165, 42, 42, 255),
    "burlywood": (222, 184, 135, 255),
    "cadetblue": (95, 158, 160, 255),
    "chartreuse": (127, 255, 0, 255),
    "chocolate": (210, 105, 30, 255),
    "coral": (255, 127, 80, 255),
    "cornflowerblue": (100, 149, 237, 255),
    "cornsilk": (255, 248, 220, 255),
    "crimson": (220, 20, 60, 255),
    "cyan": (0, 255, 255, 255),
    "darkblue": (0, 0, 139, 255),
    "darkcyan": (0, 139, 139, 255),
    "darkgoldenrod": (184, 134, 11, 255),
    "darkgray": (169, 169, 169, 255),
    "darkgreen": (0, 100, 0, 255),
    "darkgrey": (169, 169, 169, 255),
    "darkkhaki": (189, 183, 107, 255),
    "darkmagenta": (139, 0, 139, 255),
    "darkolivegreen": (85, 107, 47, 255),
    "darkorange": (255, 140, 0, 255),
    "darkorchid": (153, 50, 204, 255),
    "darkred": (139, 0, 0, 255),
    "darksalmon": (233, 150, 122, 255),
    "darkseagreen": (143, 188, 143, 255),
    "darkslateblue": (72, 61, 139, 255),
    "darkslategray": (47, 79, 79, 255),
    "darkslategrey": (47, 79, 79, 255),
    "darkturquoise": (0, 206, 209, 255),
    "darkviolet": (148, 0, 211, 255),
    "deeppink": (255, 20, 147, 255),
    "deepskyblue": (0, 191, 255, 255),
    "dimgray": (105, 105, 105, 255),
    "dimgrey": (105, 105, 105, 255),
    "dodgerblue": (30, 144, 255, 255),
    "firebrick": (178, 34, 34, 255),
    "floralwhite": (255, 250, 240, 255),
    "forestgreen": (34, 139, 34, 255),
    "fuchsia": (255, 0, 255, 255),
    "gainsboro": (220, 220, 220, 255),
    "ghostwhite": (248, 248, 255, 255),
    "gold": (255, 215, 0, 255),
    "goldenrod": (218, 165, 32, 255),
    "gray": (128, 128, 128, 255),
    "green": (0, 128, 0, 255),
    "greenyellow": (173, 255, 47, 255),
    "grey": (128, 128, 128, 255),
    "honeydew": (240, 255, 240, 255),
    "hotpink": (255, 105, 180, 255),
    "indianred": (205, 92, 92, 255),
    "indigo": (75, 0, 130, 255),
    "ivory": (255, 255, 240, 255),
    "khaki": (240, 230, 140, 255),
    "lavender": (230, 230, 250, 255),
    "lavenderblush": (255, 240, 245, 255),
    "lawngreen": (124, 252, 0, 255),
    "lemonchiffon": (255, 250, 205, 255),
    "lightblue": (173, 216, 230, 255),
    "lightcoral": (240, 128, 128, 255),
    "lightcyan": (224, 255, 255, 255),
    "lightgoldenrodyellow": (250, 250, 210, 255),
    "lightgray": (211, 211, 211, 255),
    "lightgreen": (144, 238, 144, 255),
    "lightgrey": (211, 211, 211, 255),
    "lightpink": (255, 182, 193, 255),
    "lightsalmon": (255, 160, 122, 255),
    "lightseagreen": (32, 178, 170, 255),
    "lightskyblue": (135, 206, 250, 255),
    "lightslategray": (119, 136, 153, 255),
    "lightslategrey": (119, 136, 153, 255),
    "lightsteelblue": (176, 196, 222, 255),
    "lightyellow": (255, 255, 224, 255),
    "lime": (0, 255, 0, 255),
    "limegreen": (50, 205, 50, 255),
    "linen": (250, 240, 230, 255),
    "magenta": (255, 0, 255, 255),
    "maroon": (128, 0, 0, 255),
    "mediumaquamarine": (102, 205, 170, 255),
    "mediumblue": (0, 0, 205, 255),
    "mediumorchid": (186, 85, 211, 255),
    "mediumpurple": (147, 112, 219, 255),
    "mediumseagreen": (60, 179, 113, 255),
    "mediumslateblue": (123, 104, 238, 255),
    "mediumspringgreen": (0, 250, 154, 255),
    "mediumturquoise": (72, 209, 204, 255),
    "mediumvioletred": (199, 21, 133, 255),
    "midnightblue": (25, 25, 112, 255),
    "mintcream": (245, 255, 250, 255),
    "mistyrose": (255, 228, 225, 255),
    "moccasin": (255, 228, 181, 255),
    "navajowhite": (255, 222, 173, 255),
    "navy": (0, 0, 128, 255),
    "oldlace": (253, 245, 230, 255),
    "olive": (128, 128, 0, 255),
    "olivedrab": (107, 142, 35, 255),
    "orange": (255, 165, 0, 255),
    "orangered": (255, 69, 0, 255),
    "orchid": (218, 112, 214, 255),
    "palegoldenrod": (238, 232, 170, 255),
    "palegreen": (152, 251, 152, 255),
    "paleturquoise": (175, 238, 238, 255),
    "palevioletred": (219, 112, 147, 255),
    "papayawhip": (255, 239, 213, 255),
    "peachpuff": (255, 218, 185, 255),
    "peru": (205, 133, 63, 255),
    "pink": (255, 192, 203, 255),
    "plum": (221, 160, 221, 255),
    "powderblue": (176, 224, 230, 255),
    "purple": (128, 0, 128, 255),
    "rebeccapurple": (102, 51, 153, 255),
    "red": (255, 0, 0, 255),
    "rosybrown": (188, 143, 143, 255),
    "royalblue": (65, 105, 225, 255),
    "saddlebrown": (139, 69, 19, 255),
    "salmon": (250, 128, 114, 255),
    "sandybrown": (244, 164, 96, 255),
    "seagreen": (46, 139, 87, 255),
    "seashell": (255, 245, 238, 255),
    "sienna": (160, 82, 45, 255),
    "silver": (192, 192, 192, 255),
    "skyblue": (135, 206, 235, 255),
    "slateblue": (106, 90, 205, 255),
    "slategray": (112, 128, 144, 255),
    "slategrey": (112, 128, 144, 255),
    "snow": (255, 250, 250, 255),
    "springgreen": (0, 255, 127, 255),
    "steelblue": (70, 130, 180, 255),
    "tan": (210, 180, 140, 255),
    "teal": (0, 128, 128, 255),
    "thistle": (216, 191, 216, 255),
    "tomato": (255, 99, 71, 255),
    "turquoise": (64, 224, 208, 255),
    "violet": (238, 130, 238, 255),
    "wheat": (245, 222, 179, 255),
    "white": (255, 255, 255, 255),
    "whitesmoke": (245, 245, 245, 255),
    "yellow": (255, 255, 0, 255),
    "yellowgreen": (154, 205, 50, 255),
}


def _colorText(value: str, theme: Theme) -> tuple[str, float]:
    """Resolve theme tokens and the ``/alpha`` suffix of a color."""
    resolved = theme.resolveColor(value) or value
    name, _, alpha = resolved.partition("/")
    multiplier = 1.0
    if alpha:
        with contextlib.suppress(ValueError):
            multiplier = float(alpha[:-1]) / 100 if alpha.endswith("%") else float(alpha) / 100
    return name.strip(), multiplier


def _wordSpacing(style: Style) -> float:
    """Word spacing in pixels, accepting numbers or ``px`` values."""
    value = style.wordSpacing
    if isinstance(value, (int, float)) and not isinstance(value, bool):
        return float(value)
    if isinstance(value, str):
        text = value.strip().lower()
        with contextlib.suppress(ValueError):
            return float(text[:-2] if text.endswith("px") else text)
    return 0.0


def _fontStyleKey(style: Style) -> tuple[int, int, int]:
    """(weight, width, slant) for skia.FontStyle."""
    weight = style.fontWeight
    skWeight = 400
    if isinstance(weight, (int, float)):
        skWeight = int(weight)
    elif isinstance(weight, str):
        text = weight.strip().lower()
        if text in {"bold", "700"}:
            skWeight = 700
        elif text in {"semibold", "600"}:
            skWeight = 600
        elif text in {"medium", "500"}:
            skWeight = 500
        elif text in {"light", "300"}:
            skWeight = 300
    width = 5
    rawStretch = style.fontStretch
    if isinstance(rawStretch, (int, float)):
        width = max(1, min(int(rawStretch), 9))
    elif isinstance(rawStretch, str):
        text = rawStretch.strip().lower()
        keywords = {
            "ultra-condensed": 1,
            "extra-condensed": 2,
            "condensed": 3,
            "semi-condensed": 4,
            "normal": 5,
            "semi-expanded": 6,
            "expanded": 7,
            "extra-expanded": 8,
            "ultra-expanded": 9,
        }
        if text in keywords:
            width = keywords[text]
        elif text.endswith("%"):
            with contextlib.suppress(ValueError):
                width = max(1, min(round(5 + (float(text[:-1]) - 100) / 25), 9))
    slantName = str(style.fontStyle or "normal").strip().lower()
    slant = 1 if slantName in ("italic", "oblique") else 0
    return skWeight, width, slant


def _fontSize(style: Style) -> float:
    """Font size in pixels, accepting numbers or CSS length strings."""
    value = style.fontSize
    if isinstance(value, (int, float)) and not isinstance(value, bool):
        return float(value)
    if isinstance(value, str):
        text = value.strip().lower()
        with contextlib.suppress(ValueError):
            return float(text[:-2] if text.endswith("px") else text)
    # CSS initial font-size (medium = 16px), what the browser uses.
    return 16.0


def _component(token: str, scale: float = 1.0) -> float:
    token = token.strip().lower()
    if token.endswith("%"):
        return float(token[:-1]) / 100.0 * scale
    if token.endswith("deg"):
        token = token[:-3]
    return float(token)


def _colorArgs(body: str) -> tuple[list[str], str | None]:
    """Split color function arguments, legacy (commas) or modern (spaces)."""
    if "/" in body:
        main, _, alpha = body.partition("/")
        return main.replace(",", " ").split(), alpha.strip()
    if "," in body:
        items = [item.strip() for item in body.split(",")]
        if len(items) == 4:
            return items[:3], items[3]
        return items, None
    return body.split(), None


def _hslToRgb(hue: float, saturation: float, lightness: float) -> tuple[float, float, float]:
    hue = (hue % 360.0) / 360.0
    saturation = max(0.0, min(saturation, 1.0))
    lightness = max(0.0, min(lightness, 1.0))
    if saturation == 0:
        return lightness, lightness, lightness
    q = (
        lightness * (1 + saturation)
        if lightness < 0.5
        else lightness + saturation - lightness * saturation
    )
    p = 2 * lightness - q

    def channel(t: float) -> float:
        t = t % 1.0
        if t < 1 / 6:
            return p + (q - p) * 6 * t
        if t < 1 / 2:
            return q
        if t < 2 / 3:
            return p + (q - p) * (2 / 3 - t) * 6
        return p

    return channel(hue + 1 / 3), channel(hue), channel(hue - 1 / 3)


def _hwbToRgb(hue: float, white: float, black: float) -> tuple[float, float, float]:
    white = max(0.0, min(white, 1.0))
    black = max(0.0, min(black, 1.0))
    if white + black >= 1:
        gray = white / (white + black)
        return gray, gray, gray
    red, green, blue = _hslToRgb(hue, 1.0, 0.5)
    factor = 1 - white - black
    return red * factor + white, green * factor + white, blue * factor + white


def _clamp01(value: float) -> float:
    return max(0.0, min(value, 1.0))


def _srgbToLinear(value: float) -> float:
    return value / 12.92 if value <= 0.04045 else ((value + 0.055) / 1.055) ** 2.4


def _linearToSrgb(value: float) -> float:
    value = max(value, 0.0)
    return 12.92 * value if value <= 0.0031308 else 1.055 * value ** (1 / 2.4) - 0.055


def _xyzToSrgb(x: float, y: float, z: float) -> tuple[float, float, float]:
    red = 3.2409699419045226 * x - 1.537383177570094 * y - 0.4986107602930034 * z
    green = -0.9692436362808796 * x + 1.8759675015077202 * y + 0.04155505740717559 * z
    blue = 0.05563007969699366 * x - 0.20397695888897652 * y + 1.0569715142428786 * z
    return (
        _clamp01(_linearToSrgb(red)),
        _clamp01(_linearToSrgb(green)),
        _clamp01(_linearToSrgb(blue)),
    )


def _srgbToXyz(red: float, green: float, blue: float) -> tuple[float, float, float]:
    r, g, b = _srgbToLinear(red), _srgbToLinear(green), _srgbToLinear(blue)
    return (
        0.41239079926595934 * r + 0.357584339383878 * g + 0.1804807884018343 * b,
        0.21263900587151027 * r + 0.715168678767756 * g + 0.07219231536073371 * b,
        0.01933081871559182 * r + 0.11919477979462598 * g + 0.9505321522496607 * b,
    )


def _d50ToD65(x: float, y: float, z: float) -> tuple[float, float, float]:
    return (
        0.9554734 * x - 0.0230985 * y + 0.0632593 * z,
        -0.0283697 * x + 1.0099955 * y + 0.0210414 * z,
        0.0123140 * x - 0.0205077 * y + 1.3303659 * z,
    )


def _labToSrgb(lightness: float, a: float, b: float) -> tuple[float, float, float]:
    fy = (lightness + 16) / 116
    fx = fy + a / 500
    fz = fy - b / 200

    def inverse(t: float) -> float:
        cube = t**3
        return cube if cube > 216 / 24389 else (116 * t - 16) / 903.296296

    x, y, z = 0.96422 * inverse(fx), inverse(fy), 0.82521 * inverse(fz)
    return _xyzToSrgb(*_d50ToD65(x, y, z))


def _oklabToSrgb(lightness: float, a: float, b: float) -> tuple[float, float, float]:
    l_ = lightness + 0.3963377774 * a + 0.2158037573 * b
    m_ = lightness - 0.1055613458 * a - 0.0638541728 * b
    s_ = lightness - 0.0894841775 * a - 1.2914855480 * b
    long_, medium, short = l_**3, m_**3, s_**3
    red = 4.0767416621 * long_ - 3.3077115913 * medium + 0.2309699292 * short
    green = -1.2684380046 * long_ + 2.6097574011 * medium - 0.3413193965 * short
    blue = -0.0041960863 * long_ - 0.7034186147 * medium + 1.7076147010 * short
    return (
        _clamp01(_linearToSrgb(red)),
        _clamp01(_linearToSrgb(green)),
        _clamp01(_linearToSrgb(blue)),
    )


def _srgbToOklab(red: float, green: float, blue: float) -> tuple[float, float, float]:
    r, g, b = _srgbToLinear(red), _srgbToLinear(green), _srgbToLinear(blue)
    long_ = 0.4122214708 * r + 0.5363325363 * g + 0.0514459929 * b
    medium = 0.2119034982 * r + 0.6806995451 * g + 0.1073969566 * b
    short = 0.0883024619 * r + 0.2817188376 * g + 0.6299787005 * b
    l_, m_, s_ = long_ ** (1 / 3), medium ** (1 / 3), short ** (1 / 3)
    return (
        0.2104542553 * l_ + 0.7936177850 * m_ - 0.0040720468 * s_,
        1.9779984951 * l_ - 2.4285922050 * m_ + 0.4505937099 * s_,
        0.0259040371 * l_ + 0.7827717662 * m_ - 0.8086757660 * s_,
    )


def _hueToRgb(hue: float) -> tuple[float, float]:
    radians = math.radians(hue)
    return math.cos(radians), math.sin(radians)


def _colorSpaceToSrgb(space: str, values: list[float]) -> tuple[float, float, float] | None:
    if len(values) < 3:
        return None
    first, second, third = values[0], values[1], values[2]
    if space in ("srgb", "display-p3", "a98-rgb", "rec2020", "prophoto-rgb"):
        if space == "srgb":
            return _clamp01(first), _clamp01(second), _clamp01(third)
        matrices = {
            "display-p3": (
                (0.4865709486482162, 0.26566769316909306, 0.1982172852343625),
                (0.2289745640697488, 0.6917385218365064, 0.079286914093745),
                (0.0, 0.04511338185890264, 1.043944368900976),
            ),
            "rec2020": (
                (0.6369580483012914, 0.14461690358620832, 0.1688809751641721),
                (0.2627002120112671, 0.6779980715188708, 0.05930171646986196),
                (0.0, 0.028072693049087428, 1.060985057710791),
            ),
            "a98-rgb": (
                (0.5766690429101305, 0.1855582379065463, 0.1882286462349947),
                (0.29734497525053605, 0.6273635662554661, 0.07529145849399788),
                (0.02703136138641234, 0.07068885253582723, 0.9913375368376388),
            ),
            "prophoto-rgb": (
                (0.7977604896723027, 0.13518583717574031, 0.0313493495815248),
                (0.2880711282292934, 0.7118432178101014, 0.00008565396060525902),
                (0.0, 0.0, 0.8251046025104601),
            ),
        }
        matrix = matrices[space]
        linear = [
            _srgbToLinear(first) if space != "prophoto-rgb" else first,
            _srgbToLinear(second) if space != "prophoto-rgb" else second,
            _srgbToLinear(third) if space != "prophoto-rgb" else third,
        ]
        x = sum(matrix[0][index] * linear[index] for index in range(3))
        y = sum(matrix[1][index] * linear[index] for index in range(3))
        z = sum(matrix[2][index] * linear[index] for index in range(3))
        if space == "prophoto-rgb":
            x, y, z = _d50ToD65(x, y, z)
        return _xyzToSrgb(x, y, z)
    if space in ("xyz", "xyz-d65"):
        return _xyzToSrgb(first, second, third)
    if space == "xyz-d50":
        return _xyzToSrgb(*_d50ToD65(first, second, third))
    if space in ("srgb-linear", "linear-srgb"):
        return (
            _clamp01(_linearToSrgb(first)),
            _clamp01(_linearToSrgb(second)),
            _clamp01(_linearToSrgb(third)),
        )
    return None


def _alphaValue(token: str | None) -> float:
    if token is None:
        return 1.0
    try:
        return _clamp01(_component(token))
    except ValueError:
        return 1.0


_CURRENT_COLOR_FIELDS = (
    "backgroundColor",
    "borderColor",
    "borderTopColor",
    "borderRightColor",
    "borderBottomColor",
    "borderLeftColor",
    "outlineColor",
    "textDecorationColor",
)


def _resolveCurrentColor(style: Style) -> Style:
    """Replace ``currentColor`` on paint fields with the element's color."""
    if not isinstance(style.color, str) or style.color.strip().lower() == "currentcolor":
        return style
    changes: dict[str, Any] = {
        name: style.color
        for name in _CURRENT_COLOR_FIELDS
        if isinstance(getattr(style, name), str)
        and getattr(style, name).strip().lower() == "currentcolor"
    }
    return replace(style, **changes) if changes else style


def _mixColors(
    first: tuple[float, float, float, float],
    second: tuple[float, float, float, float],
    weight: float,
    space: str,
) -> tuple[float, float, float, float]:
    """Interpolate two colors, in OKLab for oklab/oklch and sRGB otherwise."""
    other = 1.0 - weight
    alpha = first[3] * weight + second[3] * other
    if space in ("oklab", "oklch"):
        left = _srgbToOklab(*first[:3])
        right = _srgbToOklab(*second[:3])
        mixed = tuple(left[index] * weight + right[index] * other for index in range(3))
        red, green, blue = _oklabToSrgb(*mixed)
    else:
        red, green, blue = (first[index] * weight + second[index] * other for index in range(3))
    return red, green, blue, alpha


def _parseModernColor(kind: str, body: str) -> tuple[float, float, float, float] | None:
    if kind == "light-dark":
        choices = _splitTopLevel(body, ",")
        if len(choices) != 2:
            return None
        # No color-scheme at parse time: light is the document default.
        return _parseCssColor(choices[0])
    if kind == "color-mix":
        match = re.match(r"\s*in\s+([a-z0-9-]+)\s*,", body, re.IGNORECASE)
        if match is None:
            return None
        space = match.group(1).lower()
        parts = _splitTopLevel(body[match.end() :], ",")
        if len(parts) != 2:
            return None
        parsed: list[tuple[tuple[float, float, float, float] | None, float | None]] = []
        for part in parts:
            text = part.strip()
            percent = None
            tokens = text.rsplit(" ", 1)
            if len(tokens) == 2 and tokens[1].endswith("%"):
                with contextlib.suppress(ValueError):
                    percent = float(tokens[1][:-1])
                    text = tokens[0]
            parsed.append((_parseCssColor(text), percent))
        firstColor, firstPercent = parsed[0]
        secondColor, secondPercent = parsed[1]
        if firstColor is None or secondColor is None:
            return None
        if firstPercent is None and secondPercent is None:
            firstPercent = secondPercent = 50.0
        elif firstPercent is None:
            firstPercent = 100.0 - (secondPercent or 50.0)
        elif secondPercent is None:
            secondPercent = 100.0 - firstPercent
        firstWeight = 0.0 if firstPercent is None else firstPercent
        secondWeight = 0.0 if secondPercent is None else secondPercent
        total = firstWeight + secondWeight
        if total <= 0:
            return None
        return _mixColors(firstColor, secondColor, firstWeight / total, space)
    if kind == "color":
        parts, alphaToken = _colorArgs(body)
        if len(parts) < 4:
            return None
        space = parts[0].strip().lower()
        values = [_component(part) for part in parts[1:4]]
        rgb = _colorSpaceToSrgb(space, values)
        if rgb is None:
            return None
        return (*rgb, _alphaValue(alphaToken))

    parts, alphaToken = _colorArgs(body)
    if len(parts) != 3:
        return None
    alpha = _alphaValue(alphaToken)
    if kind in ("lab", "lch"):
        lightness = _component(parts[0], 100)
        if kind == "lab":
            a = _component(parts[1], 125)
            b = _component(parts[2], 125)
        else:
            chroma = _component(parts[1], 150)
            cos, sin = _hueToRgb(_component(parts[2]))
            a, b = chroma * cos, chroma * sin
        return (*_labToSrgb(lightness, a, b), alpha)
    lightness = _component(parts[0])
    if kind == "oklab":
        a = _component(parts[1], 0.4)
        b = _component(parts[2], 0.4)
    else:
        chroma = _component(parts[1], 0.4)
        cos, sin = _hueToRgb(_component(parts[2]))
        a, b = chroma * cos, chroma * sin
    return (*_oklabToSrgb(lightness, a, b), alpha)


def _parseCssColor(value: str) -> tuple[float, float, float, float] | None:
    """Parse a CSS color: hex, named, rgb(), hsl(), hwb(), lab() or oklch()."""
    text = value.strip().lower()
    if text.startswith("#"):
        digits = text[1:]
        if len(digits) in (3, 4):
            digits = "".join(char * 2 for char in digits)
        if len(digits) == 6:
            digits += "ff"
        if len(digits) != 8:
            return None
        try:
            red, green, blue, alpha = (
                int(digits[index : index + 2], 16) / 255.0 for index in (0, 2, 4, 6)
            )
        except ValueError:
            return None
        return red, green, blue, alpha
    named = _NAMED_COLORS.get(text)
    if named is not None:
        return named[0] / 255, named[1] / 255, named[2] / 255, named[3] / 255
    match = re.fullmatch(r"(rgba?|hsla?|hwb)\((.*)\)", text)
    if match is None:
        modern = re.fullmatch(
            r"(lab|lch|oklab|oklch|color|color-mix|light-dark)\((.*)\)", text, re.DOTALL
        )
        if modern is not None:
            return _parseModernColor(modern.group(1), modern.group(2))
        return None
    kind, body = match.group(1), match.group(2)
    parts, alphaToken = _colorArgs(body)
    if len(parts) != 3:
        return None
    alpha = 1.0
    if alphaToken is not None:
        try:
            alpha = max(0.0, min(_component(alphaToken), 1.0))
        except ValueError:
            return None
    try:
        if kind.startswith("rgb"):
            red, green, blue = (max(0.0, min(_component(part, 255) / 255.0, 1.0)) for part in parts)
        elif kind.startswith("hsl"):
            red, green, blue = _hslToRgb(
                _component(parts[0]), _component(parts[1]), _component(parts[2])
            )
        else:
            red, green, blue = _hwbToRgb(
                _component(parts[0]), _component(parts[1]), _component(parts[2])
            )
    except ValueError:
        return None
    return red, green, blue, alpha


@dataclass
class _Node:
    kind: str
    props: dict[str, Any] = field(default_factory=dict)
    children: list[Any] = field(default_factory=list)
    frame: Frame = field(default_factory=lambda: Frame(0, 0, 0, 0))
    text: str = ""
    # Weak, so a tree has no parent/child cycle and is freed by refcount.
    _parent: weakref.ReferenceType[_Node] | None = None
    scrollX: float = 0.0
    scrollY: float = 0.0

    @property
    def parent(self) -> _Node | None:
        return self._parent() if self._parent is not None else None

    @parent.setter
    def parent(self, value: _Node | None) -> None:
        self._parent = weakref.ref(value) if value is not None else None


@dataclass
class _Animation:
    node: _Node
    prop: str
    start: float
    duration: float
    fromValue: Any
    toValue: Any
    discrete: bool = False
    delay: float = 0.0
    easing: str = "ease"


class _SvgCanvas:
    """SVG canvas adapter: Skia SVGCanvas drops content inside saveLayer."""

    def __init__(self, target: Any) -> None:
        self.target = target

    def saveLayer(self, _bounds: Any, _paint: Any) -> int:
        return int(self.target.save())

    def __getattr__(self, name: str) -> Any:
        return getattr(self.target, name)


_FONT_CACHE: dict[tuple[Any, ...], Any] = {}
_TYPEFACE_CACHE: dict[tuple[Any, ...], Any] = {}


class SkiaBackend:
    """Ruo host backend that paints with Skia."""

    name = "skia"

    def __init__(self, theme: Theme = DEFAULT_THEME, defaultTransition: float = 0.0) -> None:
        self.theme = theme
        self.defaultTransition = max(defaultTransition, 0.0)
        self._scale = 1.0
        self._surface: Any = None
        self._surfaceSize: tuple[int, int] = (0, 0)
        self._damage: list[Frame] = []
        self._fullDamage = True
        self._paintClip: Frame | None = None
        self._paintScroll: tuple[float, float] = (0.0, 0.0)
        self._scrollX = 0.0
        self._scrollY = 0.0
        self._documentExtent = Size(0, 0)
        self._documentScrollbarStyle = Style()
        self._lastViewport: tuple[float, float] = (0, 0)
        self._animations: dict[int, dict[str, _Animation]] = {}
        self._animated: dict[int, dict[str, Any]] = {}
        self._filterStack: list[list[Filter]] = []
        self._keyframes: dict[str, Any] = {}
        self._cssAnimations: dict[int, list[_CssAnimation]] = {}
        self._cssAnimated: dict[int, dict[str, Any]] = {}
        self._imageCache: dict[tuple[str, int, int], Any] = {}
        self._svgImageSources: list[str | None] | None = None
        self._textCache: dict[tuple[Any, ...], list[str]] = {}
        self._measureCtx: Any = None
        self._measureReady = False
        # Shared across backends: Skia typeface creation is expensive
        # (fontconfig), and every instance would otherwise pay it again.
        self._fontCache = _FONT_CACHE
        self._typefaceCache = _TYPEFACE_CACHE
        # family -> [(font file, unicode ranges)] for @font-face unicode-range.
        self._fontFaces: dict[str, list[tuple[str, tuple[tuple[int, int], ...]]]] = {}
        self._hoveredNode: Any = None
        self._pressedNode: Any = None
        self._pointerTarget: Any = None
        self._focusedNode: Any = None
        self._viewTransition: dict[str, Any] | None = None
        # Animation/transition events awaiting dispatch by the GTK pump.
        self._animationEvents: list[tuple[_Node, Any]] = []
        self.textMeasurer: Callable[[str, Style, float], Size] | None = None

    # -- tree ---------------------------------------------------------------

    def createInstance(self, kind: str, props: Mapping[str, Any]) -> _Node:
        from ruo.host import hostFactory

        factory = hostFactory(kind)
        if factory is not None:
            # A plugin renders this kind: it must return a Skia node.
            custom = factory(dict(props))
            if not isinstance(custom, _Node):
                raise TypeError(
                    f"host component {kind!r} must build a Skia node, got {type(custom).__name__}"
                )
            self._ensureCssAnimation(custom)
            return custom
        node = _Node(kind=kind, props=dict(props))
        self._ensureCssAnimation(node)
        return node

    def updateInstance(
        self, node: _Node, props: Mapping[str, Any], previous: Mapping[str, Any]
    ) -> None:
        newProps = dict(props)
        if newProps == dict(previous):
            return
        self._startTransitions(node, previous.get("style"), newProps.get("style"))
        # Backend-only state (focus, caret) uses "_" keys and survives updates.
        internal = {key: value for key, value in node.props.items() if key.startswith("_")}
        node.props = {**newProps, **internal}
        # A custom host node can react to its new props (plugin hook).
        updater = getattr(node, "update", None)
        if callable(updater):
            updater(newProps)
        self._ensureCssAnimation(node)
        self._invalidate(self._paintBounds(node))

    def appendChild(self, parent: _Node, child: Any) -> None:
        oldParent = getattr(child, "parent", None)
        if isinstance(child, _Node):
            self._invalidate(self._paintBounds(child))
        if isinstance(oldParent, _Node) and child in oldParent.children:
            oldParent.children.remove(child)
        if child in parent.children:
            parent.children.remove(child)
        parent.children.append(child)
        if isinstance(child, _Node):
            child.parent = parent

    def removeChild(self, parent: _Node, child: Any) -> None:
        if isinstance(child, _Node):
            self._invalidate(self._paintBounds(child))
            for transitionAnimation in self._animations.get(id(child), {}).values():
                self._emitTransitionCancel(transitionAnimation)
            for cssAnimation in self._cssAnimations.get(id(child), ()):
                self._emitAnimationCancel(cssAnimation)
            self._animations.pop(id(child), None)
            self._animated.pop(id(child), None)
            self._cssAnimations.pop(id(child), None)
            self._cssAnimated.pop(id(child), None)
        if child in parent.children:
            parent.children.remove(child)
        if isinstance(child, _Node):
            child.parent = None

    def createText(self, text: str) -> _Node:
        return _Node(kind="#text", text=text)

    def updateText(self, node: _Node, text: str) -> None:
        node.text = text
        self._invalidate(self._paintBounds(node))

    def setFrame(self, node: Any, frame: Frame) -> None:
        if isinstance(node, _Node) and node.frame != frame:
            previous = self._paintBounds(node)
            node.frame = frame
            self._invalidate(previous)
            self._invalidate(self._paintBounds(node))

    def measureImage(self, src: str) -> Size | None:
        """Intrinsic size of an image source, when it can be determined."""
        text = str(src).strip()
        if _isSvgSource(text):
            markup = _readSourceText(text)
            return None if markup is None else _svgIntrinsicSize(markup)
        if skia is None:
            return None
        data = readSourceBytes(text)
        if data is None:
            return None
        image = skia.Image.MakeFromEncoded(skia.Data.MakeWithCopy(data))
        if image is None:
            return None
        return Size(float(image.width()), float(image.height()))

    # -- damage tracking ----------------------------------------------------

    def _invalidate(self, frame: Frame | None) -> None:
        """Mark a region as needing repaint."""
        if self._fullDamage:
            return
        if frame is None or frame.width <= 0 or frame.height <= 0:
            self._fullDamage = True
            self._damage.clear()
            return
        self._damage.append(frame)

    def _paintBounds(self, node: _Node) -> Frame:
        """The area a node can paint: frame, transformed corners and shadows."""
        frame = node.frame
        style = self._style(node)
        transforms = _resolveTransforms(_parseTransforms(style.transform), frame)
        if transforms:
            centerX, centerY = _transformOrigin(style.transformOrigin, frame)
            matrix = _transformMatrix(transforms, centerX, centerY)

            def mapped(rect: Frame) -> Frame:
                corners = [
                    _applyPoint(matrix, rect.x, rect.y),
                    _applyPoint(matrix, rect.x + rect.width, rect.y),
                    _applyPoint(matrix, rect.x, rect.y + rect.height),
                    _applyPoint(matrix, rect.x + rect.width, rect.y + rect.height),
                ]
                xs = [point[0] for point in corners]
                ys = [point[1] for point in corners]
                return Frame(min(xs), min(ys), max(xs) - min(xs), max(ys) - min(ys))

        else:

            def mapped(rect: Frame) -> Frame:
                return rect

        bounds = mapped(frame)
        for shadow in _parseShadows(style.boxShadow):
            if shadow.inset:
                continue
            reach = shadow.spread + shadow.blur
            bounds = _union(
                bounds,
                mapped(
                    Frame(
                        frame.x + shadow.offsetX - reach,
                        frame.y + shadow.offsetY - reach,
                        frame.width + 2 * reach,
                        frame.height + 2 * reach,
                    )
                ),
            )
        return bounds

    def takeDamage(self) -> list[Frame] | None:
        """Return pending damage rects, or ``None`` when everything is dirty."""
        if self._fullDamage:
            return None
        damage = self._damage
        self._damage = []
        return damage

    def resetDamage(self) -> None:
        """Forget pending damage after the host painted a full frame."""
        self._fullDamage = False
        self._damage.clear()

    def invalidate(self, node: _Node) -> None:
        """Mark a node's area dirty after a direct prop mutation."""
        self._invalidate(self._paintBounds(node))

    def measureBaseline(self, text: str, style: Style, maxWidth: float) -> tuple[float, float]:
        """(ascent, descent) of the text, in CSS pixels."""
        del text, maxWidth
        if skia is not None:
            metrics = self._font(style).getMetrics()
            return -metrics.fAscent, metrics.fDescent
        ctx = self._measureContext()
        if ctx is not None:
            self._selectCairoFont(ctx, style)
            ascent, descent = ctx.font_extents()[:2]
            return ascent, descent
        size = _fontSize(style)
        return size * 0.8, size * 0.2

    def _selectCairoFont(self, ctx: Any, style: Style) -> int:
        """Configure a Cairo context with the font of *style*; return its weight."""
        import cairo

        weight = (
            cairo.FONT_WEIGHT_BOLD
            if str(style.fontWeight).lower() in {"bold", "700", "600", "semibold"}
            else cairo.FONT_WEIGHT_NORMAL
        )
        ctx.select_font_face(self._family(style), cairo.FONT_SLANT_NORMAL, weight)
        ctx.set_font_size(_fontSize(style))
        ctx.set_font_options(self._cairoFontOptions(cairo))
        return weight

    def measureText(self, text: str, style: Style, maxWidth: float) -> Size:
        if self.textMeasurer is not None:
            # A host (e.g. the GSK path) can supply the engine it paints with,
            # so the width layout reserves matches the rendered text.
            return self.textMeasurer(text, style, maxWidth)
        fontSize = _fontSize(style)
        rawLineHeight = style.lineHeight
        lineHeight = (
            float(rawLineHeight) if isinstance(rawLineHeight, (int, float)) else fontSize * 1.4
        )
        if skia is not None:
            # Measure with the same shaper the Skia renderer draws with, so a
            # line that fits during layout also fits when painted.
            font = self._font(style)
            lines = _textLines(text, maxWidth, font.measureText, style)
            width = max((font.measureText(line) for line in lines), default=0.0)
            clamp = style.lineClamp
            visible = max(len(lines), 1)
            if isinstance(clamp, int) and clamp > 0:
                visible = min(visible, clamp)
            return Size(width, visible * lineHeight)
        return self.measureTextCairo(text, style, maxWidth)

    def measureTextCairo(self, text: str, style: Style, maxWidth: float) -> Size:
        """Measure with Cairo's toy text API, the engine the bitmap path paints with."""
        fontSize = _fontSize(style)
        rawLineHeight = style.lineHeight
        lineHeight = (
            float(rawLineHeight) if isinstance(rawLineHeight, (int, float)) else fontSize * 1.4
        )
        ctx = self._measureContext()
        if ctx is not None:
            self._selectCairoFont(ctx, style)
            lines = _textLines(
                text, maxWidth, lambda value: ctx.text_extents(value).x_advance, style
            )
            width = max((ctx.text_extents(line).x_advance for line in lines), default=0.0)
            if maxWidth > 0:
                width = min(width, maxWidth)
            clamp = style.lineClamp
            visible = max(len(lines), 1)
            if isinstance(clamp, int) and clamp > 0:
                visible = min(visible, clamp)
            return Size(width, visible * lineHeight)
        charWidth = fontSize * 0.56
        width = len(text) * charWidth
        lineCount = 1
        if maxWidth > 0 and width > maxWidth:
            lineCount = max(1, math.ceil(width / maxWidth))
            width = maxWidth
        return Size(width, lineCount * lineHeight)

    def _measureContext(self) -> Any:
        if self._measureReady:
            return self._measureCtx
        self._measureReady = True
        try:
            import cairo

            surface = cairo.ImageSurface(cairo.FORMAT_ARGB32, 1, 1)
            self._measureCtx = cairo.Context(surface)
        except Exception:  # pragma: no cover - depends on system libs
            self._measureCtx = None
        return self._measureCtx

    # -- rendering ----------------------------------------------------------

    def renderPng(self, node: _Node, width: int, height: int, scale: float = 1.0) -> bytes:
        """Render the tree to PNG bytes at *scale* device pixels per CSS pixel."""
        scale = max(float(scale), 0.5)
        self._scale = scale
        self._lastViewport = (width, height)
        self._paintScroll = (0.0, 0.0)
        if skia is not None:
            surface = skia.Surface(int(width * scale), int(height * scale))
            canvas = surface.getCanvas()
            canvas.scale(scale, scale)
            canvas.clear(self._skColor("#09090B"))
            self._drawNode(canvas, node)
            self._drawDocumentScrollbarSkia(canvas, width, height)
            self._drawViewTransitionSkia(canvas, width, height)
            image = surface.makeImageSnapshot()
            data = image.encodeToData()
            if data is None:
                raise RuntimeError("failed to encode Skia image")
            return bytes(data)
        return self._renderPngCairo(node, width, height, scale)

    def renderPdf(
        self,
        node: _Node,
        width: int,
        height: int,
        page: Mapping[str, str] | None = None,
    ) -> bytes:
        """Render the tree to PDF bytes, honouring ``@page`` size and margins."""
        if skia is None:
            raise RuntimeError("PDF rendering requires skia-python")
        page = page or {}
        pageWidth, pageHeight = _pageSize(page.get("size"), width, height)
        top, right, bottom, left = _pageMargins(page.get("margin"))
        contentWidth = max(pageWidth - left - right, 1.0)
        contentHeight = max(pageHeight - top - bottom, 1.0)
        self._scale = 1.0
        self._lastViewport = (contentWidth, contentHeight)
        self._paintScroll = (0.0, 0.0)

        stream = skia.DynamicMemoryWStream()
        document = skia.PDF.MakeDocument(stream)
        canvas = document.beginPage(pageWidth, pageHeight)
        canvas.clear(skia.ColorWHITE)
        canvas.save()
        canvas.translate(left, top)
        canvas.clipRect(skia.Rect.MakeWH(contentWidth, contentHeight))
        self._drawNode(canvas, node)
        canvas.restore()
        document.endPage()
        document.close()
        stream.flush()
        output = bytearray(stream.bytesWritten())
        stream.copyTo(output)
        return bytes(output)

    def renderSvg(self, node: _Node, width: int, height: int) -> bytes:
        """Render the tree to vector SVG bytes at CSS-pixel dimensions."""
        if skia is None:
            raise RuntimeError("SVG rendering requires skia-python")

        self._scale = 1.0
        self._lastViewport = (width, height)
        self._paintScroll = (0.0, 0.0)
        stream = skia.DynamicMemoryWStream()
        canvas = skia.SVGCanvas.Make(skia.Rect.MakeWH(width, height), stream)
        svgCanvas = _SvgCanvas(canvas)
        sources: list[str | None] = []
        self._svgImageSources = sources
        try:
            self._drawNode(svgCanvas, node)
            self._drawDocumentScrollbarSkia(svgCanvas, width, height)
            canvas.flush()
            del svgCanvas
            del canvas
            stream.flush()
            output = bytearray(stream.bytesWritten())
            stream.copyTo(output)
            svg = bytes(output).decode("utf-8")
            return _restoreInlineSvgs(svg, sources).encode("utf-8")
        finally:
            self._svgImageSources = None
            stream.flush()

    def renderPixels(
        self, node: _Node, width: int, height: int, scale: float = 1.0
    ) -> tuple[bytes, int, int]:
        """Render the whole tree to raw premultiplied BGRA pixels.

        Returns ``(pixels, pixelWidth, pixelHeight)`` ready for a
        ``Gdk.MemoryTexture`` upload. Requires cairo.
        """
        self._surface = None
        self._surfaceSize = (0, 0)
        self._fullDamage = True
        self._damage.clear()
        result = self.renderPixelsIncremental(node, width, height, scale)
        if result is None:  # pragma: no cover - a fresh surface always paints
            raise RuntimeError("failed to render the initial frame")
        return result

    def renderPixelsIncremental(
        self, node: _Node, width: int, height: int, scale: float = 1.0
    ) -> tuple[bytes, int, int] | None:
        """Paint only the damaged regions onto a persistent surface.

        Returns ``(pixels, pixelWidth, pixelHeight)``, or ``None`` when
        nothing changed since the previous frame. Requires cairo.
        """
        import cairo

        scale = max(float(scale), 0.5)
        self._scale = scale
        self._lastViewport = (width, height)
        pixelWidth = max(int(width * scale), 1)
        pixelHeight = max(int(height * scale), 1)
        if self._viewTransition is not None:
            self._fullDamage = True
        if self._surface is None or self._surfaceSize != (pixelWidth, pixelHeight):
            self._surface = cairo.ImageSurface(cairo.FORMAT_ARGB32, pixelWidth, pixelHeight)
            self._surfaceSize = (pixelWidth, pixelHeight)
            self._fullDamage = True
            self._damage.clear()

        ctx = cairo.Context(self._surface)
        ctx.scale(scale, scale)
        self._paintClip = None
        scroll = self._scrollY
        scrollX = self._scrollX
        self._paintScroll = (scrollX, scroll)
        if self._fullDamage:
            ctx.set_operator(cairo.OPERATOR_CLEAR)
            ctx.paint()
            ctx.set_operator(cairo.OPERATOR_OVER)
            ctx.save()
            ctx.translate(-scrollX, -scroll)
            self._drawNodeCairo(ctx, node)
            ctx.restore()
            self._drawDocumentScrollbarCairo(ctx, width, height)
            self._fullDamage = False
        else:
            damage = self._coalesceDamage(width, height)
            area = sum(rect.width * rect.height for rect in damage)
            if not damage:
                return None
            if area >= 0.6 * width * height:
                ctx.set_operator(cairo.OPERATOR_CLEAR)
                ctx.paint()
                ctx.set_operator(cairo.OPERATOR_OVER)
                ctx.save()
                ctx.translate(0, -scroll)
                self._drawNodeCairo(ctx, node)
                ctx.restore()
                self._drawDocumentScrollbarCairo(ctx, width, height)
            else:
                for rect in damage:
                    ctx.save()
                    ctx.rectangle(rect.x, rect.y, rect.width, rect.height)
                    ctx.clip()
                    ctx.set_operator(cairo.OPERATOR_CLEAR)
                    ctx.paint()
                    ctx.set_operator(cairo.OPERATOR_OVER)
                    ctx.translate(0, -scroll)
                    self._paintClip = Frame(rect.x, rect.y + scroll, rect.width, rect.height)
                    self._drawNodeCairo(ctx, node)
                    self._paintClip = None
                    self._drawDocumentScrollbarCairo(ctx, width, height)
                    ctx.restore()
        self._drawViewTransitionCairo(ctx)
        self._damage.clear()
        self._surface.flush()
        return bytes(self._surface.get_data()), pixelWidth, pixelHeight

    def setScroll(self, y: float, x: float | None = None) -> None:
        """Translate the document by *y* (and optionally *x*) pixels; forces a full repaint."""
        newX = self._scrollX if x is None else x
        if y != self._scrollY or newX != self._scrollX:
            self._scrollY = y
            self._scrollX = newX
            self._fullDamage = True
            self._damage.clear()

    def captureViewTransition(self, node: _Node, width: int, height: int) -> bytes | None:
        """PNG snapshot of the current tree, used as the outgoing view."""
        try:
            return self.renderPng(node, max(int(width), 1), max(int(height), 1))
        except Exception:
            return None

    def startViewTransition(
        self,
        outgoing: bytes,
        incoming: bytes | None = None,
        timing: Mapping[str, Any] | None = None,
    ) -> None:
        """Crossfade from an outgoing PNG to the live tree (and an incoming PNG)."""
        if skia is None:
            return
        oldImage = skia.Image.MakeFromEncoded(skia.Data.MakeWithCopy(outgoing))
        if oldImage is None:
            return
        newImage = (
            skia.Image.MakeFromEncoded(skia.Data.MakeWithCopy(incoming))
            if incoming is not None
            else None
        )
        timing = timing or {}

        def surface(png: bytes | None) -> Any:
            if png is None:
                return None
            with contextlib.suppress(Exception):
                import io

                import cairo

                return cairo.ImageSurface.create_from_png(io.BytesIO(png))
            return None

        self._viewTransition = {
            "image": oldImage,
            "new": newImage,
            "surface": surface(outgoing),
            "newSurface": surface(incoming),
            "start": time.monotonic(),
            "duration": max(float(timing.get("duration", 0.25)), 0.01),
            "oldOpacity": max(0.0, min(float(timing.get("oldOpacity", 1.0)), 1.0)),
            "newOpacity": max(0.0, min(float(timing.get("newOpacity", 1.0)), 1.0)),
        }
        self._fullDamage = True

    def _viewTransitionProgress(self, now: float | None = None) -> float | None:
        active = self._viewTransition
        if active is None:
            return None
        elapsed = (time.monotonic() if now is None else now) - active["start"]
        if elapsed >= active["duration"]:
            self._viewTransition = None
            return None
        return float(max(0.0, min(elapsed / float(active["duration"]), 1.0)))

    def _drawViewTransitionGsk(self, snapshot: Any, width: float, height: float) -> bool:
        """Draw the outgoing view transition frame into a Gtk.Snapshot."""
        active = self._viewTransition
        if active is None:
            return False
        progress = self._viewTransitionProgress()
        if progress is None:
            return False
        texture = active.get("texture")
        if texture is None:
            data = active["image"].encodeToData()
            if data is None:
                return False
            import gi

            gi.require_version("Gdk", "4.0")
            gi.require_version("Graphene", "1.0")
            from gi.repository import Gdk, GLib, Graphene

            texture = Gdk.Texture.new_from_bytes(GLib.Bytes.new(bytes(data)))
            active["texture"] = texture
        alpha = active["oldOpacity"] * (1.0 - _ease(progress))
        if alpha <= 0:
            return True
        from gi.repository import Graphene

        snapshot.push_opacity(alpha)
        snapshot.append_texture(texture, Graphene.Rect().init(0, 0, width, height))
        snapshot.pop()
        return True

    def _drawViewTransitionSkia(self, canvas: Any, width: float, height: float) -> None:
        progress = self._viewTransitionProgress()
        active = self._viewTransition
        if progress is None or active is None:
            return
        eased = _ease(progress)
        incomingAlpha = active["newOpacity"] * eased
        outgoingAlpha = active["oldOpacity"] * (1.0 - eased)
        destination = skia.Rect.MakeWH(width, height)
        if incomingAlpha > 0 and active["new"] is not None:
            canvas.drawImageRect(
                active["new"],
                destination,
                skia.SamplingOptions(),
                skia.Paint(Alphaf=incomingAlpha),
            )
        if outgoingAlpha > 0:
            canvas.drawImageRect(
                active["image"],
                destination,
                skia.SamplingOptions(),
                skia.Paint(Alphaf=outgoingAlpha),
            )

    def _drawViewTransitionCairo(self, ctx: Any) -> None:
        progress = self._viewTransitionProgress()
        active = self._viewTransition
        if progress is None or active is None:
            return
        eased = _ease(progress)
        for surface, alpha in (
            (active.get("newSurface"), active["newOpacity"] * eased),
            (active.get("surface"), active["oldOpacity"] * (1.0 - eased)),
        ):
            if surface is None or alpha <= 0:
                continue
            ctx.save()
            ctx.identity_matrix()
            ctx.set_source_surface(surface, 0, 0)
            ctx.paint_with_alpha(alpha)
            ctx.restore()

    def _scrollPort(self, node: _Node) -> Frame:
        """The nearest scrollable ancestor box, or the window viewport."""
        item = node.parent
        top: _Node | None = node
        while item is not None:
            style = self._style(item)
            clipX = style.overflowX if style.overflowX is not None else style.overflow
            clipY = style.overflowY if style.overflowY is not None else style.overflow
            values = {"hidden", "scroll", "auto", "clip"}
            if clipX in values or clipY in values:
                return item.frame
            top = item
            item = item.parent
        width, height = self._lastViewport
        if width <= 0 or height <= 0:
            return top.frame if top is not None else node.frame
        return Frame(0, 0, width, height)

    def _contentExtent(self, node: _Node) -> Size:
        """The extent of a container's descendants, relative to its origin."""
        return _contentExtent(node)

    def scrollBy(self, node: _Node, dx: float, dy: float) -> bool:
        """Scroll a container by a delta, clamped to its content.

        Returns whether the offset changed.
        """
        content = self._contentExtent(node)
        maxX = max(content.width - node.frame.width, 0.0)
        maxY = max(content.height - node.frame.height, 0.0)
        newX = min(max(node.scrollX + dx, 0.0), maxX)
        newY = min(max(node.scrollY + dy, 0.0), maxY)
        if newX == node.scrollX and newY == node.scrollY:
            return False
        node.scrollX = newX
        node.scrollY = newY
        self._invalidate(self._paintBounds(node))
        return True

    def snapScroll(self, node: _Node) -> bool:
        """Snap a container's scroll offset to its children's snap points."""
        style = self._style(node)
        snapType = (style.scrollSnapType or "").lower()
        if not snapType or snapType == "none":
            return False
        children = [
            (child.frame, self._style(child).scrollSnapAlign)
            for child in node.children
            if isinstance(child, _Node)
        ]
        content = self._contentExtent(node)
        maxX = max(content.width - node.frame.width, 0.0)
        maxY = max(content.height - node.frame.height, 0.0)
        changed = False
        if "x" in snapType or "inline" in snapType:
            threshold = None if "mandatory" in snapType else node.frame.width / 3
            newX = _snapOffset(node.scrollX, _snapTargets(node.frame, children, "x"), threshold)
            newX = min(max(newX, 0.0), maxX)
            if newX != node.scrollX:
                node.scrollX = newX
                changed = True
        if "y" in snapType or "block" in snapType or "mandatory" in snapType:
            threshold = None if "mandatory" in snapType else node.frame.height / 3
            newY = _snapOffset(node.scrollY, _snapTargets(node.frame, children, "y"), threshold)
            newY = min(max(newY, 0.0), maxY)
            if newY != node.scrollY:
                node.scrollY = newY
                changed = True
        if changed:
            self._invalidate(self._paintBounds(node))
        return changed

    def setDocumentExtent(self, extent: Size) -> None:
        """Tell the painter the full content size, for the document scrollbar."""
        if extent == self._documentExtent:
            return
        self._documentExtent = extent
        width, height = self._lastViewport
        if width > 0 and height > 0:
            if extent.height > height:
                self._invalidate(Frame(max(width - 8, 0), 0, 8, height))
            if extent.width > width:
                self._invalidate(Frame(0, max(height - 8, 0), width, 8))

    def _fillScrollbarCairo(self, ctx: Any, bar: Scrollbar, style: Style | None = None) -> None:
        scrollbarStyle = style or Style()
        thumbColor, trackColor, thumbAlpha, trackAlpha = _scrollbarColors(scrollbarStyle)
        customRadius = _scrollbarRadius(scrollbarStyle)
        for frame, color, alpha in (
            (bar.track, trackColor, trackAlpha),
            (bar.thumb, thumbColor, thumbAlpha),
        ):
            red, green, blue, colorAlpha = self._cairoColor(color, alpha)
            ctx.set_source_rgba(red, green, blue, colorAlpha)
            radius = min(frame.width, frame.height) / 2 if customRadius is None else customRadius
            self._roundedRect(ctx, frame.x, frame.y, frame.width, frame.height, radius)
            ctx.fill()

    def _drawDocumentScrollbarCairo(self, ctx: Any, width: float, height: float) -> None:
        scrollbarStyle = self._documentScrollbarStyle
        thickness = _scrollbarThickness(scrollbarStyle)
        if thickness <= 0:
            return
        bar = _scrollbar(
            Frame(width - thickness - 2, 2, thickness, height - 4),
            self._documentExtent.height,
            height,
            self._scrollY,
        )
        if bar is not None:
            self._fillScrollbarCairo(ctx, bar, scrollbarStyle)
        bar = _scrollbar(
            Frame(2, height - thickness - 2, width - 4, thickness),
            self._documentExtent.width,
            width,
            self._scrollX,
            "x",
        )
        if bar is not None:
            self._fillScrollbarCairo(ctx, bar, scrollbarStyle)

    def _drawNodeScrollbarCairo(self, ctx: Any, node: _Node) -> None:
        style = self._style(node)
        clipX = style.overflowX if style.overflowX is not None else style.overflow
        clipY = style.overflowY if style.overflowY is not None else style.overflow
        if clipX not in {"scroll", "auto"} and clipY not in {"scroll", "auto"}:
            return
        frame = node.frame
        content = self._contentExtent(node)
        thickness = _scrollbarThickness(style)
        if thickness <= 0:
            return
        if clipY in {"scroll", "auto"}:
            bar = _scrollbar(
                Frame(
                    frame.x + frame.width - thickness - 2,
                    frame.y + 2,
                    thickness,
                    frame.height - 4,
                ),
                content.height,
                frame.height,
                node.scrollY,
            )
            if bar is not None:
                self._fillScrollbarCairo(ctx, bar, style)
        if clipX in {"scroll", "auto"}:
            bar = _scrollbar(
                Frame(
                    frame.x + 2,
                    frame.y + frame.height - thickness - 2,
                    frame.width - 4,
                    thickness,
                ),
                content.width,
                frame.width,
                node.scrollX,
                "x",
            )
            if bar is not None:
                self._fillScrollbarCairo(ctx, bar, style)

    def _fillScrollbarSkia(self, canvas: Any, bar: Scrollbar, style: Style | None = None) -> None:
        if skia is None:
            return
        scrollbarStyle = style or Style()
        thumbColor, trackColor, thumbAlpha, trackAlpha = _scrollbarColors(scrollbarStyle)
        customRadius = _scrollbarRadius(scrollbarStyle)
        for frame, color, alpha in (
            (bar.track, trackColor, trackAlpha),
            (bar.thumb, thumbColor, thumbAlpha),
        ):
            paint = skia.Paint(
                AntiAlias=True,
                Color=self._skColor(color, alpha),
            )
            # Keep pill scrollbars by default; `scrollbarRadius` overrides both axes.
            if customRadius is None:
                radiusX = radiusY = min(frame.width, frame.height) / 2
            else:
                radiusX = radiusY = customRadius
            canvas.drawRRect(
                skia.RRect.MakeRectXY(
                    skia.Rect.MakeXYWH(frame.x, frame.y, frame.width, frame.height),
                    radiusX,
                    radiusY,
                ),
                paint,
            )

    def _drawDocumentScrollbarSkia(self, canvas: Any, width: float, height: float) -> None:
        scrollbarStyle = self._documentScrollbarStyle
        thickness = _scrollbarThickness(scrollbarStyle)
        if thickness <= 0:
            return
        bar = _scrollbar(
            Frame(width - thickness - 2, 2, thickness, height - 4),
            self._documentExtent.height,
            height,
            self._scrollY,
        )
        if bar is not None:
            self._fillScrollbarSkia(canvas, bar, scrollbarStyle)
        bar = _scrollbar(
            Frame(2, height - thickness - 2, width - 4, thickness),
            self._documentExtent.width,
            width,
            self._scrollX,
            "x",
        )
        if bar is not None:
            self._fillScrollbarSkia(canvas, bar, scrollbarStyle)

    def _drawNodeScrollbarSkia(self, canvas: Any, node: _Node) -> None:
        style = self._style(node)
        clipX = style.overflowX if style.overflowX is not None else style.overflow
        clipY = style.overflowY if style.overflowY is not None else style.overflow
        if clipX not in {"scroll", "auto"} and clipY not in {"scroll", "auto"}:
            return
        frame = node.frame
        content = self._contentExtent(node)
        thickness = _scrollbarThickness(style)
        if thickness <= 0:
            return
        if clipY in {"scroll", "auto"}:
            bar = _scrollbar(
                Frame(
                    frame.x + frame.width - thickness - 2,
                    frame.y + 2,
                    thickness,
                    frame.height - 4,
                ),
                content.height,
                frame.height,
                node.scrollY,
            )
            if bar is not None:
                self._fillScrollbarSkia(canvas, bar, style)
        if clipX in {"scroll", "auto"}:
            bar = _scrollbar(
                Frame(
                    frame.x + 2,
                    frame.y + frame.height - thickness - 2,
                    frame.width - 4,
                    thickness,
                ),
                content.width,
                frame.width,
                node.scrollX,
                "x",
            )
            if bar is not None:
                self._fillScrollbarSkia(canvas, bar, style)

    # -- transitions --------------------------------------------------------

    def _startTransitions(self, node: _Node, previous: Any, current: Any) -> None:
        if not isinstance(current, Style):
            return
        declared = _transitionDuration(current)
        duration = self.defaultTransition if declared is None else declared
        delay = _transitionDelay(current)
        easing = _transitionEasing(current)
        allowed = _transitionProperties(current)
        animations = self._animations.get(id(node))
        overlay = self._animated.get(id(node))
        properties: tuple[str, ...] = _ANIMATABLE
        if _allowDiscreteTransitions(current):
            properties = (*_ANIMATABLE, *_DISCRETE_TRANSITION_PROPERTIES)
        for prop in properties:
            oldValue = getattr(previous, prop, None) if isinstance(previous, Style) else None
            newValue = getattr(current, prop)
            if oldValue == newValue:
                continue
            discrete = prop in _DISCRETE_TRANSITION_PROPERTIES
            canAnimate = (
                duration > 0
                and (allowed is None or prop in allowed)
                and (discrete or (_canAnimate(oldValue) and _canAnimate(newValue)))
            )
            if not canAnimate:
                if animations:
                    interrupted = animations.pop(prop, None)
                    if interrupted is not None:
                        self._emitTransitionCancel(interrupted)
                if overlay:
                    overlay.pop(prop, None)
                continue
            fromValue = overlay.get(prop, oldValue) if overlay else oldValue
            if animations is None:
                animations = {}
                self._animations[id(node)] = animations
            interrupted = animations.get(prop)
            if interrupted is not None:
                self._emitTransitionCancel(interrupted)
            animations[prop] = _Animation(
                node,
                prop,
                time.monotonic(),
                duration,
                fromValue,
                newValue,
                discrete,
                delay,
                easing,
            )
            self._emitAnimationEvent(node, TransitionEvent("transitionrun", property_name=prop))
            self._emitAnimationEvent(node, TransitionEvent("transitionstart", property_name=prop))
        if animations is not None and not animations:
            self._animations.pop(id(node), None)
        if overlay is not None and not overlay:
            self._animated.pop(id(node), None)

    def hasAnimations(self) -> bool:
        """Whether transitions or time-driven CSS animations are still running."""
        return (
            self._viewTransition is not None
            or bool(self._animations)
            or any(
                not animation.finished and not animation.spec.timeline
                for animations in self._cssAnimations.values()
                for animation in animations
            )
        )

    def takeAnimationEvents(self) -> list[tuple[_Node, Any]]:
        """Drain the animation/transition events emitted since the last call.

        Events are queued while animations advance; the GTK front end
        dispatches them through the runtime on the next pump.
        """
        events = self._animationEvents
        self._animationEvents = []
        return events

    def _emitAnimationEvent(self, node: _Node, event: Any) -> None:
        self._animationEvents.append((node, event))

    def _emitTransitionCancel(self, animation: _Animation) -> None:
        elapsed = max(0.0, time.monotonic() - animation.start)
        self._emitAnimationEvent(
            animation.node,
            TransitionEvent(
                "transitioncancel",
                property_name=animation.prop,
                elapsed_time=min(elapsed, animation.duration),
            ),
        )

    def _emitAnimationCancel(self, animation: _CssAnimation) -> None:
        if animation.finished:
            return
        elapsed = max(0.0, time.monotonic() - animation.start)
        self._emitAnimationEvent(
            animation.node,
            AnimationEvent(
                "animationcancel",
                animation_name=animation.spec.name,
                elapsed_time=elapsed,
            ),
        )

    def _emitAnimationEnd(self, animation: _CssAnimation, elapsed: float) -> None:
        if animation.finished:
            return
        elapsedTime = max(0.0, elapsed - animation.spec.delay)
        if math.isfinite(animation.spec.iterations):
            elapsedTime = min(
                elapsedTime,
                animation.spec.duration * max(animation.spec.iterations, 0.0),
            )
        self._emitAnimationEvent(
            animation.node,
            AnimationEvent(
                "animationend",
                animation_name=animation.spec.name,
                elapsed_time=elapsedTime,
            ),
        )

    def defineKeyframes(self, name: str, keyframes: Any) -> None:
        """Register a parsed ``@keyframes`` block for animations."""
        self._keyframes[name] = keyframes

    def defineFontFace(self, family: str, src: str, descriptors: Any = None) -> None:
        """Register a local ``@font-face`` font file, honouring ``unicode-range``.

        ``font-display`` has no loading behavior to control here: local files
        are registered synchronously, so it is accepted and inert.
        """
        match = re.search(r"url\(\s*['\"]?([^'\")]+)['\"]?\s*\)", src)
        if match is None:
            return
        path = Path(match.group(1)).expanduser()
        if not path.is_file():
            return
        resolved = str(path.resolve())
        familyName = family.strip().strip("'\"")
        rawRange = descriptors.get("unicode-range") if isinstance(descriptors, Mapping) else None
        ranges = _unicodeRanges(rawRange)
        faces = self._fontFaces.setdefault(familyName, [])
        faces.append((resolved, ranges))
        self._typefaceCache.clear()
        self._fontCache.clear()
        with contextlib.suppress(Exception):
            import gi

            gi.require_version("PangoCairo", "1.0")
            from gi.repository import PangoCairo

            PangoCairo.FontMap.get_default().add_font_file(resolved)

    def animateLayout(
        self,
        node: _Node,
        previous: Frame,
        current: Frame,
        duration: float = 0.2,
    ) -> None:
        """FLIP layout animation: paint the old frame, animate to the new one."""
        if skia is None or current.width <= 0 or current.height <= 0:
            return
        deltaX = previous.x - current.x
        deltaY = previous.y - current.y
        scaleX = previous.width / current.width if current.width else 1.0
        scaleY = previous.height / current.height if current.height else 1.0
        if (
            abs(deltaX) < 0.01
            and abs(deltaY) < 0.01
            and abs(scaleX - 1.0) < 0.001
            and abs(scaleY - 1.0) < 0.001
        ):
            return
        animations = self._animations.setdefault(id(node), {})
        animations["transform"] = _Animation(
            node,
            "transform",
            time.monotonic(),
            max(float(duration), 0.01),
            f"translate({deltaX:g}px, {deltaY:g}px) scale({scaleX:g}, {scaleY:g})",
            "translate(0px, 0px) scale(1, 1)",
        )
        self._animated.setdefault(id(node), {})["transformOrigin"] = "0 0"
        self._invalidate(self._paintBounds(node))

    def _ensureCssAnimation(self, node: _Node) -> None:
        """Start, keep or stop the CSS animations declared by a node's style."""
        raw = node.props.get("style")
        style = raw if isinstance(raw, Style) else Style()
        specs = [spec for spec in _animationSpecs(style) if spec.name in self._keyframes]
        current = self._cssAnimations.get(id(node))
        if not specs:
            if current is not None:
                for animation in current:
                    self._emitAnimationCancel(animation)
                self._cssAnimations.pop(id(node), None)
                self._cssAnimated.pop(id(node), None)
            return
        keys = [spec.key for spec in specs]
        if current is not None and [animation.key for animation in current] == keys:
            # Only non-restarting fields (play state, composition) changed.
            for animation, spec in zip(current, specs, strict=True):
                animation.spec = spec
            return
        if current is not None:
            # A changed animation list restarts everything: cancel the old run.
            for animation in current:
                self._emitAnimationCancel(animation)
        self._cssAnimations[id(node)] = [
            _CssAnimation(
                node=node,
                key=spec.key,
                spec=spec,
                keyframes=self._keyframes[spec.name],
                start=time.monotonic(),
            )
            for spec in specs
        ]

    def advanceAnimations(self, now: float | None = None) -> bool:
        """Step running transitions; return whether any remains active."""
        now = time.monotonic() if now is None else now
        active = self._viewTransitionProgress(now) is not None
        for nodeId, animations in list(self._animations.items()):
            overlay = self._animated.get(nodeId)
            for prop, animation in list(animations.items()):
                if animation.duration > 0 and now < animation.start + animation.delay:
                    if overlay is None:
                        overlay = {}
                        self._animated[nodeId] = overlay
                    overlay[prop] = animation.fromValue
                    self._invalidate(animation.node.frame)
                    active = True
                    continue
                elapsed = (
                    0.0
                    if animation.duration <= 0
                    else (now - animation.start - animation.delay) / animation.duration
                )
                if elapsed >= 1.0:
                    if overlay:
                        overlay.pop(prop, None)
                    animations.pop(prop, None)
                    self._emitAnimationEvent(
                        animation.node,
                        TransitionEvent(
                            "transitionend",
                            property_name=animation.prop,
                            elapsed_time=animation.duration,
                        ),
                    )
                    self._invalidate(animation.node.frame)
                    continue
                if overlay is None:
                    overlay = {}
                    self._animated[nodeId] = overlay
                if animation.discrete:
                    overlay[prop] = animation.toValue if elapsed >= 0.5 else animation.fromValue
                else:
                    eased = _easing(animation.easing, elapsed)
                    if isinstance(animation.fromValue, str) and isinstance(animation.toValue, str):
                        overlay[prop] = _interpolatedValue(
                            animation.fromValue, animation.toValue, eased
                        )
                    else:
                        overlay[prop] = _interpolate(animation.fromValue, animation.toValue, eased)
                self._invalidate(animation.node.frame)
                active = True
            if not animations:
                self._animations.pop(nodeId, None)
                self._animated.pop(nodeId, None)
        for nodeId, cssAnimations in list(self._cssAnimations.items()):
            merged: dict[str, Any] = {}
            nodeActive = False
            for cssAnimation in cssAnimations:
                if cssAnimation.spec.timeline:
                    # Scroll/view timelines are evaluated lazily while painting.
                    continue
                if cssAnimation.finished:
                    progress = 1.0
                    finished = True
                elif cssAnimation.spec.playState == "paused":
                    if cssAnimation.pausedAt is None:
                        cssAnimation.pausedAt = now
                    if cssAnimation.pausedProgress is None:
                        cssAnimation.pausedProgress, _ = cssAnimation.progress(
                            now - cssAnimation.start
                        )
                    progress = cssAnimation.pausedProgress
                    finished = False
                else:
                    if cssAnimation.pausedAt is not None:
                        # Resume where it paused instead of jumping ahead.
                        cssAnimation.start += now - cssAnimation.pausedAt
                        cssAnimation.pausedAt = None
                    cssAnimation.pausedProgress = None
                    progress, finished = cssAnimation.progress(now - cssAnimation.start)
                elapsed = now - cssAnimation.start
                if (
                    not finished
                    and elapsed < cssAnimation.spec.delay
                    and cssAnimation.spec.fill not in ("backwards", "both")
                ):
                    continue
                if not cssAnimation.started and (
                    elapsed >= cssAnimation.spec.delay
                    or finished
                    or cssAnimation.spec.fill in ("backwards", "both")
                ):
                    cssAnimation.started = True
                    self._emitAnimationEvent(
                        cssAnimation.node,
                        AnimationEvent(
                            "animationstart",
                            animation_name=cssAnimation.spec.name,
                            elapsed_time=max(0.0, elapsed - cssAnimation.spec.delay),
                        ),
                    )
                duration = cssAnimation.spec.duration
                if duration > 0 and not finished and cssAnimation.spec.playState != "paused":
                    index = max(0.0, elapsed - cssAnimation.spec.delay) / duration
                    if math.isinf(cssAnimation.spec.iterations):
                        boundary = int(index)
                    else:
                        boundary = min(
                            int(index),
                            max(math.ceil(cssAnimation.spec.iterations) - 1, 0),
                        )
                    while cssAnimation.iteration < boundary:
                        cssAnimation.iteration += 1
                        self._emitAnimationEvent(
                            cssAnimation.node,
                            AnimationEvent(
                                "animationiteration",
                                animation_name=cssAnimation.spec.name,
                                elapsed_time=cssAnimation.iteration * duration,
                            ),
                        )
                if finished and cssAnimation.spec.fill not in ("forwards", "both"):
                    self._emitAnimationEnd(cssAnimation, elapsed)
                    cssAnimation.finished = True
                    continue
                declarations = _interpolateDeclarations(cssAnimation.keyframes, progress)
                style = styleFromMapping(declarations) if declarations else None
                cssOverlay: dict[str, Any] = {}
                if style is not None:
                    for item in fields(Style):
                        value = getattr(style, item.name)
                        if value is not None:
                            cssOverlay[item.name] = value
                for name, value in cssOverlay.items():
                    if cssAnimation.spec.composition in ("add", "accumulate"):
                        previous = merged.get(name)
                        if isinstance(previous, (int, float)) and isinstance(value, (int, float)):
                            merged[name] = previous + value
                            continue
                    merged[name] = value
                self._invalidate(self._paintBounds(cssAnimation.node))
                if finished:
                    self._emitAnimationEnd(cssAnimation, elapsed)
                    cssAnimation.finished = True
                    if cssAnimation.spec.fill not in ("forwards", "both"):
                        cssAnimation.pausedProgress = None
                else:
                    nodeActive = True
            if merged:
                self._cssAnimated[nodeId] = merged
            else:
                self._cssAnimated.pop(nodeId, None)
            active = active or nodeActive
        return active

    def _coalesceDamage(self, width: float, height: float) -> list[Frame]:
        """Clip, scroll and merge pending damage rects into a few regions."""
        rects: list[Frame] = []
        scroll = self._scrollY
        scrollX = self._scrollX
        for frame in self._damage:
            # one pixel of margin for antialiasing and rounded corners
            x0 = max(frame.x - 1 - scrollX, 0)
            y0 = max(frame.y - 1 - scroll, 0)
            x1 = min(frame.x + frame.width + 1 - scrollX, width)
            y1 = min(frame.y + frame.height + 1 - scroll, height)
            if x1 > x0 and y1 > y0:
                rects.append(Frame(x0, y0, x1 - x0, y1 - y0))
        if len(rects) > 64:
            # A big layout pass touches everything: one bounding box is enough.
            x0 = min(rect.x for rect in rects)
            y0 = min(rect.y for rect in rects)
            x1 = max(rect.x + rect.width for rect in rects)
            y1 = max(rect.y + rect.height for rect in rects)
            return [Frame(x0, y0, x1 - x0, y1 - y0)]
        merged = True
        while merged:
            merged = False
            result: list[Frame] = []
            for rect in rects:
                for index, other in enumerate(result):
                    if _intersects(rect, other):
                        result[index] = _union(other, rect)
                        merged = True
                        break
                else:
                    result.append(rect)
            rects = result
        return rects

    def _renderPngCairo(self, node: _Node, width: int, height: int, scale: float) -> bytes:
        try:
            import cairo
        except Exception as exc:  # pragma: no cover - depends on system libs
            raise RuntimeError(
                "Skia rendering requires skia-python, or pycairo for the fallback renderer."
            ) from exc

        from io import BytesIO

        surface = cairo.ImageSurface(cairo.FORMAT_ARGB32, int(width * scale), int(height * scale))
        ctx = cairo.Context(surface)
        ctx.scale(scale, scale)
        self._paintScroll = (0.0, 0.0)
        self._drawNodeCairo(ctx, node)
        self._drawDocumentScrollbarCairo(ctx, width, height)
        buf = BytesIO()
        surface.write_to_png(buf)
        return buf.getvalue()

    def _skColor(self, value: str | None, opacity: float = 1.0) -> Any:
        if skia is None:
            return 0
        if value is None:
            return skia.Color4f(0, 0, 0, 0)
        base, multiplier = _colorText(value, self.theme)
        alpha = max(0.0, min(1.0, opacity)) * multiplier
        parsed = _parseCssColor(base)
        if parsed is None:
            return skia.Color(0, 0, 0, int(255 * alpha))
        red, green, blue, colorAlpha = parsed
        return skia.Color(
            int(red * 255), int(green * 255), int(blue * 255), int(colorAlpha * alpha * 255)
        )

    def _gradientShader(self, gradient: Gradient, frame: Frame) -> Any:
        if skia is None:
            return None
        stops = _tiledStops(gradient.stops) if gradient.repeating else gradient.stops
        colors = [self._skColor(stop.color) for stop in stops]
        positions = [stop.offset for stop in stops]
        if gradient.kind == "linear":
            radians = math.radians(gradient.angle)
            dx, dy = math.sin(radians), -math.cos(radians)
            length = abs(frame.width * dx) + abs(frame.height * dy)
            centerX = frame.x + frame.width / 2
            centerY = frame.y + frame.height / 2
            return skia.GradientShader.MakeLinear(
                [
                    skia.Point(centerX - dx * length / 2, centerY - dy * length / 2),
                    skia.Point(centerX + dx * length / 2, centerY + dy * length / 2),
                ],
                colors,
                positions,
            )
        centerX = frame.x + frame.width * gradient.positionX
        centerY = frame.y + frame.height * gradient.positionY
        if gradient.kind == "conic":
            # The `from` angle needs a local matrix; not applied yet.
            return skia.GradientShader.MakeSweep(centerX, centerY, colors, positions)
        radius = math.hypot(
            max(centerX - frame.x, frame.x + frame.width - centerX),
            max(centerY - frame.y, frame.y + frame.height - centerY),
        )
        return skia.GradientShader.MakeRadial(
            skia.Point(centerX, centerY), max(radius, 1.0), colors, positions
        )

    def _style(self, node: _Node) -> Style:
        style = node.props.get("style")
        if not isinstance(style, Style):
            style = Style()
        overlay = self._animated.get(id(node))
        animated = self._cssAnimated.get(id(node))
        if overlay and animated:
            overlay = {**overlay, **animated}
        elif animated:
            overlay = animated
        if overlay:
            style = replace(style, **overlay)
        for cssAnimation in self._cssAnimations.get(id(node), []):
            if not cssAnimation.spec.timeline:
                continue
            progress = _timelineProgress(node, cssAnimation.spec)
            if progress is None:
                continue
            declarations = _interpolateDeclarations(
                cssAnimation.keyframes, _easing(cssAnimation.spec.timing, progress)
            )
            timelineStyle = styleFromMapping(declarations) if declarations else None
            if timelineStyle is not None:
                style = mergeStyles(style, timelineStyle)
        for active, styleName in (
            (node is self._hoveredNode, "_whileHoverStyle"),
            (node is self._pressedNode, "_whileTapStyle"),
            (node is self._focusedNode, "_whileFocusStyle"),
        ):
            if active:
                interaction = node.props.get(styleName)
                if isinstance(interaction, Style):
                    style = mergeStyles(style, interaction)
        return _resolveCurrentColor(style)

    def _drawNode(
        self,
        canvas: Any,
        node: _Node,
        inheritedPerspective: Matrix4 | None = None,
    ) -> None:
        if skia is None or node.kind == "#text":
            return
        style = self._style(node)
        if style.display == "none" or style.visibility == "hidden":
            return
        frame = self._snapFrame(node.frame)
        rect = skia.Rect.MakeXYWH(frame.x, frame.y, frame.width, frame.height)
        opacity = 1.0 if style.opacity is None else float(style.opacity)
        if opacity <= 0:
            return

        rawRadius = style.borderRadius
        radius = _radiusLength(rawRadius)
        rrect = _rrectFor(rect, style)
        shapePath = _cornerShapePath(rect, radius, style.cornerShape)

        clipX = style.overflowX if style.overflowX is not None else style.overflow
        clipY = style.overflowY if style.overflowY is not None else style.overflow
        clipValues = {"hidden", "scroll", "auto", "clip"}
        clipsX = clipX in clipValues
        clipsY = clipY in clipValues
        filters = _parseFilters(style.filter) + _parseFilters(style.backdropFilter)
        colorMatrix = _filterMatrix(filters)
        blur = next((entry.value for entry in filters if entry.kind == "blur"), 0.0)
        maskLayers = _parseMaskLayers(style.maskImage)
        blendMode = _skiaBlendMode(style.mixBlendMode)
        isolate = str(style.isolation or "").strip().lower() == "isolate"
        needsLayer = (
            opacity < 1.0
            or clipsX
            or clipsY
            or colorMatrix is not None
            or blur > 0
            or bool(maskLayers)
            or blendMode is not None
            or isolate
        )
        if needsLayer:
            paint = skia.Paint(Alphaf=opacity)
            if blendMode is not None:
                paint.setBlendMode(blendMode)
            if colorMatrix is not None:
                paint.setColorFilter(skia.ColorFilters.Matrix(list(colorMatrix)))
            if blur > 0 and hasattr(skia.ImageFilters, "Blur"):
                paint.setImageFilter(skia.ImageFilters.Blur(blur / 2, blur / 2))
            canvas.saveLayer(rect, paint)
        else:
            canvas.save()

        transforms = _resolveTransforms(_parseTransforms(style.transform), frame)
        ownMatrix = _elementMatrix4(style, transforms, frame)
        if inheritedPerspective is not None:
            ownMatrix = _mat4Multiply(inheritedPerspective, ownMatrix)
        if transforms or inheritedPerspective is not None:
            matrix = _mat4ToMatrix(ownMatrix)
            determinant = (
                matrix.getScaleX() * matrix.getScaleY() - matrix.getSkewX() * matrix.getSkewY()
            )
            if style.backfaceVisibility == "hidden" and determinant < 0:
                canvas.restore()
                return
            canvas.concat(matrix)
        offset = _offsetTransform(style, frame)
        if offset is not None:
            offsetX, offsetY, angle, anchorX, anchorY = offset
            canvas.translate(offsetX, offsetY)
            canvas.rotate(angle)
            canvas.translate(-anchorX, -anchorY)
        if style.position == "sticky":
            stickyX, stickyY = _stickyOffset(
                frame,
                node.parent.frame if node.parent is not None else frame,
                self._paintScroll[0],
                self._paintScroll[1],
                top=_insetValue(style.top),
                right=_insetValue(style.right),
                bottom=_insetValue(style.bottom),
                left=_insetValue(style.left),
                viewport=self._scrollPort(node),
            )
            if stickyX or stickyY:
                canvas.translate(stickyX, stickyY)
        previousScroll = self._paintScroll
        if node.scrollX or node.scrollY:
            canvas.translate(-node.scrollX, -node.scrollY)
            self._paintScroll = (
                previousScroll[0] + node.scrollX,
                previousScroll[1] + node.scrollY,
            )
        for shadow in _parseShadows(style.boxShadow):
            if shadow.inset:
                continue
            paint = skia.Paint(AntiAlias=True, Color=self._skColor(shadow.color))
            if shadow.blur > 0:
                paint.setMaskFilter(
                    skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle, shadow.blur / 2)
                )
            shadowRect = skia.Rect.MakeXYWH(
                frame.x + shadow.offsetX - shadow.spread,
                frame.y + shadow.offsetY - shadow.spread,
                frame.width + 2 * shadow.spread,
                frame.height + 2 * shadow.spread,
            )
            shadowPath = _cornerShapePath(shadowRect, radius, style.cornerShape)
            if shadowPath is not None:
                canvas.drawPath(shadowPath, paint)
            else:
                canvas.drawRRect(skia.RRect.MakeRectXY(shadowRect, radius, radius), paint)
        for entry in filters:
            if entry.kind != "drop-shadow" or entry.shadow is None:
                continue
            shadow = entry.shadow
            shadowPaint = skia.Paint(AntiAlias=True, Color=self._skColor(shadow.color))
            if shadow.blur > 0:
                shadowPaint.setMaskFilter(
                    skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle, shadow.blur / 2)
                )
            shadowRect = skia.Rect.MakeXYWH(
                frame.x + shadow.offsetX,
                frame.y + shadow.offsetY,
                frame.width,
                frame.height,
            )
            shadowPath = _cornerShapePath(shadowRect, radius, style.cornerShape)
            if shadowPath is not None:
                canvas.drawPath(shadowPath, shadowPaint)
            else:
                canvas.drawRRect(
                    skia.RRect.MakeRectXY(shadowRect, radius, radius),
                    shadowPaint,
                )

        if style.backgroundColor:
            paint = skia.Paint(AntiAlias=True, Color=self._skColor(style.backgroundColor, 1.0))
            if shapePath is not None:
                canvas.drawPath(shapePath, paint)
            else:
                canvas.drawRRect(rrect, paint)
        gradient = _parseGradient(style.backgroundImage)
        if gradient is not None:
            # The shader API differs across skia-python versions: a missing
            # gradient must never break the frame.
            with contextlib.suppress(Exception):
                shader = self._gradientShader(gradient, frame)
                if shader is not None:
                    gradientPaint = skia.Paint(AntiAlias=True, Shader=shader)
                    if shapePath is not None:
                        canvas.drawPath(shapePath, gradientPaint)
                    else:
                        canvas.drawRRect(rrect, gradientPaint)

        backgroundSource = style.backgroundImage
        if isinstance(backgroundSource, str) and "url(" in backgroundSource.lower():
            urlMatch = re.search(
                r"url\(\s*['\"]?([^'\")]+)['\"]?\s*\)", backgroundSource, re.IGNORECASE
            )
            if urlMatch is not None:
                image = self._loadImage(urlMatch.group(1), frame)
                if image is not None:
                    originToken = str(style.backgroundOrigin or "padding-box").split(",")[0]
                    clipToken = str(style.backgroundClip or "border-box").split(",")[0]
                    originBox = self._maskBox(frame, style, originToken) or frame
                    clipBox = self._maskBox(frame, style, clipToken) or frame
                    intrinsic = (float(image.width()), float(image.height()))
                    size = _maskSizePair(style.backgroundSize or "auto", originBox, intrinsic)
                    position = _maskPositionPair(
                        style.backgroundPosition or "0% 0%", originBox, size
                    )
                    tiles = _maskTiles(
                        style.backgroundRepeat or "repeat", originBox, position, size
                    )
                    canvas.save()
                    if clipBox == frame and shapePath is not None:
                        canvas.clipPath(shapePath, skia.ClipOp.kIntersect, True)
                    elif clipBox == frame:
                        canvas.clipRRect(rrect, skia.ClipOp.kIntersect, True)
                    else:
                        canvas.clipRect(
                            skia.Rect.MakeXYWH(clipBox.x, clipBox.y, clipBox.width, clipBox.height),
                            skia.ClipOp.kIntersect,
                            True,
                        )
                    source = skia.Rect.MakeWH(intrinsic[0], intrinsic[1])
                    paint = skia.Paint(AntiAlias=True)
                    for tile in tiles:
                        canvas.drawImageRect(
                            image,
                            source,
                            skia.Rect.MakeXYWH(tile.x, tile.y, tile.width, tile.height),
                            skia.SamplingOptions(),
                            paint,
                        )
                    canvas.restore()

        self._drawBorders(canvas, rect, style, radius, shapePath)

        outlineWidth, outlineColor, outlineOffset, outlineStyle = _outlineParts(style)
        if outlineWidth > 0 and outlineStyle not in {"none", "hidden"}:
            outlinePaint = skia.Paint(
                AntiAlias=True,
                Color=self._skColor(outlineColor or style.color or "#FAFAFA"),
            )
            outlinePaint.setStyle(skia.Paint.kStroke_Style)
            if outlineStyle in {"dashed", "dotted"}:
                dash = outlineWidth * 3 if outlineStyle == "dashed" else outlineWidth
                gap = outlineWidth * 2 if outlineStyle == "dashed" else outlineWidth
                with contextlib.suppress(Exception):
                    outlinePaint.setPathEffect(skia.DashPathEffect.Make([dash, gap], 0))
            strokes = (
                ((outlineWidth / 3, outlineWidth / 6), (outlineWidth / 3, outlineWidth * 5 / 6))
                if outlineStyle == "double" and outlineWidth >= 3
                else ((outlineWidth, outlineWidth / 2),)
            )
            for strokeWidth, center in strokes:
                outlinePaint.setStrokeWidth(strokeWidth)
                outer = center + outlineOffset
                outlineRect = skia.Rect.MakeXYWH(
                    frame.x - outer,
                    frame.y - outer,
                    frame.width + 2 * outer,
                    frame.height + 2 * outer,
                )
                canvas.drawRRect(
                    skia.RRect.MakeRectXY(outlineRect, radius + outer, radius + outer),
                    outlinePaint,
                )

        if clipsX and clipsY:
            if shapePath is not None:
                canvas.clipPath(shapePath, skia.ClipOp.kIntersect, True)
            else:
                canvas.clipRRect(rrect, skia.ClipOp.kIntersect, True)
        elif clipsX or clipsY:
            band = skia.Rect.MakeXYWH(
                frame.x if clipsX else -1e9,
                frame.y if clipsY else -1e9,
                frame.width if clipsX else 2e9,
                frame.height if clipsY else 2e9,
            )
            canvas.clipRect(band, skia.ClipOp.kIntersect, True)

        self._clipPathSkia(canvas, style, frame)

        for shadow in _parseShadows(style.boxShadow):
            if not shadow.inset:
                continue
            canvas.save()
            if shapePath is not None:
                canvas.clipPath(shapePath, skia.ClipOp.kIntersect, True)
            else:
                canvas.clipRRect(rrect, skia.ClipOp.kIntersect, True)
            blur = max(shadow.blur, 0.0)
            steps = max(1, min(int(blur), 12)) if blur else 1
            for step in range(steps, 0, -1):
                inset = shadow.spread + blur * step / steps
                inner = skia.Rect.MakeXYWH(
                    frame.x + inset + shadow.offsetX,
                    frame.y + inset + shadow.offsetY,
                    max(frame.width - 2 * inset, 0.0),
                    max(frame.height - 2 * inset, 0.0),
                )
                paint = skia.Paint(
                    AntiAlias=True,
                    Color=self._skColor(shadow.color, 1.0 / steps),
                    Style=skia.Paint.kStroke_Style,
                    StrokeWidth=max(blur / steps, 1.0),
                )
                innerRadius = max(radius - inset, 0.0)
                canvas.drawRRect(
                    skia.RRect.MakeRectXY(inner, innerRadius, innerRadius),
                    paint,
                )
            canvas.restore()

        if node.scrollX or node.scrollY:
            canvas.translate(-node.scrollX, -node.scrollY)

        if node.kind == "Text":
            self._drawText(canvas, node, style, frame)
        elif node.kind == "Image":
            self._drawImage(canvas, node, style, frame, rrect, shapePath)
        elif node.kind == "Input":
            self._drawInput(canvas, node, style, frame)

        for child in _stacked(node.children, self._style):
            if child.kind == "#text":
                if node.kind != "Text" and child.frame is not None:
                    self._drawText(canvas, child, style, child.frame, plain=True)
                continue
            self._drawNode(canvas, child, _perspective4(style, frame))
            self._drawNodeScrollbarSkia(canvas, child)

        if maskLayers:
            self._paintMask(canvas, style, frame, maskLayers)
        self._paintScroll = previousScroll
        canvas.restore()

    def _borderEdges(self, style: Style) -> tuple[float, float, float, float]:
        """(top, right, bottom, left) border widths, falling back to borderWidth."""
        uniform = self._borderLength(style.borderWidth) or 0.0

        def edge(value: Any) -> float:
            if value is None:
                return uniform
            length = self._borderLength(value)
            return 0.0 if length is None else length

        return (
            edge(style.borderTopWidth),
            edge(style.borderRightWidth),
            edge(style.borderBottomWidth),
            edge(style.borderLeftWidth),
        )

    def _borderLength(self, value: Any) -> float | None:
        if value is None:
            return None
        if isinstance(value, (int, float)) and not isinstance(value, bool):
            return max(float(value), 0.0)
        if isinstance(value, str):
            length = _lengthValue(value)
            return None if length is None else max(length, 0.0)
        return None

    def _paddingEdges(self, style: Style) -> tuple[float, float, float, float]:
        """(top, right, bottom, left) padding widths."""

        def edge(value: Any) -> float:
            if isinstance(value, (int, float)) and not isinstance(value, bool):
                return float(value)
            if isinstance(value, str):
                return _lengthValue(value) or 0.0
            return 0.0

        base = edge(style.padding)
        vertical = edge(style.paddingVertical) or base
        horizontal = edge(style.paddingHorizontal) or base
        return (
            edge(style.paddingTop) or vertical,
            edge(style.paddingRight) or horizontal,
            edge(style.paddingBottom) or vertical,
            edge(style.paddingLeft) or horizontal,
        )

    def _maskBox(self, frame: Frame, style: Style, token: str) -> Frame | None:
        """Mask positioning/painting box for a ``mask-origin``/``mask-clip`` value."""
        text = token.strip().lower()
        if text == "no-clip":
            return None
        if text not in ("padding-box", "content-box"):
            return frame
        borderTop, borderRight, borderBottom, borderLeft = self._borderEdges(style)
        inner = Frame(
            frame.x + borderLeft,
            frame.y + borderTop,
            max(frame.width - borderLeft - borderRight, 0.0),
            max(frame.height - borderTop - borderBottom, 0.0),
        )
        if text == "padding-box":
            return inner
        padTop, padRight, padBottom, padLeft = self._paddingEdges(style)
        return Frame(
            inner.x + padLeft,
            inner.y + padTop,
            max(inner.width - padLeft - padRight, 0.0),
            max(inner.height - padTop - padBottom, 0.0),
        )

    def _paintMask(self, canvas: Any, style: Style, frame: Frame, layers: list[str]) -> None:
        """Apply a composed alpha mask to the current layer with ``DstIn``."""
        assert skia is not None
        canvas.saveLayer(
            skia.Rect.MakeXYWH(frame.x, frame.y, frame.width, frame.height),
            skia.Paint(BlendMode=skia.BlendMode.kDstIn),
        )
        self._drawMaskLayers(canvas, style, frame, layers)
        canvas.restore()

    def renderMaskPng(self, style: Style, frame: Frame, layers: list[str]) -> bytes | None:
        """Offscreen PNG of the composed mask, for backends without mask nodes."""
        if skia is None:
            return None
        width = max(int(frame.width), 1)
        height = max(int(frame.height), 1)
        surface = skia.Surface(width, height)
        canvas = surface.getCanvas()
        canvas.clear(skia.ColorTRANSPARENT)
        self._drawMaskLayers(canvas, style, Frame(0, 0, float(width), float(height)), layers)
        data = surface.makeImageSnapshot().encodeToData()
        return bytes(data) if data is not None else None

    def renderBorderImagePng(self, style: Style, frame: Frame) -> bytes | None:
        """Offscreen PNG of the nine-patch border image, for Cairo."""
        if skia is None:
            return None
        width = max(int(frame.width), 1)
        height = max(int(frame.height), 1)
        surface = skia.Surface(width, height)
        canvas = surface.getCanvas()
        canvas.clear(skia.ColorTRANSPARENT)
        if not self._drawBorderImage(canvas, style, Frame(0, 0, float(width), float(height))):
            return None
        data = surface.makeImageSnapshot().encodeToData()
        return bytes(data) if data is not None else None

    def _drawMaskLayers(self, canvas: Any, style: Style, frame: Frame, layers: list[str]) -> None:
        """Compose mask layers in order (add / intersect / subtract / exclude)."""
        assert skia is not None
        composites = [part.strip().lower() for part in str(style.maskComposite or "add").split(",")]
        modes = [part.strip().lower() for part in str(style.maskMode or "alpha").split(",")]
        origins = [part.strip() for part in str(style.maskOrigin or "border-box").split(",")]
        clips = [part.strip() for part in str(style.maskClip or "border-box").split(",")]
        composition = {
            "add": skia.BlendMode.kSrcOver,
            "intersect": skia.BlendMode.kDstIn,
            "subtract": skia.BlendMode.kDstOut,
            "exclude": skia.BlendMode.kXor,
        }
        for index, layer in enumerate(layers):
            clipToken = clips[index] if index < len(clips) else clips[-1]
            originToken = origins[index] if index < len(origins) else origins[-1]
            clipBox = self._maskBox(frame, style, clipToken)
            originBox = self._maskBox(frame, style, originToken) or frame
            canvas.save()
            if clipBox is not None:
                canvas.clipRect(
                    skia.Rect.MakeXYWH(clipBox.x, clipBox.y, clipBox.width, clipBox.height),
                    skia.ClipOp.kIntersect,
                    True,
                )
            composite = composites[index] if index < len(composites) else composites[-1]
            blend = (
                skia.BlendMode.kSrcOver
                if index == 0
                else composition.get(composite, skia.BlendMode.kSrcOver)
            )
            paint = skia.Paint(AntiAlias=True, BlendMode=blend)
            mode = modes[index] if index < len(modes) else modes[-1]
            if mode == "luminance":
                paint.setColorFilter(
                    skia.ColorFilters.Matrix(
                        [
                            0.0,
                            0.0,
                            0.0,
                            0.0,
                            0.0,
                            0.0,
                            0.0,
                            0.0,
                            0.0,
                            0.0,
                            0.0,
                            0.0,
                            0.0,
                            0.0,
                            0.0,
                            0.2126,
                            0.7152,
                            0.0722,
                            0.0,
                            0.0,
                        ]
                    )
                )
            urlMatch = re.search(r"url\(\s*['\"]?([^'\")]+)['\"]?\s*\)", layer, re.IGNORECASE)
            if urlMatch is not None:
                image = self._loadImage(urlMatch.group(1), originBox)
                if image is not None:
                    intrinsic = (float(image.width()), float(image.height()))
                    size = _maskSizePair(style.maskSize, originBox, intrinsic)
                    position = _maskPositionPair(style.maskPosition, originBox, size)
                    source = skia.Rect.MakeWH(intrinsic[0], intrinsic[1])
                    for tile in _maskTiles(style.maskRepeat, originBox, position, size):
                        canvas.drawImageRect(
                            image,
                            source,
                            skia.Rect.MakeXYWH(tile.x, tile.y, tile.width, tile.height),
                            skia.SamplingOptions(),
                            paint,
                        )
            else:
                gradient = _parseGradient(layer)
                if gradient is not None:
                    shader = self._gradientShader(gradient, originBox)
                    if shader is not None:
                        paint.setShader(shader)
                        canvas.drawRect(
                            skia.Rect.MakeXYWH(
                                originBox.x, originBox.y, originBox.width, originBox.height
                            ),
                            paint,
                        )
            canvas.restore()

    def _clipPathSkia(self, canvas: Any, style: Style, frame: Frame) -> None:
        clip = _parseClipPath(style.clipPath)
        if clip is None or skia is None:
            return

        def length(value: tuple[float, bool], base: float) -> float:
            return value[0] * base / 100 if value[1] else value[0]

        path = skia.Path()
        if clip.kind == "path":
            parsed = _parseSvgPath(clip.text)
            if parsed is None:
                return
            parsed.transform(skia.Matrix.Translate(frame.x, frame.y))
            canvas.clipPath(parsed, skia.ClipOp.kIntersect, True)
            return
        if clip.kind == "shape":
            parsed = _parseShapePath(clip.text, frame)
            if parsed is None:
                return
            canvas.clipPath(parsed, skia.ClipOp.kIntersect, True)
            return
        if clip.kind in ("rect", "xywh"):
            if clip.kind == "xywh":
                clipX = length(clip.values[0], frame.width)
                clipY = length(clip.values[1], frame.height)
                clipW = length(clip.values[2], frame.width)
                clipH = length(clip.values[3], frame.height)
            else:
                top = length(clip.values[0], frame.height)
                right = length(clip.values[1], frame.width)
                bottom = length(clip.values[2], frame.height)
                left = length(clip.values[3], frame.width)
                clipX = frame.x + left
                clipY = frame.y + top
                clipW = max(frame.width - left - right, 0.0)
                clipH = max(frame.height - top - bottom, 0.0)
            path.addRRect(
                skia.RRect.MakeRectXY(
                    skia.Rect.MakeXYWH(clipX, clipY, clipW, clipH),
                    clip.radius,
                    clip.radius,
                )
            )
            canvas.clipPath(path, skia.ClipOp.kIntersect, True)
            return
        if clip.kind == "inset":
            top = length(clip.values[0], frame.height)
            right = length(clip.values[1], frame.width)
            bottom = length(clip.values[2], frame.height)
            left = length(clip.values[3], frame.width)
            path.addRRect(
                skia.RRect.MakeRectXY(
                    skia.Rect.MakeXYWH(
                        frame.x + left,
                        frame.y + top,
                        max(frame.width - left - right, 0.0),
                        max(frame.height - top - bottom, 0.0),
                    ),
                    clip.radius,
                    clip.radius,
                )
            )
        elif clip.kind == "circle":
            radius = (
                length(clip.values[0], min(frame.width, frame.height))
                if len(clip.values) > 2
                else min(frame.width, frame.height) / 2
            )
            path.addCircle(
                frame.x + length(clip.values[-2], frame.width),
                frame.y + length(clip.values[-1], frame.height),
                max(radius, 0.0),
            )
        elif clip.kind == "ellipse":
            radiusX = (
                length(clip.values[0], frame.width) if len(clip.values) > 2 else frame.width / 2
            )
            radiusY = (
                length(clip.values[1], frame.height) if len(clip.values) > 3 else frame.height / 2
            )
            centerX = frame.x + length(clip.values[-2], frame.width)
            centerY = frame.y + length(clip.values[-1], frame.height)
            path.addOval(
                skia.Rect.MakeXYWH(centerX - radiusX, centerY - radiusY, 2 * radiusX, 2 * radiusY)
            )
        else:
            pairs = [
                (
                    length(clip.values[index], frame.width),
                    length(clip.values[index + 1], frame.height),
                )
                for index in range(0, len(clip.values) - 1, 2)
            ]
            path.moveTo(frame.x + pairs[0][0], frame.y + pairs[0][1])
            for pointX, pointY in pairs[1:]:
                path.lineTo(frame.x + pointX, frame.y + pointY)
            path.close()
        canvas.clipPath(path, skia.ClipOp.kIntersect, True)

    def _drawBorderImage(self, canvas: Any, style: Style, frame: Frame) -> bool:
        """Draw a nine-patch ``border-image``; return whether it was painted."""
        spec = _parseBorderImage(style.borderImage)
        if spec is None:
            return False
        image = self._loadImage(spec.source, frame)
        if image is None:
            return False
        imageWidth = image.width()
        imageHeight = image.height()
        if imageWidth <= 0 or imageHeight <= 0:
            return False

        def resolve(token: str, extent: float) -> float:
            text = token.strip().lower()
            if text.endswith("%"):
                with contextlib.suppress(ValueError):
                    return extent * float(text[:-1]) / 100
                return 0.0
            value = _lengthValue(text)
            return 0.0 if value is None else value

        top = min(max(resolve(spec.slices[0], imageHeight), 0.0), imageHeight)
        right = min(max(resolve(spec.slices[1], imageWidth), 0.0), imageWidth)
        bottom = min(max(resolve(spec.slices[2], imageHeight), 0.0), imageHeight)
        left = min(max(resolve(spec.slices[3], imageWidth), 0.0), imageWidth)

        borderTop, borderRight, borderBottom, borderLeft = self._borderEdges(style)
        if spec.widths is not None:
            borderTop = resolve(spec.widths[0], borderTop or top)
            borderRight = resolve(spec.widths[1], borderRight or right)
            borderBottom = resolve(spec.widths[2], borderBottom or bottom)
            borderLeft = resolve(spec.widths[3], borderLeft or left)
        if not any((borderTop, borderRight, borderBottom, borderLeft)):
            borderTop, borderRight, borderBottom, borderLeft = top, right, bottom, left
        innerWidth = frame.width - borderLeft - borderRight
        innerHeight = frame.height - borderTop - borderBottom
        if innerWidth <= 0 or innerHeight <= 0:
            return False

        paint = skia.Paint(AntiAlias=True) if skia is not None else None

        def draw(
            sourceLeft: float,
            sourceTop: float,
            sourceRight: float,
            sourceBottom: float,
            destLeft: float,
            destTop: float,
            destWidth: float,
            destHeight: float,
        ) -> None:
            if sourceRight <= 0 or sourceBottom <= 0 or destWidth <= 0 or destHeight <= 0:
                return
            src = skia.Rect.MakeLTRB(
                sourceLeft,
                sourceTop,
                imageWidth - sourceRight,
                imageHeight - sourceBottom,
            )
            dst = skia.Rect.MakeXYWH(destLeft, destTop, destWidth, destHeight)
            canvas.drawImageRect(image, src, dst, skia.SamplingOptions(), paint)

        x, y, width, height = frame.x, frame.y, frame.width, frame.height
        # Corners
        draw(0, 0, imageWidth - left, imageHeight - top, x, y, borderLeft, borderTop)
        draw(
            imageWidth - right,
            0,
            0,
            imageHeight - top,
            x + width - borderRight,
            y,
            borderRight,
            borderTop,
        )
        draw(
            0,
            imageHeight - bottom,
            imageWidth - left,
            0,
            x,
            y + height - borderBottom,
            borderLeft,
            borderBottom,
        )
        draw(
            imageWidth - right,
            imageHeight - bottom,
            0,
            0,
            x + width - borderRight,
            y + height - borderBottom,
            borderRight,
            borderBottom,
        )
        # Edges
        draw(
            left,
            0,
            right,
            imageHeight - top,
            x + borderLeft,
            y,
            width - borderLeft - borderRight,
            borderTop,
        )
        draw(
            left,
            imageHeight - bottom,
            right,
            0,
            x + borderLeft,
            y + height - borderBottom,
            width - borderLeft - borderRight,
            borderBottom,
        )
        draw(
            0,
            top,
            imageWidth - left,
            bottom,
            x,
            y + borderTop,
            borderLeft,
            height - borderTop - borderBottom,
        )
        draw(
            imageWidth - right,
            top,
            0,
            bottom,
            x + width - borderRight,
            y + borderTop,
            borderRight,
            height - borderTop - borderBottom,
        )
        if spec.fill:
            draw(
                left,
                top,
                right,
                bottom,
                x + borderLeft,
                y + borderTop,
                width - borderLeft - borderRight,
                height - borderTop - borderBottom,
            )
        return True

    def _drawBorders(
        self,
        canvas: Any,
        rect: Any,
        style: Style,
        radius: float,
        shapePath: Any | None = None,
    ) -> None:
        assert skia is not None
        top, right, bottom, left = self._borderEdges(style)
        sides = ("Top", "Right", "Bottom", "Left")
        colors: list[str | None] = [
            getattr(style, f"border{side}Color") or style.borderColor for side in sides
        ]
        if style.borderImage and self._drawBorderImage(
            canvas,
            style,
            Frame(rect.x(), rect.y(), rect.width(), rect.height()),
        ):
            return
        if not any(colors) or max(top, right, bottom, left) <= 0:
            return
        color = self._skColor(colors[0], 1.0)
        styles = [
            (getattr(style, f"border{side}Style") or style.borderStyle or "solid").lower()
            for side in sides
        ]
        if top == right == bottom == left and len(set(colors)) == 1 and set(styles) <= {"solid"}:
            align = (style.borderAlign or "inset").strip().lower()
            # Snap the width and edges to the device grid: a CSS border stays
            # thin, crisp and attached to the element at any zoom level.
            width = max(self._snap(top), 1.0 / self._scale)
            if align == "outset":
                outer = rect.makeOutset(width, width)
            elif align == "center":
                outer = rect.makeOutset(width / 2, width / 2)
            else:
                outer = rect
            outer = skia.Rect.MakeLTRB(
                self._snap(outer.left()),
                self._snap(outer.top()),
                self._snap(outer.right()),
                self._snap(outer.bottom()),
            )
            inner = outer.makeInset(width, width)
            if inner.width() <= 0 or inner.height() <= 0:
                return
            outerRadius = max(radius + (outer.width() - rect.width()) / 2, 0.0)
            innerRadius = max(outerRadius - width, 0.0)
            outerPath = _cornerShapePath(outer, outerRadius, style.cornerShape)
            innerPath = _cornerShapePath(inner, innerRadius, style.cornerShape)
            ring = skia.Path()
            ring.setFillType(skia.PathFillType.kEvenOdd)
            if outerPath is not None and innerPath is not None:
                ring.addPath(outerPath, 0, 0)
                ring.addPath(innerPath, 0, 0)
            else:
                ring.addRRect(skia.RRect.MakeRectXY(outer, outerRadius, outerRadius))
                ring.addRRect(skia.RRect.MakeRectXY(inner, innerRadius, innerRadius))
            canvas.drawPath(ring, skia.Paint(AntiAlias=True, Color=color))
            return
        clipped = shapePath is not None or radius > 0
        if shapePath is not None:
            canvas.save()
            canvas.clipPath(shapePath, skia.ClipOp.kIntersect, True)
        elif radius > 0:
            canvas.save()
            canvas.clipRRect(
                skia.RRect.MakeRectXY(rect, radius, radius),
                skia.ClipOp.kIntersect,
                True,
            )
        edges = (
            (top, rect.left(), rect.top() + top / 2, rect.right(), rect.top() + top / 2),
            (
                right,
                rect.right() - right / 2,
                rect.top(),
                rect.right() - right / 2,
                rect.bottom(),
            ),
            (
                bottom,
                rect.left(),
                rect.bottom() - bottom / 2,
                rect.right(),
                rect.bottom() - bottom / 2,
            ),
            (left, rect.left() + left / 2, rect.top(), rect.left() + left / 2, rect.bottom()),
        )
        for (width, x1, y1, x2, y2), borderColor, borderStyle in zip(
            edges, colors, styles, strict=True
        ):
            if width <= 0 or borderStyle in ("none", "hidden"):
                continue
            edgePaint = skia.Paint(
                AntiAlias=True,
                Color=self._skColor(borderColor, 1.0),
                Style=skia.Paint.kStroke_Style,
                StrokeWidth=width,
            )
            if borderStyle in ("dashed", "dotted"):
                dash = max(width * (3.0 if borderStyle == "dashed" else 1.0), 1.0)
                gap = max(width * (2.0 if borderStyle == "dashed" else 1.0), 1.0)
                edgePaint.setPathEffect(skia.DashPathEffect.Make([dash, gap], 0.0))
            if borderStyle == "double":
                edgePaint.setStrokeWidth(max(width / 3, 1.0))
                canvas.drawLine(x1, y1, x2, y2, edgePaint)
                inset = width / 3
                if abs(y2 - y1) < 0.001:  # horizontal edge
                    shift = inset if y1 <= rect.centerY() else -inset
                    canvas.drawLine(x1, y1 + shift, x2, y2 + shift, edgePaint)
                else:
                    shift = inset if x1 <= rect.centerX() else -inset
                    canvas.drawLine(x1 + shift, y1, x2 + shift, y2, edgePaint)
            else:
                canvas.drawLine(x1, y1, x2, y2, edgePaint)
        if clipped:
            canvas.restore()

    def _family(self, style: Style) -> str:
        return style.fontFamily or "Adwaita Sans"

    def _font(self, style: Style) -> Any:
        assert skia is not None
        size = _fontSize(style)
        skWeight, skWidth, skSlant = _fontStyleKey(style)
        slant = skia.FontStyle.kItalic_Slant if skSlant else skia.FontStyle.kUpright_Slant
        family = self._family(style)
        key = (family, skWeight, skWidth, slant, size)
        font = self._fontCache.get(key)
        if font is not None:
            return font
        faceKey = (family, skWeight, skWidth, slant)
        if faceKey in self._typefaceCache:
            typeface = self._typefaceCache[faceKey]
        else:
            fontStyle = skia.FontStyle(skWeight, skWidth, slant)
            typeface = None
            faces = self._fontFaces.get(family)
            fontFile = faces[0][0] if faces else None
            if fontFile is not None:
                with contextlib.suppress(Exception):
                    typeface = skia.Typeface.MakeFromFile(fontFile)
            if typeface is None:
                with contextlib.suppress(Exception):
                    typeface = skia.Typeface.MakeFromName(family, fontStyle)
            if typeface is None:
                with contextlib.suppress(Exception):
                    typeface = skia.Typeface(None, fontStyle)
            if len(self._typefaceCache) >= 64:
                self._typefaceCache.clear()
            self._typefaceCache[faceKey] = typeface
        if len(self._fontCache) >= 256:
            self._fontCache.clear()
        font = skia.Font(typeface, size)
        self._fontCache[key] = font
        return font

    def fontRuns(self, style: Style, text: str) -> list[tuple[str, int | None]]:
        """Split text by @font-face unicode-range coverage.

        Returns ``(run, face index)`` pairs; the index is ``None`` when no
        registered face covers the characters.
        """
        if not text:
            return []
        faces = self._fontFaces.get(self._family(style))
        if not faces:
            return [(text, None)]
        runs: list[tuple[str, int | None]] = []
        current = ""
        currentIndex: int | None = None
        for char in text:
            code = ord(char)
            index = next(
                (
                    position
                    for position, (_path, ranges) in enumerate(faces)
                    if any(start <= code <= end for start, end in ranges)
                ),
                None,
            )
            if current and index != currentIndex:
                runs.append((current, currentIndex))
                current = ""
            currentIndex = index
            current += char
        if current:
            runs.append((current, currentIndex))
        return runs

    def _fontForChar(self, style: Style, char: str) -> Any:
        """Font of the first @font-face whose unicode-range covers *char*."""
        assert skia is not None
        family = self._family(style)
        faces = self._fontFaces.get(family)
        if not faces:
            return self._font(style)
        code = ord(char)
        faceIndex = next(
            (
                index
                for index, (_path, ranges) in enumerate(faces)
                if any(start <= code <= end for start, end in ranges)
            ),
            None,
        )
        if faceIndex is None:
            return self._font(style)
        size = _fontSize(style)
        skWeight, skWidth, skSlant = _fontStyleKey(style)
        slant = skia.FontStyle.kItalic_Slant if skSlant else skia.FontStyle.kUpright_Slant
        key = (family, skWeight, skWidth, slant, size, faceIndex)
        cached = self._fontCache.get(key)
        if cached is not None:
            return cached
        typeface = None
        with contextlib.suppress(Exception):
            typeface = skia.Typeface.MakeFromFile(faces[faceIndex][0])
        if typeface is None:
            return self._font(style)
        font = skia.Font(typeface, size)
        self._fontCache[key] = font
        return font

    def _drawStringRuns(
        self,
        canvas: Any,
        line: str,
        x: float,
        y: float,
        style: Style,
        paint: Any,
    ) -> None:
        """Draw *line* splitting it by @font-face unicode-range coverage."""
        faces = self._fontFaces.get(self._family(style))
        if not faces:
            canvas.drawString(line, x, y, self._font(style), paint)
            return
        runs: list[tuple[str, Any]] = []
        current = ""
        currentFont = None
        for char in line:
            font = self._fontForChar(style, char)
            if currentFont is None or font is currentFont:
                current += char
                currentFont = font
                continue
            runs.append((current, currentFont))
            current = char
            currentFont = font
        if current:
            runs.append((current, currentFont))
        cursor = x
        for run, font in runs:
            canvas.drawString(run, cursor, y, font, paint)
            cursor += font.measureText(run)

    def _snap(self, value: float) -> float:
        """Snap to a device pixel so text and hairlines stay crisp."""
        scale = self._scale
        return round(value * scale) / scale

    def _snapFrame(self, frame: Frame) -> Frame:
        """Snap a frame's edges to the device pixel grid for crisp painting."""
        x0, y0 = self._snap(frame.x), self._snap(frame.y)
        x1, y1 = self._snap(frame.x + frame.width), self._snap(frame.y + frame.height)
        return Frame(x0, y0, max(x1 - x0, 0.0), max(y1 - y0, 0.0))

    def _snapLine(self, value: float, width: float) -> tuple[float, float]:
        """Snap a stroke center and width to whole device pixels."""
        scale = self._scale
        widthDev = max(round(width * scale), 1)
        centerDev = float(round(value * scale))
        if widthDev % 2 == 1:
            centerDev += 0.5
        return centerDev / scale, float(widthDev) / scale

    def _cairoFontOptions(self, cairo: Any) -> Any:
        options = cairo.FontOptions()
        options.set_antialias(cairo.ANTIALIAS_GRAY)
        if self._scale >= 2:
            # full vector shapes at HiDPI: hinting only distorts
            options.set_hint_style(cairo.HINT_STYLE_NONE)
            options.set_hint_metrics(cairo.HINT_METRICS_OFF)
        else:
            options.set_hint_style(cairo.HINT_STYLE_SLIGHT)
            options.set_hint_metrics(cairo.HINT_METRICS_ON)
        return options

    def _contentBox(self, style: Style, frame: Frame) -> tuple[float, float, float, float]:
        def px(v: Any) -> float:
            if isinstance(v, (int, float)):
                return float(v)
            return 0.0

        border_top, border_right, border_bottom, border_left = self._borderEdges(style)
        pad_t = px(
            style.paddingTop
            if style.paddingTop is not None
            else style.paddingVertical
            if style.paddingVertical is not None
            else style.padding
        )
        pad_r = px(
            style.paddingRight
            if style.paddingRight is not None
            else style.paddingHorizontal
            if style.paddingHorizontal is not None
            else style.padding
        )
        pad_b = px(
            style.paddingBottom
            if style.paddingBottom is not None
            else style.paddingVertical
            if style.paddingVertical is not None
            else style.padding
        )
        pad_l = px(
            style.paddingLeft
            if style.paddingLeft is not None
            else style.paddingHorizontal
            if style.paddingHorizontal is not None
            else style.padding
        )
        x = frame.x + border_left + pad_l
        y = frame.y + border_top + pad_t
        w = max(frame.width - border_left - border_right - pad_l - pad_r, 0.0)
        h = max(frame.height - border_top - border_bottom - pad_t - pad_b, 0.0)
        return x, y, w, h

    def _drawText(
        self, canvas: Any, node: _Node, style: Style, frame: Frame, plain: bool = False
    ) -> None:
        assert skia is not None
        text = _nodeText(node)
        if not text:
            return
        font = self._font(style)
        rawLineHeight = style.lineHeight
        lineHeight = (
            float(rawLineHeight)
            if isinstance(rawLineHeight, (int, float))
            else _fontSize(style) * 1.4
        )
        if plain:
            # The frame of a raw text child is already inset by its parent.
            x, y0, maxWidth = frame.x, frame.y, frame.width
        else:
            x, y0, maxWidth, _h = self._contentBox(style, frame)
        metrics = font.getMetrics()
        y = self._snap(y0 - metrics.fAscent)
        x = self._snap(x)
        wordSpacing = _wordSpacing(style)
        textMeasure = font.measureText
        if wordSpacing:
            baseMeasure = textMeasure

            def spacedMeasure(value: str) -> float:
                return float(baseMeasure(value) + wordSpacing * value.count(" "))

            textMeasure = spacedMeasure
        lines = _textLines(text, maxWidth, textMeasure, style)
        align = (style.textAlign or "start").strip().lower()
        firstLineStyle = node.props.get("_firstLineStyle")
        firstLetterStyle = node.props.get("_firstLetterStyle")
        writingMode = str(style.writingMode or "horizontal-tb").strip().lower()
        verticalText = writingMode.startswith(("vertical", "sideways"))
        if verticalText:
            canvas.save()
            canvas.rotate(
                90,
                frame.x + frame.width / 2,
                frame.y + frame.height / 2,
            )
        userSelect = (style.userSelect or "auto").strip().lower()
        anchor = int(node.props.get("_selectionAnchor", 0))
        focus = int(node.props.get("_selectionFocus", anchor))
        selectionPaint = None
        if not plain and userSelect != "none" and anchor != focus:
            selectionStyle = node.props.get("_selectionStyle")
            selectionColor = (
                selectionStyle.backgroundColor
                if isinstance(selectionStyle, Style) and selectionStyle.backgroundColor
                else None
            )
            selectionPaint = skia.Paint(
                AntiAlias=True,
                Color=self._skColor(selectionColor or "#7C5CFF", 1.0 if selectionColor else 0.35),
            )
        lowerSelection, upperSelection = min(anchor, focus), max(anchor, focus)
        characterIndex = 0
        for index, line in enumerate(lines):
            lineStart = characterIndex
            lineEnd = characterIndex + len(line)
            characterIndex = lineEnd
            if not line:
                continue
            lineStyle = (
                mergeStyles(style, firstLineStyle)
                if index == 0 and isinstance(firstLineStyle, Style)
                else style
            )
            lineFont = self._font(lineStyle)
            linePaint = skia.Paint(
                AntiAlias=True, Color=self._skColor(lineStyle.color or "#FAFAFA", 1.0)
            )
            lineWidth = lineFont.measureText(line)
            offset = 0.0
            if align == "center":
                offset = (maxWidth - lineWidth) / 2
            elif align in {"right", "end"}:
                offset = maxWidth - lineWidth
            drawX = self._snap(x + offset)
            drawY = y + index * lineHeight
            for shadow in _parseShadows(lineStyle.textShadow):
                shadowColor = _parseCssColor(shadow.color) or (0.0, 0.0, 0.0, 0.35)
                shadowPaint = skia.Paint(
                    AntiAlias=True, Color=self._skColor(shadow.color, shadowColor[3])
                )
                if shadow.blur > 0:
                    with contextlib.suppress(Exception):
                        shadowPaint.setMaskFilter(
                            skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle, shadow.blur / 2)
                        )
                canvas.drawString(
                    line,
                    drawX + shadow.offsetX,
                    drawY + shadow.offsetY,
                    lineFont,
                    shadowPaint,
                )
            if selectionPaint is not None:
                start = max(lowerSelection, lineStart) - lineStart
                end = min(upperSelection, lineEnd) - lineStart
                if start < end:
                    selectionX1 = drawX + lineFont.measureText(line[:start])
                    selectionX2 = drawX + lineFont.measureText(line[:end])
                    top = drawY + metrics.fAscent
                    canvas.drawRect(
                        skia.Rect.MakeLTRB(
                            selectionX1,
                            top,
                            selectionX2,
                            top - metrics.fAscent + metrics.fDescent,
                        ),
                        selectionPaint,
                    )
            if index == 0 and isinstance(firstLetterStyle, Style) and line:
                letterStyle = mergeStyles(lineStyle, firstLetterStyle)
                letterFont = self._font(letterStyle)
                letterPaint = skia.Paint(
                    AntiAlias=True,
                    Color=self._skColor(letterStyle.color or "#FAFAFA", 1.0),
                )
                canvas.drawString(line[0], drawX, drawY, letterFont, letterPaint)
                rest = line[1:]
                if rest:
                    self._drawStringRuns(
                        canvas,
                        rest,
                        drawX + letterFont.measureText(line[0]),
                        drawY,
                        lineStyle,
                        linePaint,
                    )
            elif wordSpacing:
                cursor = drawX
                for token in re.findall(r"\S+|\s+", line):
                    self._drawStringRuns(canvas, token, cursor, drawY, lineStyle, linePaint)
                    cursor += lineFont.measureText(token) + (
                        wordSpacing if token.isspace() else 0.0
                    )
            else:
                rtlBase = (lineStyle.direction or "ltr").strip().lower() == "rtl"
                visualLine = (
                    _bidiText(line, rtlBase) if any(_isRtlChar(ch) for ch in line) else line
                )
                self._drawStringRuns(canvas, visualLine, drawX, drawY, lineStyle, linePaint)
            self._drawTextDecoration(canvas, line, drawX, drawY, lineStyle, lineFont)
        if verticalText:
            canvas.restore()

    def _drawTextDecoration(
        self,
        canvas: Any,
        line: str,
        x: float,
        y: float,
        style: Style,
        font: Any,
    ) -> None:
        """Paint underline / overline / line-through with color and style."""
        assert skia is not None
        if not line or not style.textDecorationLine:
            return
        tokens = str(style.textDecorationLine).lower().split()
        color = style.textDecorationColor or style.color or "#FAFAFA"
        thickness = max(_fontSize(style) / 14, 1.0)
        paint = skia.Paint(
            AntiAlias=True,
            Color=self._skColor(color, 1.0),
            Style=skia.Paint.kStroke_Style,
            StrokeWidth=thickness,
        )
        decoration = str(style.textDecorationStyle or "solid").strip().lower()
        if decoration in ("dashed", "dotted"):
            dash = thickness * (3 if decoration == "dashed" else 1)
            gap = thickness * (2 if decoration == "dashed" else 1)
            paint.setPathEffect(skia.DashPathEffect.Make([dash, gap], 0.0))
        width = font.measureText(line)
        fontSize = _fontSize(style)

        def drawAt(position: float) -> None:
            if decoration == "double":
                for shift in (-thickness, thickness):
                    canvas.drawLine(x, position + shift, x + width, position + shift, paint)
            elif decoration == "wavy":
                path = skia.Path()
                path.moveTo(x, position)
                steps = max(int(width / 4), 1)
                for index in range(1, steps + 1):
                    path.lineTo(
                        x + width * index / steps,
                        position + (thickness if index % 2 else -thickness),
                    )
                canvas.drawPath(path, paint)
            else:
                canvas.drawLine(x, position, x + width, position, paint)

        if "underline" in tokens:
            drawAt(y + max(fontSize * 0.08, 1.0) + _underlineOffset(style))
        if "overline" in tokens:
            drawAt(y - fontSize)
        if "line-through" in tokens:
            drawAt(y - fontSize * 0.3)

    def _textIndexAt(self, node: _Node, pointX: float, pointY: float) -> int:
        """Character index under a point in a rendered Text node."""
        text = _nodeText(node)
        if not text or node.frame is None:
            return 0
        style = self._style(node)
        font = self._font(style)
        x0, y0, maxWidth, _height = self._contentBox(style, node.frame)
        rawLineHeight = style.lineHeight
        lineHeight = (
            float(rawLineHeight)
            if isinstance(rawLineHeight, (int, float))
            else _fontSize(style) * 1.4
        )
        lines = _textLines(text, maxWidth, font.measureText, style)
        if not lines:
            return 0
        lineIndex = int((pointY - y0) // lineHeight) if lineHeight > 0 else 0
        lineIndex = max(0, min(lineIndex, len(lines) - 1))
        line = lines[lineIndex]
        offset = pointX - x0
        best = 0
        for index in range(1, len(line) + 1):
            if font.measureText(line[:index]) <= offset:
                best = index
            else:
                break
        return sum(len(previous) for previous in lines[:lineIndex]) + best

    def _drawImage(
        self,
        canvas: Any,
        node: _Node,
        style: Style,
        frame: Frame,
        rrect: Any,
        shapePath: Any | None = None,
    ) -> None:
        src = node.props.get("src")
        if not src or skia is None:
            return
        image = self._loadImage(str(src), frame)
        if image is None:
            return
        target = _objectFitRect(
            frame,
            float(image.width()),
            float(image.height()),
            style.objectFit,
            _objectPosition(style.objectPosition),
        )
        dst = skia.Rect.MakeXYWH(target.x, target.y, target.width, target.height)
        canvas.save()
        if shapePath is not None:
            canvas.clipPath(shapePath, skia.ClipOp.kIntersect, True)
        else:
            canvas.clipRRect(rrect, skia.ClipOp.kIntersect, True)
        canvas.drawImageRect(image, dst)
        canvas.restore()

    def _drawInputAffordance(
        self, canvas: Any, node: _Node, style: Style, frame: Frame, typeName: str
    ) -> None:
        """Small visual hints for the remaining input types."""
        assert skia is not None
        paint = skia.Paint(
            AntiAlias=True,
            Color=self._skColor(style.color or "#71717A", 0.8),
            Style=skia.Paint.kStroke_Style,
            StrokeWidth=1.2,
        )
        if typeName == "number":
            x = frame.x + frame.width - 10
            for direction in (-1, 1):
                y = frame.y + frame.height / 2 + direction * 5
                path = skia.Path()
                path.moveTo(x - 3, y)
                path.lineTo(x, y + 3 * direction)
                path.lineTo(x + 3, y)
                canvas.drawPath(path, paint)
        elif typeName == "search":
            centerX = frame.x + 9
            centerY = frame.y + frame.height / 2 - 1
            radius = 4
            canvas.drawCircle(centerX, centerY, radius, paint)
            canvas.drawLine(
                centerX + radius * 0.7,
                centerY + radius * 0.7,
                centerX + radius * 1.8,
                centerY + radius * 1.8,
                paint,
            )
        elif typeName in ("date", "time"):
            x = frame.x + frame.width - 14
            y = frame.y + frame.height / 2 - 6
            if typeName == "date":
                canvas.drawRect(skia.Rect.MakeXYWH(x, y, 10, 9), paint)
                canvas.drawLine(x, y + 3, x + 10, y + 3, paint)
            else:
                canvas.drawCircle(x + 5, y + 5, 5, paint)
                canvas.drawLine(x + 5, y + 5, x + 5, y + 2, paint)
                canvas.drawLine(x + 5, y + 5, x + 7.5, y + 6, paint)
        elif typeName == "email":
            x, y = frame.x + 6, frame.y + frame.height / 2 - 5
            canvas.drawRect(skia.Rect.MakeXYWH(x, y, 12, 9), paint)
            path = skia.Path()
            path.moveTo(x, y)
            path.lineTo(x + 6, y + 5)
            path.lineTo(x + 12, y)
            canvas.drawPath(path, paint)
        elif typeName == "url":
            centerX, centerY = frame.x + 12, frame.y + frame.height / 2
            canvas.drawCircle(centerX, centerY, 5, paint)
            canvas.drawLine(centerX - 5, centerY, centerX + 5, centerY, paint)
            canvas.drawOval(skia.Rect.MakeXYWH(centerX - 2.5, centerY - 5, 5, 10), paint)
        elif typeName == "tel":
            x, y = frame.x + 8, frame.y + frame.height / 2 - 5
            canvas.drawRRect(skia.RRect.MakeRectXY(skia.Rect.MakeXYWH(x, y, 5, 10), 2, 2), paint)

    def _drawFileInput(self, canvas: Any, node: _Node, style: Style, frame: Frame) -> None:
        """A file picker renders as a labelled box, not a text field."""
        assert skia is not None
        rect = skia.Rect.MakeXYWH(frame.x, frame.y, max(frame.width, 8.0), max(frame.height, 8.0))
        rounded = skia.RRect.MakeRectXY(rect, 4, 4)
        canvas.drawRRect(
            rounded,
            skia.Paint(
                AntiAlias=True, Color=self._skColor(style.backgroundColor or "#FFFFFF", 1.0)
            ),
        )
        canvas.drawRRect(
            rounded,
            skia.Paint(
                AntiAlias=True,
                Color=self._skColor(style.borderColor or "#52525B", 1.0),
                Style=skia.Paint.kStroke_Style,
                StrokeWidth=1.0,
            ),
        )
        name = str(node.props.get("value") or node.props.get("filename") or "Choose file")
        font = self._font(style)
        metrics = font.getMetrics()
        baseline = (
            frame.y + (frame.height - (-metrics.fAscent + metrics.fDescent)) / 2 - metrics.fAscent
        )
        canvas.drawString(
            name,
            frame.x + 6,
            baseline,
            font,
            skia.Paint(AntiAlias=True, Color=self._skColor(style.color or "#111827", 1.0)),
        )

    def renderInputControlPng(
        self,
        style: Style,
        frame: Frame,
        typeName: str,
        props: Mapping[str, Any] | None = None,
    ) -> bytes | None:
        """Offscreen PNG of a non-text Input widget, for other backends."""
        if skia is None:
            return None
        width = max(int(frame.width), 1)
        height = max(int(frame.height), 1)
        surface = skia.Surface(width, height)
        canvas = surface.getCanvas()
        canvas.clear(skia.ColorTRANSPARENT)
        node = _Node(kind="Input", props={**(props or {}), "type": typeName})
        localFrame = Frame(0, 0, float(width), float(height))
        if typeName == "file":
            self._drawFileInput(canvas, node, style, localFrame)
        elif typeName in ("checkbox", "radio", "range", "color"):
            self._drawInputControl(canvas, node, style, localFrame, typeName)
        else:
            self._drawInputAffordance(canvas, node, style, localFrame, typeName)
        data = surface.makeImageSnapshot().encodeToData()
        return bytes(data) if data is not None else None

    def _drawInputControl(
        self, canvas: Any, node: _Node, style: Style, frame: Frame, typeName: str
    ) -> None:
        """Small native-looking widgets for non-text input types."""
        assert skia is not None
        border = self._skColor(style.borderColor or "#52525B", 1.0)
        accent = self._skColor(style.backgroundColor or "#7C5CFF", 1.0)
        rawValue = str(node.props.get("value") or "")
        if typeName in ("checkbox", "radio"):
            size = max(min(frame.width or 16.0, frame.height or 16.0), 8.0)
            x = frame.x
            y = frame.y + (frame.height - size) / 2
            rect = skia.Rect.MakeXYWH(x, y, size, size)
            checked = bool(node.props.get("checked")) or rawValue.lower() in ("true", "1", "on")
            outline = skia.Paint(
                AntiAlias=True, Color=border, Style=skia.Paint.kStroke_Style, StrokeWidth=1.5
            )
            fill = skia.Paint(AntiAlias=True, Color=accent)
            if typeName == "checkbox":
                rounded = skia.RRect.MakeRectXY(rect, size * 0.2, size * 0.2)
                canvas.drawRRect(rounded, fill if checked else outline)
                if checked:
                    path = skia.Path()
                    path.moveTo(x + size * 0.22, y + size * 0.52)
                    path.lineTo(x + size * 0.42, y + size * 0.72)
                    path.lineTo(x + size * 0.78, y + size * 0.28)
                    check = skia.Paint(
                        AntiAlias=True,
                        Color=self._skColor("#FFFFFF", 1.0),
                        Style=skia.Paint.kStroke_Style,
                        StrokeWidth=max(size * 0.12, 1.5),
                    )
                    canvas.drawPath(path, check)
            else:
                centerX, centerY = rect.centerX(), rect.centerY()
                radius = size / 2
                if checked:
                    canvas.drawCircle(centerX, centerY, radius, fill)
                    canvas.drawCircle(
                        centerX,
                        centerY,
                        radius * 0.45,
                        skia.Paint(AntiAlias=True, Color=self._skColor("#FFFFFF", 1.0)),
                    )
                else:
                    canvas.drawCircle(centerX, centerY, radius, outline)
            return
        if typeName == "range":
            try:
                minimum = float(node.props.get("min") or 0)
                maximum = float(node.props.get("max") or 100)
                value = float(rawValue or minimum)
            except ValueError:
                minimum, maximum, value = 0.0, 100.0, 0.0
            ratio = (
                0.0
                if maximum <= minimum
                else max(0.0, min((value - minimum) / (maximum - minimum), 1.0))
            )
            centerY = frame.y + frame.height / 2
            canvas.drawLine(
                frame.x,
                centerY,
                frame.x + frame.width,
                centerY,
                skia.Paint(AntiAlias=True, Color=border, StrokeWidth=max(frame.height * 0.2, 2.0)),
            )
            canvas.drawCircle(
                frame.x + frame.width * ratio,
                centerY,
                max(frame.height * 0.35, 3.0),
                skia.Paint(AntiAlias=True, Color=accent),
            )
            return
        rect = skia.Rect.MakeXYWH(frame.x, frame.y, max(frame.width, 8.0), max(frame.height, 8.0))
        rounded = skia.RRect.MakeRectXY(rect, 4, 4)
        canvas.drawRRect(
            rounded, skia.Paint(AntiAlias=True, Color=self._skColor(rawValue or "#000000", 1.0))
        )
        canvas.drawRRect(
            rounded,
            skia.Paint(
                AntiAlias=True, Color=border, Style=skia.Paint.kStroke_Style, StrokeWidth=1.0
            ),
        )

    def _drawInput(self, canvas: Any, node: _Node, style: Style, frame: Frame) -> None:
        assert skia is not None
        typeName = str(node.props.get("type") or "text").strip().lower()
        if typeName == "file":
            self._drawFileInput(canvas, node, style, frame)
            return
        if typeName in ("checkbox", "radio", "range", "color"):
            self._drawInputControl(canvas, node, style, frame, typeName)
            return
        self._drawInputAffordance(canvas, node, style, frame, typeName)
        value = str(node.props.get("value") or "")
        placeholder = str(node.props.get("placeholder") or "")
        text = value or placeholder
        if not text and not node.props.get("_focused"):
            return
        isPlaceholder = not value and bool(placeholder)
        placeholderStyle = node.props.get("_placeholderStyle")
        renderStyle = (
            mergeStyles(style, placeholderStyle)
            if isPlaceholder and isinstance(placeholderStyle, Style)
            else style
        )
        font = self._font(renderStyle)
        color = renderStyle.color or ("#71717A" if not value else "#FAFAFA")
        paint = skia.Paint(AntiAlias=True, Color=self._skColor(color, 1.0))
        metrics = font.getMetrics()
        ascent, descent = -metrics.fAscent, metrics.fDescent
        y = self._snap(frame.y + frame.height / 2 + (ascent - descent) / 2)
        x = self._snap(frame.x + 2)
        clips = _textInputClips(style)
        if clips:
            canvas.save()
            canvas.clipRect(skia.Rect.MakeXYWH(frame.x, frame.y, frame.width, frame.height))
        if text:
            canvas.drawString(text, x, y, font, paint)
        if node.props.get("_focused") and node.props.get("_caret", True):
            index = int(node.props.get("_caretIndex", len(value)))
            prefix = value[: max(0, min(index, len(value)))]
            caret_x = x + (font.measureText(prefix) if prefix else 0) + 1
            caret = skia.Paint(
                AntiAlias=True, Color=self._skColor(style.color or "#FAFAFA", 1.0), StrokeWidth=1
            )
            canvas.drawLine(caret_x, frame.y + 4, caret_x, frame.y + frame.height - 4, caret)
        if clips:
            canvas.restore()

    def _loadImage(self, src: str, frame: Frame) -> Any:
        if skia is None:
            return None
        tracker = getattr(self, "_svgImageSources", None)
        # rasterize vectors at device resolution so icons stay crisp on HiDPI
        scaled = Frame(frame.x, frame.y, frame.width * self._scale, frame.height * self._scale)
        if _isSvgSource(src):
            markup = _readSourceText(src)
            if markup is None:
                return None
            image = _rasterSvgMarkup(markup, scaled)
            if image is None:
                return None
            if tracker is not None:
                tracker.append(markup)
            return image
        data = readSourceBytes(src)
        if data is None:
            return None
        image = skia.Image.MakeFromEncoded(skia.Data.MakeWithCopy(data))
        if image is None:
            return None
        if tracker is not None:
            tracker.append(None)
        return image

    # -- cairo fallback rendering ------------------------------------------

    def _cairoColor(
        self, value: str | None, opacity: float = 1.0
    ) -> tuple[float, float, float, float]:
        if value is None:
            return (0.0, 0.0, 0.0, 0.0)
        base, multiplier = _colorText(value, self.theme)
        alpha = max(0.0, min(1.0, opacity)) * multiplier
        parsed = _parseCssColor(base)
        if parsed is None:
            return (0.0, 0.0, 0.0, alpha)
        red, green, blue, colorAlpha = parsed
        color = (red, green, blue, colorAlpha * alpha)
        if self._filterStack:
            matrix = _filterMatrix([entry for group in self._filterStack for entry in group])
            if matrix is not None:
                color = _applyColorMatrix(matrix, color)
        return color

    def _roundedRect(
        self,
        ctx: Any,
        x: float,
        y: float,
        w: float,
        h: float,
        r: float,
        shape: Any = None,
        radii: tuple[float, float, float, float] | None = None,
    ) -> None:
        if radii is not None:
            limit = min(w, h) / 2
            radii = (
                max(0.0, min(radii[0], limit)),
                max(0.0, min(radii[1], limit)),
                max(0.0, min(radii[2], limit)),
                max(0.0, min(radii[3], limit)),
            )
            if len({round(value, 3) for value in radii}) > 1:
                topLeft, topRight, bottomRight, bottomLeft = radii
                ctx.new_sub_path()
                ctx.arc(x + topLeft, y + topLeft, topLeft, math.pi, 1.5 * math.pi)
                ctx.arc(x + w - topRight, y + topRight, topRight, -math.pi / 2, 0)
                ctx.arc(x + w - bottomRight, y + h - bottomRight, bottomRight, 0, math.pi / 2)
                ctx.arc(x + bottomLeft, y + h - bottomLeft, bottomLeft, math.pi / 2, math.pi)
                ctx.close_path()
                return
            r = radii[0]
        r = max(0.0, min(r, min(w, h) / 2))
        exponents = _cornerShapeExponents(shape)
        if r > 0 and not all(abs(exponent - 1.0) < 1e-9 for exponent in exponents):
            corners = (
                ((x, y), (1.0, 0.0), (0.0, 1.0), False, exponents[0]),
                ((x + w, y), (-1.0, 0.0), (0.0, 1.0), True, exponents[1]),
                ((x + w, y + h), (-1.0, 0.0), (0.0, -1.0), False, exponents[2]),
                ((x, y + h), (1.0, 0.0), (0.0, -1.0), True, exponents[3]),
            )
            ctx.new_sub_path()
            started = False
            for corner, ex, ey, reverse, exponent in corners:
                for px, py in _cornerPoints(corner, ex, ey, r, exponent, reverse):
                    if not started:
                        ctx.move_to(px, py)
                        started = True
                    else:
                        ctx.line_to(px, py)
            ctx.close_path()
            return
        import math as _math

        ctx.new_sub_path()
        ctx.arc(x + w - r, y + r, r, -_math.pi / 2, 0)
        ctx.arc(x + w - r, y + h - r, r, 0, _math.pi / 2)
        ctx.arc(x + r, y + h - r, r, _math.pi / 2, _math.pi)
        ctx.arc(x + r, y + r, r, _math.pi, 3 * _math.pi / 2)
        ctx.close_path()

    def _clipPathCairo(self, ctx: Any, style: Style, frame: Frame) -> None:
        """Intersect the current clip with the CSS clip-path shape."""
        clip = _parseClipPath(style.clipPath)
        if clip is None:
            return

        def length(value: tuple[float, bool], base: float) -> float:
            return value[0] * base / 100 if value[1] else value[0]

        if clip.kind == "inset":
            top = length(clip.values[0], frame.height)
            right = length(clip.values[1], frame.width)
            bottom = length(clip.values[2], frame.height)
            left = length(clip.values[3], frame.width)
            self._roundedRect(
                ctx,
                frame.x + left,
                frame.y + top,
                max(frame.width - left - right, 0.0),
                max(frame.height - top - bottom, 0.0),
                clip.radius,
            )
            ctx.clip()
        elif clip.kind == "circle":
            radius = (
                length(clip.values[0], min(frame.width, frame.height))
                if len(clip.values) > 2
                else min(frame.width, frame.height) / 2
            )
            centerX = frame.x + length(clip.values[-2], frame.width)
            centerY = frame.y + length(clip.values[-1], frame.height)
            ctx.arc(centerX, centerY, max(radius, 0.0), 0, 2 * math.pi)
            ctx.clip()
        elif clip.kind == "ellipse":
            radiusX = (
                length(clip.values[0], frame.width) if len(clip.values) > 2 else frame.width / 2
            )
            radiusY = (
                length(clip.values[1], frame.height) if len(clip.values) > 3 else frame.height / 2
            )
            centerX = frame.x + length(clip.values[-2], frame.width)
            centerY = frame.y + length(clip.values[-1], frame.height)
            ctx.save()
            ctx.translate(centerX, centerY)
            ctx.scale(max(radiusX, 0.0), max(radiusY, 0.0))
            ctx.arc(0, 0, 1, 0, 2 * math.pi)
            ctx.restore()
            ctx.clip()
        else:
            pairs = [
                (
                    length(clip.values[index], frame.width),
                    length(clip.values[index + 1], frame.height),
                )
                for index in range(0, len(clip.values) - 1, 2)
            ]
            ctx.move_to(frame.x + pairs[0][0], frame.y + pairs[0][1])
            for pointX, pointY in pairs[1:]:
                ctx.line_to(frame.x + pointX, frame.y + pointY)
            ctx.close_path()
            ctx.clip()

    def _paintGradientCairo(self, ctx: Any, frame: Frame, gradient: Gradient) -> None:
        """Fill the current path with a CSS gradient."""
        import cairo

        stops = _tiledStops(gradient.stops) if gradient.repeating else gradient.stops
        if gradient.kind == "conic":
            self._paintConicCairo(ctx, frame, gradient, stops)
            return
        pattern: cairo.Gradient
        if gradient.kind == "linear":
            radians = math.radians(gradient.angle)
            dx, dy = math.sin(radians), -math.cos(radians)
            length = abs(frame.width * dx) + abs(frame.height * dy)
            centerX = frame.x + frame.width / 2
            centerY = frame.y + frame.height / 2
            pattern = cairo.LinearGradient(
                centerX - dx * length / 2,
                centerY - dy * length / 2,
                centerX + dx * length / 2,
                centerY + dy * length / 2,
            )
        else:
            centerX = frame.x + frame.width * gradient.positionX
            centerY = frame.y + frame.height * gradient.positionY
            radius = math.hypot(
                max(centerX - frame.x, frame.x + frame.width - centerX),
                max(centerY - frame.y, frame.y + frame.height - centerY),
            )
            pattern = cairo.RadialGradient(centerX, centerY, 0, centerX, centerY, max(radius, 1.0))
        for stop in stops:
            red, green, blue, alpha = self._cairoColor(stop.color)
            pattern.add_color_stop_rgba(stop.offset, red, green, blue, alpha)
        ctx.set_source(pattern)
        ctx.fill()

    def _paintConicCairo(
        self,
        ctx: Any,
        frame: Frame,
        gradient: Gradient,
        stops: tuple[GradientStop, ...],
    ) -> None:
        """Approximate a conic gradient with filled wedges."""
        centerX = frame.x + frame.width * gradient.positionX
        centerY = frame.y + frame.height * gradient.positionY
        radius = math.hypot(
            max(centerX - frame.x, frame.x + frame.width - centerX),
            max(centerY - frame.y, frame.y + frame.height - centerY),
        )
        ctx.save()
        ctx.clip()
        segments = 72
        for step in range(segments):
            start = step / segments
            end = (step + 1) / segments
            red, green, blue, alpha = _gradientColorAt(stops, (start + end) / 2)
            ctx.set_source_rgba(red, green, blue, alpha)
            angleStart = math.radians(gradient.angle + 360 * start - 90)
            angleEnd = math.radians(gradient.angle + 360 * end - 90)
            ctx.move_to(centerX, centerY)
            ctx.arc(centerX, centerY, radius, angleStart, angleEnd)
            ctx.close_path()
            ctx.fill()
        ctx.restore()

    def _drawInsetShadowCairo(
        self, ctx: Any, frame: Frame, radius: float, shadow: Shadow, shape: Any = None
    ) -> None:
        """Approximate an inset shadow with rings stroked inside the box."""
        red, green, blue, alpha = self._cairoColor(shadow.color)
        if alpha <= 0:
            return
        ctx.save()
        self._roundedRect(ctx, frame.x, frame.y, frame.width, frame.height, radius, shape)
        ctx.clip()
        blur = max(shadow.blur, 0.0)
        steps = max(1, min(int(blur), 12)) if blur else 1
        for step in range(steps, 0, -1):
            inset = shadow.spread + blur * step / steps
            self._roundedRect(
                ctx,
                frame.x + inset + shadow.offsetX,
                frame.y + inset + shadow.offsetY,
                max(frame.width - 2 * inset, 0.0),
                max(frame.height - 2 * inset, 0.0),
                max(radius - inset, 0.0),
                shape,
            )
            ctx.set_source_rgba(red, green, blue, alpha / steps)
            ctx.set_line_width(max(blur / steps, 1.0))
            ctx.stroke()
        ctx.restore()

    def _paintBackdropCairo(
        self,
        ctx: Any,
        frame: Frame,
        radius: float,
        filters: list[Filter],
        shape: Any = None,
    ) -> None:
        """Snapshot the backdrop under the node, blur it and paint it back."""
        import cairo

        blur = next((entry.value for entry in filters if entry.kind == "blur"), 0.0)
        if blur <= 0:
            return
        target = ctx.get_target()
        if not isinstance(target, cairo.ImageSurface):
            return
        target.flush()
        startX, startY = ctx.user_to_device(frame.x, frame.y)
        endX, endY = ctx.user_to_device(frame.x + frame.width, frame.y + frame.height)
        region = _backdropRegion(
            Frame(startX, startY, endX - startX, endY - startY),
            Frame(0, 0, target.get_width(), target.get_height()),
        )
        if region is None:
            return
        width = max(round(region.width), 1)
        height = max(round(region.height), 1)
        # Downscale then upscale with bilinear filtering: a cheap soft blur.
        factor = max(2.0, blur * max(self._scale, 1.0) / 2)
        smallWidth = max(int(width / factor), 1)
        smallHeight = max(int(height / factor), 1)
        snapshot = cairo.ImageSurface(cairo.FORMAT_ARGB32, smallWidth, smallHeight)
        snapshotContext = cairo.Context(snapshot)
        snapshotContext.scale(smallWidth / width, smallHeight / height)
        snapshotContext.set_source_surface(target, -region.x, -region.y)
        snapshotContext.paint()
        ctx.save()
        self._roundedRect(ctx, frame.x, frame.y, frame.width, frame.height, radius, shape)
        ctx.clip()
        ctx.identity_matrix()
        ctx.translate(region.x, region.y)
        ctx.scale(width / smallWidth, height / smallHeight)
        ctx.set_source_surface(snapshot, 0, 0)
        pattern = ctx.get_source()
        pattern.set_filter(cairo.FILTER_BILINEAR)
        ctx.paint()
        ctx.restore()

    def _drawShadowCairo(
        self, ctx: Any, frame: Frame, radius: float, shadow: Shadow, shape: Any = None
    ) -> None:
        """Approximate a blurred rounded rect with stacked translucent rings."""
        red, green, blue, alpha = self._cairoColor(shadow.color)
        if alpha <= 0:
            return
        spread = shadow.spread
        x = frame.x + shadow.offsetX - spread
        y = frame.y + shadow.offsetY - spread
        width = frame.width + 2 * spread
        height = frame.height + 2 * spread
        blur = max(shadow.blur, 0.0)
        steps = max(1, min(int(blur), 12)) if blur else 1
        for step in range(steps, 0, -1):
            grow = blur * step / steps
            ctx.set_source_rgba(red, green, blue, alpha / steps)
            self._roundedRect(
                ctx,
                x - grow,
                y - grow,
                width + 2 * grow,
                height + 2 * grow,
                max(radius + grow, 0.0),
                shape,
            )
            ctx.fill()

    def _paintMaskCairo(self, ctx: Any, style: Style, frame: Frame, layers: list[str]) -> None:
        """Composite mask layers exactly, then apply them with DEST_IN."""
        import cairo

        composites = [part.strip().lower() for part in str(style.maskComposite or "add").split(",")]
        origins = [part.strip() for part in str(style.maskOrigin or "border-box").split(",")]
        clips = [part.strip() for part in str(style.maskClip or "border-box").split(",")]
        ctx.push_group()
        for index, layer in enumerate(layers):
            composite = composites[index] if index < len(composites) else composites[-1]
            operator = (
                cairo.OPERATOR_OVER
                if index == 0
                else {
                    "add": cairo.OPERATOR_OVER,
                    "intersect": cairo.OPERATOR_DEST_IN,
                    "subtract": cairo.OPERATOR_DEST_OUT,
                    "exclude": cairo.OPERATOR_XOR,
                }.get(composite, cairo.OPERATOR_OVER)
            )
            clipToken = clips[index] if index < len(clips) else clips[-1]
            originToken = origins[index] if index < len(origins) else origins[-1]
            clipBox = self._maskBox(frame, style, clipToken)
            originBox = self._maskBox(frame, style, originToken) or frame
            ctx.save()
            if clipBox is not None:
                ctx.rectangle(clipBox.x, clipBox.y, clipBox.width, clipBox.height)
                ctx.clip()
            ctx.set_operator(operator)
            gradient = _parseGradient(layer)
            if gradient is not None:
                ctx.rectangle(originBox.x, originBox.y, originBox.width, originBox.height)
                self._paintGradientCairo(ctx, originBox, gradient)
                ctx.restore()
                continue
            urlMatch = re.search(r"url\(\s*['\"]?([^'\")]+)['\"]?\s*\)", layer, re.IGNORECASE)
            if urlMatch is not None:
                path = Path(urlMatch.group(1))
                if path.suffix.lower() == ".png" and path.is_file():
                    surface = cairo.ImageSurface.create_from_png(str(path))
                    pattern = cairo.SurfacePattern(surface)
                    intrinsic = (
                        float(surface.get_width()),
                        float(surface.get_height()),
                    )
                    size = _maskSizePair(style.maskSize, originBox, intrinsic)
                    position = _maskPositionPair(style.maskPosition, originBox, size)
                    pattern.set_extend(cairo.EXTEND_NONE)
                    for tile in _maskTiles(style.maskRepeat, originBox, position, size):
                        matrix = cairo.Matrix()
                        matrix.translate(tile.x, tile.y)
                        matrix.scale(size[0] / max(intrinsic[0], 1), size[1] / max(intrinsic[1], 1))
                        pattern.set_matrix(matrix)
                        ctx.save()
                        ctx.rectangle(tile.x, tile.y, tile.width, tile.height)
                        ctx.clip()
                        ctx.set_source(pattern)
                        ctx.paint()
                        ctx.restore()
            ctx.restore()
        ctx.pop_group_to_source()
        ctx.set_operator(cairo.OPERATOR_DEST_IN)
        ctx.paint()
        ctx.set_operator(cairo.OPERATOR_OVER)

    def _drawNodeCairo(self, ctx: Any, node: _Node) -> None:
        if node.kind == "#text":
            return
        style = self._style(node)
        if style.display == "none" or style.visibility == "hidden":
            return
        frame = self._snapFrame(node.frame)
        transforms = _resolveTransforms(_parseTransforms(style.transform), frame)
        clip = self._paintClip
        if clip is not None and not transforms and not _intersects(frame, clip):
            # Outside the damaged region: skip this node's own painting but
            # keep walking, children may still overlap the clip.
            for child in _stacked(node.children, self._style):
                if isinstance(child, _Node):
                    self._drawNodeCairo(ctx, child)
            return
        opacity = 1.0 if style.opacity is None else float(style.opacity)
        if opacity <= 0:
            return
        maskLayers = _parseMaskLayers(style.maskImage)
        rawRadius = style.borderRadius
        radius = float(rawRadius) if isinstance(rawRadius, (int, float)) else 0.0
        ctx.save()
        if transforms:
            affine = _cairoTransformTuple(style, frame)
            if affine is not None:
                import cairo

                ctx.transform(cairo.Matrix(*affine))
        backdrop = _parseFilters(style.backdropFilter)
        if backdrop:
            self._paintBackdropCairo(ctx, frame, radius, backdrop, style.cornerShape)
        filters = _parseFilters(style.filter)
        blur = next((entry.value for entry in filters if entry.kind == "blur"), 0.0)
        if filters:
            self._filterStack.append(filters)
        blendOperator = _cairoBlendOperator(style.mixBlendMode)
        isolate = str(style.isolation or "").strip().lower() == "isolate"
        useGroup = opacity < 1.0 or bool(maskLayers) or blendOperator is not None or isolate
        if useGroup:
            # CSS opacity, masks, blending and isolation are groups: draw the
            # subtree, then composite it once.
            ctx.push_group()
        if blur > 0:
            ctx.push_group()
        for shadow in _parseShadows(style.boxShadow):
            if not shadow.inset:
                self._drawShadowCairo(ctx, frame, radius, shadow, style.cornerShape)
        for entry in filters:
            if entry.kind == "drop-shadow" and entry.shadow is not None:
                self._drawShadowCairo(ctx, frame, radius, entry.shadow, style.cornerShape)
        clipX = style.overflowX if style.overflowX is not None else style.overflow
        clipY = style.overflowY if style.overflowY is not None else style.overflow
        clipValues = {"hidden", "scroll", "auto", "clip"}
        clipsX = clipX in clipValues
        clipsY = clipY in clipValues
        if clipsX and clipsY:
            self._roundedRect(
                ctx,
                frame.x,
                frame.y,
                frame.width,
                frame.height,
                radius,
                style.cornerShape,
                radii=_cornerRadii(style, radius),
            )
            ctx.clip()
        elif clipsX or clipsY:
            ctx.rectangle(
                frame.x if clipsX else -1e9,
                frame.y if clipsY else -1e9,
                frame.width if clipsX else 2e9,
                frame.height if clipsY else 2e9,
            )
            ctx.clip()
        self._clipPathCairo(ctx, style, frame)
        self._roundedRect(
            ctx,
            frame.x,
            frame.y,
            frame.width,
            frame.height,
            radius,
            style.cornerShape,
            radii=_cornerRadii(style, radius),
        )
        if style.backgroundColor:
            r, g, b, a = self._cairoColor(style.backgroundColor, 1.0)
            ctx.set_source_rgba(r, g, b, a)
            ctx.fill_preserve()
        gradient = _parseGradient(style.backgroundImage)
        if gradient is not None:
            self._paintGradientCairo(ctx, frame, gradient)
        for shadow in _parseShadows(style.boxShadow):
            if shadow.inset:
                self._drawInsetShadowCairo(ctx, frame, radius, shadow, style.cornerShape)
        if style.borderImage:
            borderImagePng = self.renderBorderImagePng(style, frame)
            if borderImagePng is not None:
                import io

                import cairo

                ctx.save()
                ctx.set_source_surface(
                    cairo.ImageSurface.create_from_png(io.BytesIO(borderImagePng)),
                    frame.x,
                    frame.y,
                )
                ctx.paint()
                ctx.restore()
        top, right, bottom, left = self._borderEdges(style)
        sides = ("Top", "Right", "Bottom", "Left")
        colors: list[str | None] = [
            getattr(style, f"border{side}Color") or style.borderColor for side in sides
        ]
        if any(colors) and max(top, right, bottom, left) > 0:
            r, g, b, a = self._cairoColor(colors[0], 1.0)
            ctx.set_source_rgba(r, g, b, a)
            styles = [
                (getattr(style, f"border{side}Style") or style.borderStyle or "solid").lower()
                for side in ("Top", "Right", "Bottom", "Left")
            ]
            if (
                top == right == bottom == left
                and len(set(colors)) == 1
                and all(item == "solid" for item in styles)
            ):
                width = top
                ctx.set_line_width(width)
                # inset the stroke so it stays inside the frame
                ctx.save()
                ctx.new_path()
                self._roundedRect(
                    ctx,
                    frame.x + width / 2,
                    frame.y + width / 2,
                    max(frame.width - width, 0.0),
                    max(frame.height - width, 0.0),
                    max(radius - width / 2, 0.0),
                    style.cornerShape,
                    radii=_insetRadii(_cornerRadii(style, radius), width / 2),
                )
                ctx.stroke()
                ctx.restore()
            else:
                if radius > 0:
                    ctx.save()
                    self._roundedRect(
                        ctx, frame.x, frame.y, frame.width, frame.height, radius, style.cornerShape
                    )
                    ctx.clip()
                ctx.new_path()
                edges = (
                    (top, frame.x, frame.y + top / 2, frame.x + frame.width, frame.y + top / 2),
                    (
                        right,
                        frame.x + frame.width - right / 2,
                        frame.y,
                        frame.x + frame.width - right / 2,
                        frame.y + frame.height,
                    ),
                    (
                        bottom,
                        frame.x,
                        frame.y + frame.height - bottom / 2,
                        frame.x + frame.width,
                        frame.y + frame.height - bottom / 2,
                    ),
                    (
                        left,
                        frame.x + left / 2,
                        frame.y,
                        frame.x + left / 2,
                        frame.y + frame.height,
                    ),
                )
                for (width, x1, y1, x2, y2), borderColor, borderStyle in zip(
                    edges, colors, styles, strict=True
                ):
                    if width <= 0 or borderColor is None or borderStyle in ("none", "hidden"):
                        continue
                    if y1 == y2:
                        y1, width = self._snapLine(y1, width)
                        y2 = y1
                    else:
                        x1, width = self._snapLine(x1, width)
                        x2 = x1
                    r, g, b, a = self._cairoColor(borderColor, 1.0)
                    ctx.set_source_rgba(r, g, b, a)
                    if borderStyle in ("dashed", "dotted"):
                        dash = width * (3 if borderStyle == "dashed" else 1)
                        gap = width * (2 if borderStyle == "dashed" else 1)
                        ctx.set_dash([dash, gap])
                    else:
                        ctx.set_dash([])
                    if borderStyle == "double":
                        ctx.set_line_width(max(width / 3, 1.0))
                        for shift in (-width / 3, width / 3):
                            if y1 == y2:
                                ctx.move_to(x1, y1 + shift)
                                ctx.line_to(x2, y2 + shift)
                            else:
                                ctx.move_to(x1 + shift, y1)
                                ctx.line_to(x2 + shift, y2)
                            ctx.stroke()
                    else:
                        ctx.set_line_width(width)
                        ctx.move_to(x1, y1)
                        ctx.line_to(x2, y2)
                        ctx.stroke()
                    ctx.set_dash([])
                if radius > 0:
                    ctx.restore()
        ctx.new_path()

        outlineWidth, outlineColor, outlineOffset, outlineStyle = _outlineParts(style)
        if outlineWidth > 0 and outlineStyle not in {"none", "hidden"}:
            red, green, blue, alpha = self._cairoColor(
                outlineColor or style.color or "#FAFAFA", 1.0
            )
            ctx.set_source_rgba(red, green, blue, alpha)
            if outlineStyle in ("dashed", "dotted"):
                dash = outlineWidth * (3 if outlineStyle == "dashed" else 1)
                gap = outlineWidth * (2 if outlineStyle == "dashed" else 1)
                ctx.set_dash([dash, gap])
            else:
                ctx.set_dash([])
            strokes = (
                ((outlineWidth / 3, outlineWidth / 6), (outlineWidth / 3, outlineWidth * 5 / 6))
                if outlineStyle == "double" and outlineWidth >= 3
                else ((outlineWidth, outlineWidth / 2),)
            )
            for strokeWidth, center in strokes:
                ctx.set_line_width(strokeWidth)
                outer = center + outlineOffset
                ctx.new_path()
                self._roundedRect(
                    ctx,
                    frame.x - outer,
                    frame.y - outer,
                    frame.width + 2 * outer,
                    frame.height + 2 * outer,
                    max(radius + outer, 0.0),
                    style.cornerShape,
                )
                ctx.stroke()
            ctx.set_dash([])

        if style.position == "sticky":
            stickyX, stickyY = _stickyOffset(
                frame,
                node.parent.frame if node.parent is not None else frame,
                self._paintScroll[0],
                self._paintScroll[1],
                top=_insetValue(style.top),
                right=_insetValue(style.right),
                bottom=_insetValue(style.bottom),
                left=_insetValue(style.left),
                viewport=self._scrollPort(node),
            )
            if stickyX or stickyY:
                ctx.translate(stickyX, stickyY)

        previousClip = self._paintClip
        previousScroll = self._paintScroll
        if node.scrollX or node.scrollY:
            ctx.translate(-node.scrollX, -node.scrollY)
            self._paintScroll = (
                previousScroll[0] + node.scrollX,
                previousScroll[1] + node.scrollY,
            )
            if previousClip is not None:
                self._paintClip = Frame(
                    previousClip.x + node.scrollX,
                    previousClip.y + node.scrollY,
                    previousClip.width,
                    previousClip.height,
                )

        if node.kind == "Text":
            self._drawTextCairo(ctx, node, style, frame, 1.0)
        elif node.kind == "Image":
            self._drawImageCairo(ctx, node, frame)
        elif node.kind == "Input":
            self._drawInputCairo(ctx, node, style, frame, 1.0)
        elif node.kind in ("Video", "Audio", "Embed"):
            self._drawMediaCairo(ctx, node, style, frame, 1.0)

        for child in _stacked(node.children, self._style):
            if child.kind == "#text":
                if node.kind != "Text" and child.frame is not None:
                    self._drawTextCairo(ctx, child, style, child.frame, 1.0, plain=True)
                continue
            self._drawNodeCairo(ctx, child)
            self._drawNodeScrollbarCairo(ctx, child)
        if blur > 0:
            group = ctx.pop_group()
            steps = max(1, min(int(blur), 6))
            for step in range(steps):
                angle = 2 * math.pi * step / steps
                ctx.save()
                ctx.translate(math.cos(angle) * blur / 2, math.sin(angle) * blur / 2)
                ctx.set_source(group)
                ctx.paint_with_alpha(1.0 / steps)
                ctx.restore()
        if maskLayers:
            self._paintMaskCairo(ctx, style, frame, maskLayers)
        if useGroup:
            ctx.pop_group_to_source()
            if blendOperator is not None:
                import cairo

                ctx.set_operator(getattr(cairo, blendOperator))
            if opacity < 1.0:
                ctx.paint_with_alpha(opacity)
            else:
                ctx.paint()
            if blendOperator is not None:
                import cairo

                ctx.set_operator(cairo.OPERATOR_OVER)
        if filters:
            self._filterStack.pop()
        self._paintClip = previousClip
        self._paintScroll = previousScroll
        ctx.restore()

    def _drawTextCairo(
        self, ctx: Any, node: _Node, style: Style, frame: Frame, opacity: float, plain: bool = False
    ) -> None:
        text = (
            str(node.text or "")
            if node.kind == "#text"
            else "".join(
                child.text
                for child in node.children
                if isinstance(child, _Node) and child.kind == "#text"
            )
        )
        if not text:
            return
        size = _fontSize(style)
        weight = self._selectCairoFont(ctx, style)
        rawLineHeight = style.lineHeight
        lineHeight = float(rawLineHeight) if isinstance(rawLineHeight, (int, float)) else size * 1.4
        r, g, b, a = self._cairoColor(style.color or "#FAFAFA", opacity)
        ctx.set_source_rgba(r, g, b, a)
        x, y0, maxWidth, _h = self._contentBox(style, frame)
        if plain:
            x, y0, maxWidth = frame.x, frame.y, frame.width
        ascent, descent = ctx.font_extents()[:2]
        # CSS centers the font box in the line box: add the half-leading so
        # the baseline matches a browser when line-height exceeds the font.
        halfLeading = max(lineHeight - (ascent + descent), 0.0) / 2
        x = self._snap(x)
        y = self._snap(y0 + halfLeading + ascent)
        key = (
            text,
            self._family(style),
            size,
            weight,
            maxWidth,
            self._scale,
            style.whiteSpace,
            style.textTransform,
            style.textOverflow,
            style.letterSpacing,
            style.textIndent,
            style.lineClamp,
            style.hyphens,
        )
        lines = self._textCache.get(key)
        if lines is None:
            lines = _textLines(
                text, maxWidth, lambda value: ctx.text_extents(value).x_advance, style
            )
            if len(self._textCache) > 1024:
                self._textCache.clear()
            self._textCache[key] = lines
        align = style.textAlign or "start"
        decoration = style.textDecorationLine or ""
        spacing = (
            float(style.letterSpacing) if isinstance(style.letterSpacing, (int, float)) else 0.0
        )
        indent = float(style.textIndent) if isinstance(style.textIndent, (int, float)) else 0.0
        shadows = _parseShadows(style.textShadow)
        for index, line in enumerate(lines):
            if not line:
                continue
            lineWidth = ctx.text_extents(line).x_advance + spacing * max(len(line) - 1, 0)
            offset = 0.0
            if align == "center":
                offset = (maxWidth - lineWidth) / 2
            elif align in ("right", "end"):
                offset = maxWidth - lineWidth
            lineX = x + offset + (indent if index == 0 else 0.0)
            lineY = y + index * lineHeight
            for shadow in shadows:
                sr, sg, sb, sa = self._cairoColor(shadow.color)
                ctx.set_source_rgba(sr, sg, sb, sa)
                for shadowX, shadowY in _blurOffsets(shadow.blur):
                    ctx.move_to(
                        lineX + shadow.offsetX + shadowX,
                        lineY + shadow.offsetY + shadowY,
                    )
                    ctx.show_text(line)
            ctx.set_source_rgba(r, g, b, a)
            if spacing:
                cursor = lineX
                for char in line:
                    ctx.move_to(cursor, lineY)
                    ctx.show_text(char)
                    ext = ctx.text_extents(char)
                    cursor += (ext.x_advance if hasattr(ext, "x_advance") else ext[4]) + spacing
            else:
                ctx.move_to(lineX, lineY)
                ctx.show_text(line)
            tokens = [
                token
                for token in decoration.lower().split()
                if token in ("underline", "overline", "line-through")
            ]
            if tokens:
                red, green, blue, alpha = self._cairoColor(
                    style.textDecorationColor or style.color or "#FAFAFA", opacity
                )
                ctx.set_source_rgba(red, green, blue, alpha)
                ctx.set_line_width(1)
                decorationStyle = str(style.textDecorationStyle or "solid").strip().lower()
                if decorationStyle == "dashed":
                    ctx.set_dash([3, 2])
                elif decorationStyle == "dotted":
                    ctx.set_dash([1, 1])
                else:
                    ctx.set_dash([])
                positions = []
                if "underline" in tokens:
                    positions.append(lineY + 2 + _underlineOffset(style))
                if "line-through" in tokens:
                    positions.append(lineY - ascent / 2)
                if "overline" in tokens:
                    positions.append(lineY - ascent)
                shifts = (-1, 1) if decorationStyle == "double" else (0,)
                for position in positions:
                    for shift in shifts:
                        if decorationStyle == "wavy":
                            ctx.move_to(lineX, position)
                            step, index = 4, 0
                            while index * step < lineWidth:
                                end = min(lineX + (index + 1) * step, lineX + lineWidth)
                                ctx.line_to(end, position + (1 if index % 2 else -1))
                                index += 1
                        else:
                            ctx.move_to(lineX, position + shift)
                            ctx.line_to(lineX + lineWidth, position + shift)
                ctx.stroke()
                ctx.set_dash([])

    def _drawMediaCairo(
        self, ctx: Any, node: _Node, style: Style, frame: Frame, opacity: float
    ) -> None:
        """Placeholder until native media widgets can be embedded."""
        import cairo

        source = str(node.props.get("src") or node.props.get("document") or "")
        name = Path(source).name if source else ""
        label = f"[{node.kind.lower()}] {name}".strip()
        ctx.select_font_face(self._family(style), cairo.FONT_SLANT_NORMAL, cairo.FONT_WEIGHT_NORMAL)
        ctx.set_font_size(_fontSize(style))
        red, green, blue, alpha = self._cairoColor(style.color or "#A1A1AA", opacity)
        ctx.set_source_rgba(red, green, blue, alpha)
        ctx.move_to(frame.x + 8, frame.y + frame.height / 2)
        ctx.show_text(label)

    def _drawImageCairo(self, ctx: Any, node: _Node, frame: Frame) -> None:
        src = node.props.get("src")
        if not src:
            return
        import cairo

        style = self._style(node)
        srcText = str(src)
        scale = max(self._scale, 0.5)
        intrinsic = self.measureImage(srcText)
        if intrinsic is None:
            intrinsic = Size(frame.width, frame.height)
        target = _objectFitRect(
            frame,
            intrinsic.width,
            intrinsic.height,
            style.objectFit,
            _objectPosition(style.objectPosition),
        )
        deviceWidth = max(1, round(target.width * scale))
        deviceHeight = max(1, round(target.height * scale))
        key = (srcText, deviceWidth, deviceHeight)
        image = self._imageCache.get(key)
        if image is None:
            image = self._renderImageCairo(cairo, srcText, deviceWidth, deviceHeight)
            if image is None:
                return
            if len(self._imageCache) > 256:
                self._imageCache.clear()
            self._imageCache[key] = image
        rawRadius = style.borderRadius
        radius = float(rawRadius) if isinstance(rawRadius, (int, float)) else 0.0
        ctx.save()
        self._roundedRect(
            ctx,
            frame.x,
            frame.y,
            frame.width,
            frame.height,
            radius,
            style.cornerShape,
            radii=_cornerRadii(style),
        )
        ctx.clip()
        ctx.translate(target.x, target.y)
        # The cached surface is at device resolution; undo the context scale.
        ctx.scale(1.0 / scale, 1.0 / scale)
        ctx.set_source_surface(image, 0, 0)
        ctx.paint()
        ctx.restore()

    def _renderImageCairo(self, cairo: Any, srcText: str, width: int, height: int) -> Any:
        """Rasterize an image once at draw size; the result is cached."""
        try:
            if _isSvgSource(srcText):
                import gi

                gi.require_version("Rsvg", "2.0")
                from gi.repository import Rsvg

                markup = _readSourceText(srcText)
                if markup is None:
                    return None
                handle = Rsvg.Handle.new_from_data(markup.encode("utf-8"))
                surface = cairo.ImageSurface(cairo.FORMAT_ARGB32, width, height)
                viewport = Rsvg.Rectangle()
                viewport.x = 0
                viewport.y = 0
                viewport.width = width
                viewport.height = height
                handle.render_document(cairo.Context(surface), viewport)
                surface.flush()
                return surface
            payload = readSourceBytes(srcText)
            if payload is not None:
                import io

                source = cairo.ImageSurface.create_from_png(io.BytesIO(payload))
                surface = cairo.ImageSurface(cairo.FORMAT_ARGB32, width, height)
                ctx = cairo.Context(surface)
                ctx.scale(
                    width / max(source.get_width(), 1),
                    height / max(source.get_height(), 1),
                )
                ctx.set_source_surface(source, 0, 0)
                ctx.paint()
                surface.flush()
                return surface
        except Exception:
            return None
        return None

    def _drawInputCairo(
        self, ctx: Any, node: _Node, style: Style, frame: Frame, opacity: float
    ) -> None:
        typeName = str(node.props.get("type") or "text").strip().lower()
        if typeName in (
            "checkbox",
            "radio",
            "range",
            "color",
            "file",
            "number",
            "search",
            "date",
            "time",
            "email",
            "url",
            "tel",
        ):
            png = self.renderInputControlPng(style, frame, typeName, node.props)
            if png is not None:
                import io

                import cairo

                ctx.save()
                ctx.set_source_surface(
                    cairo.ImageSurface.create_from_png(io.BytesIO(png)), frame.x, frame.y
                )
                ctx.paint()
                ctx.restore()
                if typeName in ("checkbox", "radio", "range", "color", "file"):
                    return
        value = str(node.props.get("value") or "")
        placeholder = str(node.props.get("placeholder") or "")
        focused = bool(node.props.get("_focused"))
        typeName = str(node.props.get("type") or "text").strip().lower()
        multiline = typeName in ("multiline", "textarea")
        display = "\u2022" * len(value) if typeName == "password" else value
        text = display or placeholder
        if not text and not focused:
            return
        import cairo

        isPlaceholder = not value and bool(placeholder)
        placeholderStyle = node.props.get("_placeholderStyle")
        renderStyle = (
            mergeStyles(style, placeholderStyle)
            if isPlaceholder and isinstance(placeholderStyle, Style)
            else style
        )
        size = _fontSize(renderStyle)
        weight = (
            cairo.FONT_WEIGHT_BOLD
            if str(renderStyle.fontWeight).lower() in {"bold", "700", "600", "semibold"}
            else cairo.FONT_WEIGHT_NORMAL
        )
        ctx.select_font_face(self._family(renderStyle), cairo.FONT_SLANT_NORMAL, weight)
        ctx.set_font_size(size)
        ctx.set_font_options(self._cairoFontOptions(cairo))
        ascent, descent = ctx.font_extents()[:2]
        rawLineHeight = renderStyle.lineHeight
        lineHeight = float(rawLineHeight) if isinstance(rawLineHeight, (int, float)) else size * 1.4
        color = renderStyle.color or ("#71717A" if not value else "#FAFAFA")
        red, green, blue, alpha = self._cairoColor(color, opacity)
        originX = frame.x + 2
        innerWidth = max(frame.width - 4, 0.0)
        clips = _textInputClips(style)
        if clips:
            ctx.save()
            ctx.rectangle(frame.x, frame.y, frame.width, frame.height)
            ctx.clip()

        caret = max(0, min(int(node.props.get("_caretIndex", len(display))), len(display)))
        anchor = max(0, min(int(node.props.get("_selectionAnchor", caret)), len(display)))

        if multiline:
            lines = _textLines(
                text,
                innerWidth,
                lambda entry: ctx.text_extents(entry).x_advance,
                replace(renderStyle, whiteSpace="pre-wrap"),
            )
            firstY = frame.y + 2 + ascent
        else:
            lines = [text]
            firstY = frame.y + frame.height / 2 + (ascent - descent) / 2

        # Single-line inputs scroll left so the caret stays visible, like an
        # HTML input; the GSk renderer does the same.
        shift = 0.0
        if not multiline and focused and innerWidth > 0 and display:
            extents = ctx.text_extents(display[:caret])
            shift = max(
                0.0,
                (extents.x_advance if hasattr(extents, "x_advance") else extents[4])
                + 2
                - innerWidth,
            )

        if anchor != caret and display:
            lower, upper = min(anchor, caret), max(anchor, caret)
            lowerExtents = ctx.text_extents(display[:lower])
            upperExtents = ctx.text_extents(display[:upper])
            startX = (
                originX
                - shift
                + (
                    lowerExtents.x_advance
                    if hasattr(lowerExtents, "x_advance")
                    else lowerExtents[4]
                )
            )
            endX = (
                originX
                - shift
                + (
                    upperExtents.x_advance
                    if hasattr(upperExtents, "x_advance")
                    else upperExtents[4]
                )
            )
            ctx.set_source_rgba(0.486, 0.361, 1.0, 0.35 * opacity)
            ctx.rectangle(
                startX,
                firstY - ascent,
                max(endX - startX, 1.0),
                ascent + descent,
            )
            ctx.fill()

        ctx.set_source_rgba(red, green, blue, alpha)
        for index, line in enumerate(lines):
            if not line:
                continue
            ctx.move_to(originX - shift, firstY + index * lineHeight)
            ctx.show_text(line)

        if focused and node.props.get("_caret", True):
            extents = ctx.text_extents(display[:caret]) if display else (0, 0, 0, 0, 0, 0)
            advance = extents.x_advance if hasattr(extents, "x_advance") else extents[4]
            caretX = self._snap(originX - shift + advance + 1)
            ctx.set_line_width(1)
            ctx.move_to(caretX, firstY - ascent)
            ctx.line_to(caretX, firstY + descent)
            ctx.stroke()

        if clips:
            ctx.restore()

    def _textInputShiftCairo(self, ctx: Any, node: _Node, style: Style, frame: Frame) -> float:
        """Horizontal offset that keeps the caret visible in a single-line input."""
        value = str(node.props.get("value") or "")
        typeName = str(node.props.get("type") or "text").strip().lower()
        display = "\u2022" * len(value) if typeName == "password" else value
        innerWidth = max(frame.width - 4, 0.0)
        if not display or innerWidth <= 0:
            return 0.0
        import cairo

        ctx.select_font_face(self._family(style), cairo.FONT_SLANT_NORMAL, cairo.FONT_WEIGHT_NORMAL)
        ctx.set_font_size(_fontSize(style))
        caret = max(0, min(int(node.props.get("_caretIndex", len(display))), len(display)))
        extents = ctx.text_extents(display[:caret])
        advance = float(extents.x_advance if hasattr(extents, "x_advance") else extents[4])
        return max(0.0, advance + 2 - innerWidth)

    def _textInputIndexAtCairo(
        self,
        ctx: Any,
        node: _Node,
        style: Style,
        frame: Frame,
        x: float,
        shift: float | None = None,
    ) -> int:
        """Character index under *x* in a single-line Input, for mouse selection."""
        value = str(node.props.get("value") or "")
        typeName = str(node.props.get("type") or "text").strip().lower()
        display = "\u2022" * len(value) if typeName == "password" else value
        if not display:
            return 0
        import cairo

        ctx.select_font_face(self._family(style), cairo.FONT_SLANT_NORMAL, cairo.FONT_WEIGHT_NORMAL)
        ctx.set_font_size(_fontSize(style))
        if shift is None:
            shift = self._textInputShiftCairo(ctx, node, style, frame)
        target = x - (frame.x + 2) + shift
        best = 0
        bestDistance = abs(target)
        for index in range(1, len(display) + 1):
            extents = ctx.text_extents(display[:index])
            distance = abs(
                (extents.x_advance if hasattr(extents, "x_advance") else extents[4]) - target
            )
            if distance < bestDistance:
                best, bestDistance = index, distance
        return best


def _tagAttr(tag: str, name: str) -> str | None:
    match = re.search(rf'\b{name}="([^"]+)"', tag)
    return match.group(1) if match is not None else None


def _restoreInlineSvgs(svg: str, sources: list[str | None]) -> str:
    """Replace Skia's rasterized inline SVG images with nested vector SVG."""

    def replace(match: re.Match[str]) -> str:
        tag = match.group(0)
        imageId = _tagAttr(tag, "id")
        if imageId is None or not imageId.startswith("img_"):
            return tag
        suffix = imageId[4:]
        if not suffix.isdigit():
            return tag
        index = int(suffix)
        if index >= len(sources) or sources[index] is None:
            return tag
        markup = sources[index]
        if markup is None:
            return tag
        sourceMatch = re.search(r"<svg\b([^>]*)>(.*)</svg>", markup.strip(), re.I | re.S)
        if sourceMatch is None:
            return tag
        attrs, inner = sourceMatch.groups()
        for attr in ("width", "height", "x", "y", "id"):
            attrs = re.sub(rf"\s{attr}\s*=\s*(\"[^\"]*\"|'[^']*')", "", attrs, flags=re.I)
        width = _tagAttr(tag, "width") or "24"
        height = _tagAttr(tag, "height") or "24"
        return f'<svg id="{imageId}"{attrs} width="{width}" height="{height}">{inner}</svg>'

    return re.sub(r"<image\b[^>]*/?>", replace, svg, flags=re.I)


def _isSvgSource(source: str) -> bool:
    """Whether *source* contains or references SVG markup."""
    if source.lstrip().startswith("<svg"):
        return True
    if sourceScheme(source) == "data":
        header = source[5:].partition(",")[0].lower()
        return "image/svg+xml" in header or "image/svg" in header
    clean = source.split("?", 1)[0].split("#", 1)[0]
    return Path(clean).suffix.lower() == ".svg"


def _readSourceText(source: str) -> str | None:
    """Read bounded source bytes as UTF-8 text."""
    if source.lstrip().startswith("<svg"):
        return source
    data = readSourceBytes(source)
    if data is None:
        return None
    return data.decode("utf-8")


def _rasterSvgMarkup(markup: str, frame: Frame) -> Any:
    # Preferred: Skia's own SVG DOM, available wherever skia-python is.
    if skia is not None and hasattr(skia, "SVGDOM"):
        try:
            w = max(1, int(frame.width or 24))
            h = max(1, int(frame.height or 24))
            dom = skia.SVGDOM.MakeFromStream(skia.MemoryStream(markup.encode("utf-8")))
            if dom is not None:
                surface = skia.Surface(w, h)
                dom.setContainerSize(skia.Size.Make(w, h))
                dom.render(surface.getCanvas())
                return surface.makeImageSnapshot()
        except Exception:
            pass
    # Fallback: rasterize via librsvg/cairo when available.
    try:
        import cairo
        import gi

        gi.require_version("Rsvg", "2.0")
        from gi.repository import Rsvg

        w = max(1, int(frame.width or 24))
        h = max(1, int(frame.height or 24))
        handle = Rsvg.Handle.new_from_data(markup.encode("utf-8"))
        surface = cairo.ImageSurface(cairo.FORMAT_ARGB32, w, h)
        ctx = cairo.Context(surface)
        viewport = Rsvg.Rectangle()
        viewport.x = 0
        viewport.y = 0
        viewport.width = w
        viewport.height = h
        handle.render_document(ctx, viewport)
        surface.flush()
        data = bytes(surface.get_data())
        if skia is None:
            return None
        return skia.Image.frombytes(data, (w, h), skia.kBGRA_8888_ColorType)
    except Exception:
        return None


def _intersects(a: Frame, b: Frame) -> bool:
    return (
        a.x < b.x + b.width
        and b.x < a.x + a.width
        and a.y < b.y + b.height
        and b.y < a.y + a.height
    )


def _union(a: Frame, b: Frame) -> Frame:
    x0 = min(a.x, b.x)
    y0 = min(a.y, b.y)
    x1 = max(a.x + a.width, b.x + b.width)
    y1 = max(a.y + a.height, b.y + b.height)
    return Frame(x0, y0, x1 - x0, y1 - y0)


_ANIMATABLE = (
    "backgroundColor",
    "backgroundImage",
    "borderColor",
    "borderRadius",
    "boxShadow",
    "color",
    "filter",
    "opacity",
    "outlineColor",
    "textShadow",
    "transform",
)

_TRANSITION_ALIASES = {
    "background-color": "backgroundColor",
    "border-radius": "borderRadius",
    "border-color": "borderColor",
}


def _transitionDuration(style: Style) -> float | None:
    """Duration in seconds, from ``transitionDuration`` or ``transition``."""
    raw: Any = style.transitionDuration
    if raw is None:
        raw = style.transition
    if raw is None:
        return None
    if isinstance(raw, (int, float)) and not isinstance(raw, bool):
        return max(float(raw), 0.0) / 1000.0
    match = re.search(r"(\d+(?:\.\d+)?)\s*(ms|s)", str(raw))
    if match is None:
        return None
    value = float(match.group(1))
    return value if match.group(2) == "s" else value / 1000.0


def _transitionDelay(style: Style) -> float:
    """Delay in seconds, from ``transitionDelay`` or the ``transition`` shorthand."""
    raw: Any = style.transitionDelay
    if raw is None:
        raw = style.transition
    if raw is None:
        return 0.0
    if isinstance(raw, (int, float)) and not isinstance(raw, bool):
        return max(float(raw), 0.0) / 1000.0
    shorthand = style.transitionDelay is None
    # Only top-level commas separate transitions: cubic-bezier(0.4, 0, ...) has its own.
    parts = _splitTopLevel(str(raw), ",")
    text = parts[0] if parts else ""
    times = re.findall(r"(?<![\w.])(-?(?:\d+(?:\.\d+)?|\.\d+))(ms|s)\b", text)
    # In the shorthand, the first time is the duration and the second the delay:
    # a lone time is a duration, never a delay.
    if shorthand:
        times = times[1:2]
    if not times:
        return 0.0
    value, unit = times[0]
    number = float(value)
    return number if unit == "s" else number / 1000.0


def _transitionEasing(style: Style) -> str:
    """Timing function, from ``transitionTimingFunction`` or the shorthand."""
    raw = style.transitionTimingFunction
    if raw is None and style.transition:
        text = str(style.transition)
        function = re.search(
            r"(cubic-bezier\([^)]*\)|steps\([^)]*\)|linear\([^)]*\)|spring\([^)]*\))", text
        )
        if function is not None:
            return function.group(1)
        for keyword in (
            "ease-in-out",
            "ease-in",
            "ease-out",
            "ease",
            "linear",
            "step-start",
            "step-end",
        ):
            if re.search(rf"\b{re.escape(keyword)}\b", text):
                return keyword
    return str(raw or "ease")


def _transitionProperties(style: Style) -> set[str] | None:
    """Properties opted into transitions, or ``None`` for all of them."""
    raw = style.transitionProperty
    if raw is None:
        return None
    names = {part.strip() for part in str(raw).split(",") if part.strip()}
    if not names or "all" in names:
        return None
    return {_TRANSITION_ALIASES.get(name, name) for name in names}


_DISCRETE_TRANSITION_PROPERTIES = ("display", "contentVisibility", "visibility")


def _allowDiscreteTransitions(style: Style) -> bool:
    raw = style.transitionBehavior
    if raw is None and isinstance(style.transition, str):
        raw = style.transition
    return isinstance(raw, str) and "allow-discrete" in raw.lower()


def _parseColor(value: Any) -> tuple[float, float, float, float] | None:
    if not isinstance(value, str):
        return None
    return _parseCssColor(value)


@dataclass(frozen=True)
class Shadow:
    """One parsed ``box-shadow`` entry."""

    offsetX: float
    offsetY: float
    blur: float
    spread: float
    color: str
    inset: bool = False


@dataclass(frozen=True)
class Transform:
    """One parsed transform function."""

    kind: str
    x: float = 0.0
    y: float = 0.0
    percentX: bool = False
    percentY: bool = False
    axis: str | None = None
    matrix: tuple[float, float, float, float, float, float] | None = None


@dataclass(frozen=True)
class Filter:
    """One parsed filter function."""

    kind: str
    value: float = 1.0
    shadow: Shadow | None = None


@dataclass(frozen=True)
class Scrollbar:
    """Thumb geometry of a scrollable area."""

    axis: str
    track: Frame
    thumb: Frame


def _textInputClips(style: Style) -> bool:
    """Inputs clip their text by default; explicit `visible` opts out."""
    values = {style.overflow, style.overflowX, style.overflowY}
    return "visible" not in values


def _scrollbarThickness(style: Style) -> float:
    """Rendered scrollbar thickness in px, including CSS `scrollbar-width`."""
    raw: Any = style.scrollbarWidth
    if raw is None:
        return 4.0
    if isinstance(raw, bool):
        return 4.0
    if isinstance(raw, (int, float)):
        return max(float(raw), 0.0)
    value = str(raw).strip().lower()
    if value in {"", "thin"}:
        return 4.0
    if value == "none":
        return 0.0
    if value in {"auto", "thick"}:
        return 8.0
    if value in {"0", "0px"}:
        return 0.0
    match = re.fullmatch(r"(\d+(?:\.\d+)?)(px)?", value)
    if match is not None:
        return max(float(match.group(1)), 0.0)
    return 4.0


def _splitCssColorList(value: str) -> list[str]:
    """Split a CSS color list without splitting inside `rgb(...)` / `var(...)`."""
    parts: list[str] = []
    current = ""
    depth = 0
    for char in value:
        if char == "(":
            depth += 1
        elif char == ")":
            depth = max(depth - 1, 0)
        if char.isspace() and depth == 0:
            if current:
                parts.append(current)
                current = ""
        else:
            current += char
    if current:
        parts.append(current)
    return parts


def _scrollbarColors(style: Style) -> tuple[str, str, float, float]:
    """Return thumb, track, thumb-alpha, track-alpha for scrollbar painting."""
    rawColor = (style.scrollbarColor or "").strip()
    rawLower = rawColor.lower()
    parts = (
        _splitCssColorList(rawColor)
        if rawColor and rawLower not in {"auto", "none", "initial", "inherit", "unset"}
        else []
    )
    customThumb = style.scrollbarThumbColor
    customTrack = style.scrollbarTrackColor
    thumbColor = customThumb or (parts[0] if parts else "#71717B")
    trackColor = customTrack or (parts[1] if len(parts) > 1 else "#71717B")
    customized = bool(rawColor and rawLower not in {"auto", "none", "initial", "inherit", "unset"})
    customized = customized or bool(customThumb or customTrack)
    thumbAlpha = 1.0 if customized else 0.55
    trackAlpha = 1.0 if customized else 0.12
    return thumbColor, trackColor, thumbAlpha, trackAlpha


def _scrollbarRadius(style: Style) -> float | None:
    """Optional scrollbar corner radius in px; `0` renders square corners."""
    raw: Any = style.scrollbarRadius
    if raw is None or raw == "":
        return None
    if isinstance(raw, bool):
        return None
    if isinstance(raw, (int, float)):
        return max(float(raw), 0.0)
    value = str(raw).strip().lower()
    match = re.fullmatch(r"(\d+(?:\.\d+)?)(px)?", value)
    if match is None:
        return None
    return max(float(match.group(1)), 0.0)


def _scrollbar(
    track: Frame,
    content: float,
    viewport: float,
    offset: float,
    axis: str = "y",
) -> Scrollbar | None:
    """Thumb geometry for *track*, or ``None`` when the content fits."""
    if content <= viewport or viewport <= 0:
        return None
    length = track.height if axis == "y" else track.width
    if length <= 0:
        return None
    thumbLength = min(max(length * viewport / content, min(length, 24.0)), length)
    maximum = content - viewport
    position = 0.0 if maximum <= 0 else (offset / maximum) * (length - thumbLength)
    position = max(0.0, min(position, length - thumbLength))
    if axis == "y":
        thumb = Frame(track.x, track.y + position, track.width, thumbLength)
    else:
        thumb = Frame(track.x + position, track.y, thumbLength, track.height)
    return Scrollbar(axis, track, thumb)


@dataclass(frozen=True)
class AnimationSpec:
    """A parsed CSS ``animation`` shorthand."""

    name: str
    duration: float
    delay: float = 0.0
    timing: str = "ease"
    iterations: float = 1.0
    direction: str = "normal"
    fill: str = "none"
    playState: str = "running"
    composition: str = "replace"
    timeline: str = ""
    rangeStart: str = ""
    rangeEnd: str = ""

    @property
    def key(self) -> tuple[object, ...]:
        return (
            self.name,
            self.duration,
            self.delay,
            self.timing,
            self.iterations,
            self.direction,
            self.fill,
            self.timeline,
            self.rangeStart,
            self.rangeEnd,
        )


@dataclass
class _CssAnimation:
    node: _Node
    key: tuple[object, ...]
    spec: AnimationSpec
    keyframes: Any
    start: float
    finished: bool = False
    started: bool = False
    iteration: int = 0
    pausedProgress: float | None = None
    pausedAt: float | None = None

    def progress(self, elapsed: float) -> tuple[float, bool]:
        """Return (eased progress, finished)."""
        spec = self.spec
        time = elapsed - spec.delay
        index = 0.0 if time <= 0 else time / spec.duration
        finished = not math.isinf(spec.iterations) and index >= spec.iterations
        if finished:
            if spec.fill in ("forwards", "both"):
                index = max(spec.iterations - 1e-9, 0.0)
            else:
                return 1.0, True
        iteration = int(index)
        fraction = index - iteration
        if (
            spec.direction == "reverse"
            or (spec.direction == "alternate" and iteration % 2 == 1)
            or (spec.direction == "alternate-reverse" and iteration % 2 == 0)
        ):
            fraction = 1 - fraction
        return _easing(spec.timing, fraction), finished


_FILTER_CALL = re.compile(r"([a-zA-Z-]+)\(([^)]*)\)")


def _numberOrPercent(token: str) -> float | None:
    text = token.strip().lower()
    try:
        if text.endswith("%"):
            return float(text[:-1]) / 100
        return float(text)
    except ValueError:
        return None


@dataclass(frozen=True)
class GradientStop:
    offset: float
    color: str


@dataclass(frozen=True)
class Gradient:
    kind: str
    stops: tuple[GradientStop, ...]
    angle: float = 180.0
    positionX: float = 0.5
    positionY: float = 0.5
    repeating: bool = False


_GRADIENT_CALL = re.compile(r"((?:repeating-)?(linear|radial|conic))-gradient\(", re.I)


def _gradientFraction(token: str, default: float = 0.5) -> float:
    text = token.strip().lower()
    if text in {"left", "top"}:
        return 0.0
    if text in {"right", "bottom"}:
        return 1.0
    if text == "center":
        return 0.5
    if text.endswith("%"):
        with contextlib.suppress(ValueError):
            return float(text[:-1]) / 100
    return default


def _gradientAngle(token: str) -> float | None:
    text = token.strip().lower()
    if text.startswith("to "):
        sides = set(text[3:].split())
        horizontal = 1 if "right" in sides else (-1 if "left" in sides else 0)
        vertical = 1 if "bottom" in sides else (-1 if "top" in sides else 0)
        if not horizontal and not vertical:
            return None
        return math.degrees(math.atan2(horizontal, -vertical)) % 360
    try:
        if text.endswith("deg"):
            return float(text[:-3]) % 360
        if text.endswith("turn"):
            return (float(text[:-4]) * 360) % 360
        if text.endswith("grad"):
            return (float(text[:-4]) * 0.9) % 360
        if text.endswith("rad"):
            return math.degrees(float(text[:-3])) % 360
        return float(text) % 360
    except ValueError:
        return None


def _parseStops(args: list[str]) -> list[GradientStop]:
    raw: list[tuple[str, float | None]] = []
    for part in args:
        tokens = _splitTokens(part)
        if not tokens:
            continue
        color = None
        offset = None
        for token in tokens:
            if color is None and _parseCssColor(token) is not None:
                color = token
            elif offset is None and token.endswith("%"):
                with contextlib.suppress(ValueError):
                    offset = float(token[:-1]) / 100
            elif offset is None and token.endswith("deg"):
                with contextlib.suppress(ValueError):
                    offset = float(token[:-3]) / 360
        if color is not None:
            raw.append((color, offset))
    if len(raw) < 2:
        return []
    if raw[0][1] is None:
        raw[0] = (raw[0][0], 0.0)
    if raw[-1][1] is None:
        raw[-1] = (raw[-1][0], 1.0)
    index = 0
    while index < len(raw):
        if raw[index][1] is not None:
            index += 1
            continue
        start = index - 1
        end = index
        while end < len(raw) and raw[end][1] is None:
            end += 1
        low = raw[start][1] or 0.0
        high = raw[end][1] or 1.0
        count = end - start
        for step in range(1, count):
            raw[start + step] = (raw[start + step][0], low + (high - low) * step / count)
        index = end
    stops: list[GradientStop] = []
    last = 0.0
    for color, offset in raw:
        last = max(last, min(max(offset or 0.0, 0.0), 1.0))
        stops.append(GradientStop(last, color))
    return stops


def _parseGradient(value: Any) -> Gradient | None:
    """Parse a CSS ``linear-gradient()`` or ``radial-gradient()``."""
    if not isinstance(value, str):
        return None
    text = value.strip()
    match = _GRADIENT_CALL.search(text)
    if match is None:
        return None
    depth = 1
    index = match.end()
    while index < len(text) and depth:
        if text[index] == "(":
            depth += 1
        elif text[index] == ")":
            depth -= 1
        index += 1
    body = text[match.end() : index - 1]
    args = [argument.strip() for argument in _splitTopLevel(body, ",") if argument.strip()]
    firstStop = 0
    for position, argument in enumerate(args):
        if any(_parseCssColor(token) is not None for token in _splitTokens(argument)):
            firstStop = position
            break
    else:
        return None
    prelude = args[:firstStop]
    stops = _parseStops(args[firstStop:])
    if len(stops) < 2:
        return None
    kind = match.group(2).lower()
    repeating = match.group(1).lower().startswith("repeating")
    if kind == "linear":
        angle = 180.0
        if prelude:
            parsed = _gradientAngle(prelude[0])
            if parsed is not None:
                angle = parsed
        return Gradient(kind, tuple(stops), angle=angle, repeating=repeating)
    positionX = 0.5
    positionY = 0.5
    tokens = _splitTokens(" ".join(prelude))
    if "at" in tokens:
        at = tokens.index("at")
        coordinates = tokens[at + 1 : at + 3]
        if len(coordinates) == 2:
            positionX = _gradientFraction(coordinates[0])
            positionY = _gradientFraction(coordinates[1])
    if kind == "conic":
        angle = 0.0
        if "from" in tokens:
            index = tokens.index("from")
            if index + 1 < len(tokens):
                parsed = _gradientAngle(tokens[index + 1])
                if parsed is not None:
                    angle = parsed
        return Gradient(
            kind,
            tuple(stops),
            angle=angle,
            positionX=positionX,
            positionY=positionY,
            repeating=repeating,
        )
    return Gradient(
        kind,
        tuple(stops),
        positionX=positionX,
        positionY=positionY,
        repeating=repeating,
    )


@dataclass(frozen=True)
class ClipPath:
    """A parsed CSS ``clip-path`` shape."""

    kind: str
    values: tuple[tuple[float, bool], ...] = ()
    radius: float = 0.0
    text: str = ""


def _parseMaskLayers(value: Any) -> list[str]:
    if not isinstance(value, str) or not value.strip():
        return []
    return [
        part.strip()
        for part in _splitTopLevel(value, ",")
        if part.strip() and part.strip().lower() != "none"
    ]


def _maskLength(token: str, base: float, automatic: float | None) -> float | None:
    text = token.strip().lower()
    if text in ("auto", ""):
        return automatic
    if text.endswith("%"):
        with contextlib.suppress(ValueError):
            return base * float(text[:-1]) / 100
        return automatic
    value = _lengthValue(text)
    return automatic if value is None else value


def _maskSizePair(value: Any, frame: Frame, intrinsic: tuple[float, float]) -> tuple[float, float]:
    width, height = intrinsic
    tokens = _splitTokens(str(value or "auto"))[:2]
    first = tokens[0] if tokens else "auto"
    second = tokens[1] if len(tokens) > 1 else "auto"
    lower = first.lower()
    if lower in ("cover", "contain") and width > 0 and height > 0:
        scaleX = frame.width / width
        scaleY = frame.height / height
        factor = max(scaleX, scaleY) if lower == "cover" else min(scaleX, scaleY)
        return width * factor, height * factor
    resolvedWidth = _maskLength(first, frame.width, None)
    resolvedHeight = _maskLength(second, frame.height, None)
    if resolvedWidth is None and resolvedHeight is None:
        return width, height
    if resolvedWidth is None:
        resolvedWidth = (resolvedHeight or height) * width / height if height else width
    if resolvedHeight is None:
        resolvedHeight = resolvedWidth * height / width if width else height
    return resolvedWidth, resolvedHeight


def _maskPositionPair(value: Any, frame: Frame, size: tuple[float, float]) -> tuple[float, float]:
    freeX = max(frame.width - size[0], 0.0)
    freeY = max(frame.height - size[1], 0.0)
    tokens = _splitTokens(str(value or "0% 0%"))

    def resolve(token: str, free: float) -> float:
        text = token.strip().lower()
        if text in ("left", "top"):
            return 0.0
        if text in ("right", "bottom"):
            return free
        if text == "center":
            return free / 2
        if text.endswith("%"):
            with contextlib.suppress(ValueError):
                return free * float(text[:-1]) / 100
            return 0.0
        return _lengthValue(text) or 0.0

    if len(tokens) == 1:
        token = tokens[0]
        if token.lower() in ("top", "bottom"):
            return freeX / 2, resolve(token, freeY)
        return resolve(token, freeX), freeY / 2
    return resolve(tokens[0], freeX), resolve(tokens[1], freeY)


def _maskAxisTiles(
    mode: str, extent: float, position: float, length: float
) -> list[tuple[float, float]]:
    """(start, size) tiles along one axis for a mask-repeat value."""
    if length <= 0 or extent <= 0:
        return [(position, length)]
    if mode == "space":
        count = max(int(extent // length), 1)
        if count == 1:
            return [(0.0, length)]
        gap = (extent - count * length) / (count - 1)
        return [(index * (length + gap), length) for index in range(count)]
    if mode == "round":
        count = max(round(extent / length), 1)
        stretched = extent / count
        return [(index * stretched, stretched) for index in range(count)]
    if mode == "repeat":
        start = position % length - length
        count = min(int(extent / length) + 3, 512)
        return [(start + index * length, length) for index in range(count)]
    return [(position, length)]


def _maskTiles(
    repeat: Any, frame: Frame, position: tuple[float, float], size: tuple[float, float]
) -> list[Frame]:
    if size[0] <= 0 or size[1] <= 0:
        return []
    tokens = str(repeat or "repeat").split()
    modeX = tokens[0].lower()
    modeY = tokens[1].lower() if len(tokens) > 1 else modeX
    if modeX == "repeat-x":
        modeX, modeY = "repeat", "no-repeat"
    elif modeX == "repeat-y":
        modeX, modeY = "no-repeat", "repeat"
    tilesX = _maskAxisTiles(modeX, frame.width, position[0], size[0])
    tilesY = _maskAxisTiles(modeY, frame.height, position[1], size[1])
    return [
        Frame(frame.x + x, frame.y + y, width, height)
        for x, width in tilesX
        for y, height in tilesY
    ]


def _shapeLength(token: str, base: float) -> float:
    text = token.strip().lower()
    if text.endswith("%"):
        with contextlib.suppress(ValueError):
            return base * float(text[:-1]) / 100
        return 0.0
    value = _lengthValue(text)
    return 0.0 if value is None else value


def _shapePoint(tokens: list[str], frame: Frame) -> tuple[float, float] | None:
    if len(tokens) < 2:
        return None
    return (
        frame.x + _shapeLength(tokens[0], frame.width),
        frame.y + _shapeLength(tokens[1], frame.height),
    )


def _shapePairs(tokens: list[str], frame: Frame) -> list[tuple[float, float]]:
    pairs: list[tuple[float, float]] = []
    index = 0
    while index + 1 < len(tokens):
        pair = _shapePoint(tokens[index : index + 2], frame)
        if pair is None:
            break
        pairs.append(pair)
        index += 2
    return pairs


def _parseShapePath(text: str, frame: Frame) -> Any:
    """CSS ``shape()`` path built in absolute coordinates."""
    assert skia is not None
    chunks = _splitTopLevel(text, ",")
    path = skia.Path()
    started = False
    current = (0.0, 0.0)
    control = (0.0, 0.0)
    for chunk in chunks:
        tokens = chunk.split()
        if not tokens:
            continue
        command = tokens[0].lower()
        rest = tokens[1:]
        if command == "from":
            point = _shapePoint(rest, frame)
            if point is None:
                return None
            path.moveTo(*point)
            current = point
            started = True
        elif command in ("move", "line"):
            if rest and rest[0].lower() == "to":
                rest = rest[1:]
            point = _shapePoint(rest, frame)
            if point is None:
                return None
            if command == "move":
                path.moveTo(*point)
            else:
                path.lineTo(*point)
            current = point
        elif command == "curve":
            if rest and rest[0].lower() == "to":
                rest = rest[1:]
            pairs = _shapePairs(rest, frame)
            if len(pairs) >= 3:
                path.cubicTo(*pairs[0], *pairs[1], *pairs[2])
                control = pairs[1]
                current = pairs[2]
            elif len(pairs) == 2:
                path.quadTo(*pairs[0], *pairs[1])
                control = pairs[0]
                current = pairs[1]
            elif len(pairs) == 1:
                path.lineTo(*pairs[0])
                current = pairs[0]
            else:
                return None
        elif command == "smooth":
            if rest and rest[0].lower() == "to":
                rest = rest[1:]
            point = _shapePoint(rest, frame)
            if point is None:
                return None
            reflected = (2 * current[0] - control[0], 2 * current[1] - control[1])
            path.quadTo(*reflected, *point)
            control = reflected
            current = point
        elif command == "arc":
            if rest and rest[0].lower() == "to":
                rest = rest[1:]
            point = _shapePoint(rest, frame)
            if point is None:
                return None
            # Arc parameters are not applied: approximate with a line.
            path.lineTo(*point)
            current = point
        elif command == "close":
            path.close()
    return path if started else None


def _clipValue(token: str) -> tuple[float, bool] | None:
    text = token.strip().lower()
    if text.endswith("%"):
        with contextlib.suppress(ValueError):
            return float(text[:-1]), True
        return None
    number = _lengthValue(text)
    return (number, False) if number is not None else None


def _parseClipPath(value: Any) -> ClipPath | None:
    """Parse inset(), circle(), ellipse() or polygon() (others unsupported)."""
    if not isinstance(value, str):
        return None
    match = re.fullmatch(
        r"\s*(inset|circle|ellipse|polygon|path|shape|rect|xywh)\((.*)\)\s*",
        value,
        re.S | re.I,
    )
    if match is None:
        return None
    kind = match.group(1).lower()
    body = match.group(2).strip()
    if kind == "path":
        return ClipPath("path", text=body.strip().strip("'\""))
    if kind == "shape":
        return ClipPath("shape", text=body)
    if kind in ("rect", "xywh"):
        radius = 0.0
        if "round" in body:
            body, _, roundText = body.partition("round")
            radius = _lengthValue(roundText.strip()) or 0.0
        parts = [parsed for token in body.split() if (parsed := _clipValue(token)) is not None]
        if len(parts) < 4:
            return None
        return ClipPath(kind, tuple(parts[:4]), radius)
    if kind == "polygon":
        body = re.sub(r"\b(evenodd|nonzero)\b", "", body, flags=re.I).strip()
        values: list[tuple[float, bool]] = []
        for pair in body.split(","):
            for token in pair.split()[:2]:
                parsed = _clipValue(token)
                if parsed is not None:
                    values.append(parsed)
        if len(values) < 6:
            return None
        return ClipPath(kind, tuple(values))
    if kind in ("circle", "ellipse"):
        shape, _, positionText = body.partition("at")
        radii = [parsed for token in shape.split() if (parsed := _clipValue(token)) is not None]
        position = [
            parsed for token in positionText.split() if (parsed := _clipValue(token)) is not None
        ]
        if not position:
            position = [(0.5, True), (0.5, True)]
        return ClipPath(kind, tuple(radii + position))
    radius = 0.0
    shape = body
    if "round" in body:
        shape, _, roundText = body.partition("round")
        radius = _lengthValue(roundText.strip()) or 0.0
    parts = [parsed for token in shape.split() if (parsed := _clipValue(token)) is not None]
    if not parts:
        return None
    top = parts[0]
    right = parts[1] if len(parts) > 1 else top
    bottom = parts[2] if len(parts) > 2 else top
    left = parts[3] if len(parts) > 3 else right
    return ClipPath(kind, (top, right, bottom, left), radius)


def _gradientColorAt(
    stops: tuple[GradientStop, ...], position: float
) -> tuple[float, float, float, float]:
    """Interpolated RGBA color of *stops* at *position* (0..1)."""
    if not stops:
        return (0.0, 0.0, 0.0, 0.0)
    first = _parseCssColor(stops[0].color) or (0.0, 0.0, 0.0, 1.0)
    if position <= stops[0].offset:
        return first
    last = _parseCssColor(stops[-1].color) or (0.0, 0.0, 0.0, 1.0)
    if position >= stops[-1].offset:
        return last
    for start, end in itertools.pairwise(stops):
        if start.offset <= position <= end.offset:
            span = end.offset - start.offset
            ratio = 0.0 if span <= 0 else (position - start.offset) / span
            colorA = _parseCssColor(start.color) or (0.0, 0.0, 0.0, 1.0)
            colorB = _parseCssColor(end.color) or (0.0, 0.0, 0.0, 1.0)
            return (
                colorA[0] + (colorB[0] - colorA[0]) * ratio,
                colorA[1] + (colorB[1] - colorA[1]) * ratio,
                colorA[2] + (colorB[2] - colorA[2]) * ratio,
                colorA[3] + (colorB[3] - colorA[3]) * ratio,
            )
    return last


def _rgbaHex(color: tuple[float, float, float, float]) -> str:
    red, green, blue, alpha = (round(max(0.0, min(channel, 1.0)) * 255) for channel in color)
    if alpha >= 255:
        return f"#{red:02X}{green:02X}{blue:02X}"
    return f"#{red:02X}{green:02X}{blue:02X}{alpha:02X}"


def _tiledStops(stops: tuple[GradientStop, ...]) -> tuple[GradientStop, ...]:
    """Repeat the stop pattern over 0..1 for CSS repeating gradients."""
    if len(stops) < 2:
        return stops
    start = stops[0].offset
    period = stops[-1].offset - start
    if period <= 0:
        return stops
    tiled: list[GradientStop] = []
    shift = math.floor((0.0 - start) / period)
    while start + shift * period < 1.0:
        for stop in stops:
            offset = stop.offset + shift * period
            if 0.0 <= offset <= 1.0:
                tiled.append(GradientStop(offset, stop.color))
        shift += 1
    if not tiled:
        return stops
    tiled.sort(key=lambda stop: stop.offset)
    if tiled[0].offset > 0:
        color = _gradientColorAt(stops, start + ((0.0 - start) % period))
        tiled.insert(0, GradientStop(0.0, _rgbaHex(color)))
    if tiled[-1].offset < 1:
        color = _gradientColorAt(stops, start + ((1.0 - start) % period))
        tiled.append(GradientStop(1.0, _rgbaHex(color)))
    return tuple(tiled)


def _parseFilters(value: Any) -> list[Filter]:
    """Parse a CSS ``filter`` / ``backdrop-filter`` value."""
    if not isinstance(value, str):
        return []
    text = value.strip().lower()
    if not text or text == "none":
        return []
    filters: list[Filter] = []
    for match in _FILTER_CALL.finditer(text):
        kind = match.group(1).strip()
        args = match.group(2).strip()
        if kind == "blur":
            length = _lengthValue(args)
            if length is not None:
                filters.append(Filter("blur", length))
        elif kind in {"brightness", "contrast", "saturate"}:
            number = _numberOrPercent(args)
            if number is not None:
                filters.append(Filter(kind, number))
        elif kind in {"grayscale", "sepia", "invert"}:
            number = _numberOrPercent(args)
            if number is not None:
                filters.append(Filter(kind, min(max(number, 0.0), 1.0)))
        elif kind == "hue-rotate":
            angle = _angleValue(args)
            if angle is not None:
                filters.append(Filter(kind, angle))
        elif kind == "drop-shadow":
            shadows = _parseShadows(args)
            if shadows:
                filters.append(Filter("drop-shadow", 0.0, shadows[0]))
    return filters


_ColorMatrix = tuple[float, ...]


def _matrix(*rows: tuple[float, ...]) -> _ColorMatrix:
    return tuple(value for row in rows for value in row)


_IDENTITY_MATRIX: _ColorMatrix = _matrix(
    (1.0, 0.0, 0.0, 0.0, 0.0),
    (0.0, 1.0, 0.0, 0.0, 0.0),
    (0.0, 0.0, 1.0, 0.0, 0.0),
    (0.0, 0.0, 0.0, 1.0, 0.0),
)


def _lerpMatrix(target: _ColorMatrix, amount: float) -> _ColorMatrix:
    return tuple(
        identity + (value - identity) * amount
        for identity, value in zip(_IDENTITY_MATRIX, target, strict=True)
    )


def _saturateMatrix(amount: float) -> _ColorMatrix:
    return _matrix(
        (0.213 + 0.787 * amount, 0.715 - 0.715 * amount, 0.072 - 0.072 * amount, 0.0, 0.0),
        (0.213 - 0.213 * amount, 0.715 + 0.285 * amount, 0.072 - 0.072 * amount, 0.0, 0.0),
        (0.213 - 0.213 * amount, 0.715 - 0.715 * amount, 0.072 + 0.928 * amount, 0.0, 0.0),
        (0.0, 0.0, 0.0, 1.0, 0.0),
    )


def _hueRotateMatrix(degrees: float) -> _ColorMatrix:
    radians = math.radians(degrees)
    cos = math.cos(radians)
    sin = math.sin(radians)
    return _matrix(
        (
            0.213 + cos * 0.787 - sin * 0.213,
            0.715 - cos * 0.715 - sin * 0.715,
            0.072 - cos * 0.072 + sin * 0.928,
            0.0,
            0.0,
        ),
        (
            0.213 - cos * 0.213 + sin * 0.143,
            0.715 + cos * 0.285 + sin * 0.140,
            0.072 - cos * 0.072 - sin * 0.283,
            0.0,
            0.0,
        ),
        (
            0.213 - cos * 0.213 - sin * 0.787,
            0.715 - cos * 0.715 + sin * 0.715,
            0.072 + cos * 0.928 + sin * 0.072,
            0.0,
            0.0,
        ),
        (0.0, 0.0, 0.0, 1.0, 0.0),
    )


def _filterOperation(filter: Filter) -> _ColorMatrix | None:
    if filter.kind == "brightness":
        amount = filter.value
        return _matrix(
            (amount, 0.0, 0.0, 0.0, 0.0),
            (0.0, amount, 0.0, 0.0, 0.0),
            (0.0, 0.0, amount, 0.0, 0.0),
            (0.0, 0.0, 0.0, 1.0, 0.0),
        )
    if filter.kind == "contrast":
        amount = filter.value
        offset = 0.5 * (1 - amount)
        return _matrix(
            (amount, 0.0, 0.0, 0.0, offset),
            (0.0, amount, 0.0, 0.0, offset),
            (0.0, 0.0, amount, 0.0, offset),
            (0.0, 0.0, 0.0, 1.0, 0.0),
        )
    if filter.kind == "saturate":
        return _saturateMatrix(filter.value)
    if filter.kind == "hue-rotate":
        return _hueRotateMatrix(filter.value)
    if filter.kind == "grayscale":
        full = _matrix(
            (0.2126, 0.7152, 0.0722, 0.0, 0.0),
            (0.2126, 0.7152, 0.0722, 0.0, 0.0),
            (0.2126, 0.7152, 0.0722, 0.0, 0.0),
            (0.0, 0.0, 0.0, 1.0, 0.0),
        )
        return _lerpMatrix(full, filter.value)
    if filter.kind == "sepia":
        full = _matrix(
            (0.393, 0.769, 0.189, 0.0, 0.0),
            (0.349, 0.686, 0.168, 0.0, 0.0),
            (0.272, 0.534, 0.131, 0.0, 0.0),
            (0.0, 0.0, 0.0, 1.0, 0.0),
        )
        return _lerpMatrix(full, filter.value)
    if filter.kind == "invert":
        full = _matrix(
            (-1.0, 0.0, 0.0, 0.0, 1.0),
            (0.0, -1.0, 0.0, 0.0, 1.0),
            (0.0, 0.0, -1.0, 0.0, 1.0),
            (0.0, 0.0, 0.0, 1.0, 0.0),
        )
        return _lerpMatrix(full, filter.value)
    return None


def _composeColorMatrices(outer: _ColorMatrix, inner: _ColorMatrix) -> _ColorMatrix:
    """outer(inner(color)) as a single 4x5 matrix."""
    result: list[float] = []
    for row in range(4):
        for column in range(5):
            value = sum(outer[row * 5 + index] * inner[index * 5 + column] for index in range(4))
            if column == 4:
                value += outer[row * 5 + 4]
            result.append(value)
    return tuple(result)


def _filterMatrix(filters: list[Filter]) -> _ColorMatrix | None:
    """The combined color matrix of *filters*, or ``None`` if there is none."""
    matrix: _ColorMatrix | None = None
    for filter in filters:
        operation = _filterOperation(filter)
        if operation is None:
            continue
        matrix = operation if matrix is None else _composeColorMatrices(operation, matrix)
    return matrix


def _applyColorMatrix(
    matrix: _ColorMatrix, color: tuple[float, float, float, float]
) -> tuple[float, float, float, float]:
    red, green, blue, alpha = color
    result = []
    for row in range(4):
        offset = row * 5
        value = (
            matrix[offset] * red
            + matrix[offset + 1] * green
            + matrix[offset + 2] * blue
            + matrix[offset + 3] * alpha
            + matrix[offset + 4]
        )
        result.append(max(0.0, min(value, 1.0)))
    return (result[0], result[1], result[2], result[3])


_TIMING_KEYWORDS = {
    "linear",
    "ease",
    "ease-in",
    "ease-out",
    "ease-in-out",
    "step-start",
    "step-end",
}
_DIRECTION_KEYWORDS = {"normal", "reverse", "alternate", "alternate-reverse"}
_FILL_KEYWORDS = {"none", "forwards", "backwards", "both"}
_PLAY_KEYWORDS = {"running", "paused"}


def _timeValue(token: str) -> float | None:
    text = token.strip().lower()
    try:
        if text.endswith("ms"):
            return float(text[:-2]) / 1000
        if text.endswith("s"):
            return float(text[:-1])
    except ValueError:
        return None
    return None


def _parseAnimation(value: Any) -> AnimationSpec | None:
    """Parse a CSS ``animation`` shorthand."""
    if not isinstance(value, str) or not value.strip():
        return None
    name = ""
    times: list[float] = []
    timing = "ease"
    iterations = 1.0
    direction = "normal"
    fill = "none"
    playState = "running"
    for token in _splitTokens(value):
        lower = token.lower()
        time = _timeValue(lower)
        if time is not None:
            times.append(time)
            continue
        if lower in _TIMING_KEYWORDS or lower.startswith(
            ("cubic-bezier(", "steps(", "linear(", "spring(")
        ):
            timing = lower
        elif lower in _DIRECTION_KEYWORDS:
            direction = lower
        elif lower in _FILL_KEYWORDS:
            fill = lower
        elif lower in _PLAY_KEYWORDS:
            playState = lower
        elif lower == "infinite":
            iterations = math.inf
        else:
            number = _numberOrPercent(lower)
            if (
                number is not None
                and not lower.endswith("%")
                and lower.replace(".", "", 1).isdigit()
            ):
                iterations = float(number)
            else:
                name = token
    duration = times[0] if times else 0.0
    delay = times[1] if len(times) > 1 else 0.0
    if not name or duration <= 0:
        return None
    return AnimationSpec(name, duration, delay, timing, iterations, direction, fill, playState)


def _parseAnimationList(value: Any) -> list[AnimationSpec]:
    if not isinstance(value, str) or not value.strip():
        return []
    return [
        spec
        for part in _splitTopLevel(value, ",")
        if (spec := _parseAnimation(part.strip())) is not None
    ]


def _animationPart(value: Any, index: int) -> str | None:
    if not isinstance(value, str) or not value.strip():
        return None
    parts = _splitTopLevel(value, ",")
    if not parts:
        return None
    return parts[index % len(parts)].strip()


def _animationIterations(value: Any) -> float | None:
    if value is None:
        return None
    text = str(value).strip().lower()
    if text == "infinite":
        return math.inf
    with contextlib.suppress(ValueError):
        return max(0.0, float(text))
    return None


def _animationSpecs(style: Style) -> list[AnimationSpec]:
    """Specs from the ``animation`` shorthand plus the longhand overrides."""
    shorthand = _parseAnimationList(style.animation)
    names = (
        [part.strip() for part in _splitTopLevel(style.animationName, ",")]
        if isinstance(style.animationName, str) and style.animationName.strip()
        else []
    )
    if not names:
        return [
            _applyAnimationLonghands(style, index, spec.name, spec)
            for index, spec in enumerate(shorthand)
        ]
    specs = []
    for index, name in enumerate(names):
        base = shorthand[index] if index < len(shorthand) else None
        specs.append(_applyAnimationLonghands(style, index, name, base))
    return specs


def _applyAnimationLonghands(
    style: Style, index: int, name: str, base: AnimationSpec | None
) -> AnimationSpec:
    durationText = _animationPart(style.animationDuration, index)
    delayText = _animationPart(style.animationDelay, index)
    duration = _timeValue(durationText) if durationText else None
    delay = _timeValue(delayText) if delayText else None
    timing = _animationPart(style.animationTimingFunction, index)
    iterations = _animationIterations(_animationPart(style.animationIterationCount, index))
    direction = _animationPart(style.animationDirection, index)
    fill = _animationPart(style.animationFillMode, index)
    playState = _animationPart(style.animationPlayState, index)
    timeline = _animationPart(style.animationTimeline, index) or ""
    rangeStart = _animationPart(style.animationRangeStart, index) or ""
    rangeEnd = _animationPart(style.animationRangeEnd, index) or ""
    rawRange = _animationPart(style.animationRange, index)
    if rawRange and not (rangeStart or rangeEnd):
        parts = rawRange.split()
        rangeStart = parts[0] if parts else ""
        rangeEnd = " ".join(parts[1:]) if len(parts) > 1 else ""
    return AnimationSpec(
        name=name,
        duration=duration if duration is not None else (base.duration if base else 0.0),
        delay=delay if delay is not None else (base.delay if base else 0.0),
        timing=timing or (base.timing if base else "ease"),
        iterations=iterations if iterations is not None else (base.iterations if base else 1.0),
        direction=direction or (base.direction if base else "normal"),
        fill=fill or (base.fill if base else "none"),
        playState=playState or (base.playState if base else "running"),
        composition=(_animationPart(style.animationComposition, index) or "replace").lower(),
        timeline=timeline or (base.timeline if base else ""),
        rangeStart=rangeStart or (base.rangeStart if base else ""),
        rangeEnd=rangeEnd or (base.rangeEnd if base else ""),
    )


def _cubicBezier(x1: float, y1: float, x2: float, y2: float, t: float) -> float:
    """Solve the CSS cubic-bezier timing function for *t*."""
    t = max(0.0, min(t, 1.0))
    if not 0.0 <= x1 <= 1.0 or not 0.0 <= x2 <= 1.0:
        return t

    def sample(parameter: float, first: float, second: float) -> float:
        inverse = 1 - parameter
        return (
            3 * inverse * inverse * parameter * first
            + 3 * inverse * parameter * parameter * second
            + parameter * parameter * parameter
        )

    low, high = 0.0, 1.0
    for _ in range(24):
        middle = (low + high) / 2
        if sample(middle, x1, x2) < t:
            low = middle
        else:
            high = middle
    return sample((low + high) / 2, y1, y2)


def _stepsEasing(count: int, position: str, t: float) -> float:
    t = max(0.0, min(t, 1.0))
    if count <= 0:
        return t
    position = position or "end"
    if position in ("start", "jump-start"):
        return min(1.0, (math.floor(t * count) + 1) / count)
    if position == "jump-none":
        if count <= 1:
            return t
        return math.floor(t * count) / (count - 1) if t < 1 else 1.0
    if position == "jump-both":
        return (math.floor(t * count) + 1) / (count + 1)
    return math.floor(t * count) / count if t < 1 else 1.0


def _linearEasing(stops: str, t: float) -> float:
    """CSS linear() easing with numeric stops (percentages optional)."""
    values: list[tuple[float, float]] = []
    tokens = _splitTopLevel(stops, ",")
    for index, token in enumerate(tokens):
        text = token.strip()
        if not text:
            continue
        match = re.fullmatch(r"(-?[\d.]+)(%)?", text)
        if match is None:
            continue
        number = float(match.group(1)) / (100 if match.group(2) else 1)
        position = index / max(len(tokens) - 1, 1)
        values.append((position, number))
    if not values:
        return t
    t = max(0.0, min(t, 1.0))
    for (startAt, startValue), (endAt, endValue) in itertools.pairwise(values):
        if startAt <= t <= endAt:
            span = endAt - startAt
            ratio = 0.0 if span <= 0 else (t - startAt) / span
            return startValue + (endValue - startValue) * ratio
    return values[-1][1] if t >= values[-1][0] else values[0][1]


def _rangePercent(text: str, default: float) -> float:
    """Percentage of an ``animation-range`` component, or a keyword default."""
    text = text.strip().lower()
    if not text:
        return default
    match = re.search(r"(-?[\d.]+)%", text)
    if match is not None:
        return float(match.group(1))
    if "cover" in text:
        return 0.0 if default <= 50 else 100.0
    if "contain" in text:
        return 25.0 if default <= 50 else 75.0
    if "entry" in text:
        return 0.0 if default <= 50 else 50.0
    if "exit" in text:
        return 50.0 if default <= 50 else 100.0
    return default


def _timelineProgress(node: _Node, spec: AnimationSpec) -> float | None:
    """Progress 0..1 of a scroll/view timeline for *node*, or ``None``."""
    timeline = spec.timeline.strip().lower()
    if not timeline or timeline in ("auto", "none"):
        return None
    isView = timeline.startswith("view")
    axis = "x" if ("inline" in timeline or re.search(r"\bx\b", timeline)) else "y"
    sourceMatch = re.search(r":([\w-]+)\s*\)", timeline)
    sourceId = sourceMatch.group(1) if sourceMatch else None
    container = node.parent
    while container is not None:
        if sourceId is not None:
            if str(container.props.get("id")) == sourceId:
                break
        else:
            content = _contentExtent(container)
            if (
                container.scrollX
                or container.scrollY
                or (axis == "y" and content.height > container.frame.height + 0.5)
                or (axis == "x" and content.width > container.frame.width + 0.5)
            ):
                break
        container = container.parent
    if container is None:
        return None
    viewport = container.frame.height if axis == "y" else container.frame.width
    content = _contentExtent(container)
    extent = content.height if axis == "y" else content.width
    offset = container.scrollY if axis == "y" else container.scrollX
    if isView:
        nodeStart = (
            node.frame.y - container.frame.y if axis == "y" else node.frame.x - container.frame.x
        )
        nodeSize = node.frame.height if axis == "y" else node.frame.width
        span = viewport + nodeSize
        raw = ((offset - (nodeStart - viewport)) / span * 100) if span else 0.0
    else:
        raw = (offset / (extent - viewport) * 100) if extent > viewport else 0.0
    start = _rangePercent(spec.rangeStart, 0.0)
    end = _rangePercent(spec.rangeEnd, 100.0)
    if end <= start:
        end = start + 100
    mapped = (raw - start) / (end - start)
    if mapped < 0 and spec.fill not in ("backwards", "both"):
        return None
    if mapped > 1 and spec.fill not in ("forwards", "both"):
        return None
    return max(0.0, min(mapped, 1.0))


def _easing(name: str, t: float) -> float:
    t = max(0.0, min(t, 1.0))
    text = name.strip().lower()
    if text == "linear":
        return t
    if text == "ease":
        return _cubicBezier(0.25, 0.1, 0.25, 1.0, t)
    if text == "ease-in":
        return _cubicBezier(0.42, 0.0, 1.0, 1.0, t)
    if text == "ease-out":
        return _cubicBezier(0.0, 0.0, 0.58, 1.0, t)
    if text == "ease-in-out":
        return _cubicBezier(0.42, 0.0, 0.58, 1.0, t)
    if text == "step-start":
        return _stepsEasing(1, "start", t)
    if text == "step-end":
        return _stepsEasing(1, "end", t)
    if text.startswith("cubic-bezier(") and text.endswith(")"):
        numbers = [
            number
            for number in (_numberOrPercent(token) for token in text[13:-1].split(","))
            if number is not None
        ]
        if len(numbers) == 4:
            return _cubicBezier(numbers[0], numbers[1], numbers[2], numbers[3], t)
        return t
    if text.startswith("steps(") and text.endswith(")"):
        parts = [part.strip() for part in text[6:-1].split(",")]
        with contextlib.suppress(ValueError):
            return _stepsEasing(int(parts[0]), parts[1] if len(parts) > 1 else "end", t)
        return t
    if text.startswith("linear(") and text.endswith(")"):
        return _linearEasing(text[7:-1], t)
    if text.startswith("spring(") and text.endswith(")"):
        # Approximate a spring with a damped sine over the unit interval.
        numbers = [
            number
            for number in (_numberOrPercent(token) for token in text[7:-1].split(","))
            if number is not None
        ]
        stiffness = numbers[0] if numbers else 100.0
        damping = numbers[1] if len(numbers) > 1 else 10.0
        frequency = math.sqrt(max(stiffness, 1.0)) / 10
        decay = damping / 20
        return 1 - math.exp(-decay * t) * math.cos(frequency * t * math.pi * 2)
    if text in _TIMING_KEYWORDS:
        return _cubicBezier(0.25, 0.1, 0.25, 1.0, t)
    return t


def _lerp(start: float, end: float, ratio: float) -> float:
    return start + (end - start) * ratio


def _renderInterpolatedTransforms(
    start: list[Transform], end: list[Transform], ratio: float
) -> str:
    remaining = list(end)
    output: list[str] = []
    for left in start:
        matchIndex = next(
            (
                index
                for index, right in enumerate(remaining)
                if right.kind == left.kind
                and (left.kind not in ("translate", "scale") or right.axis == left.axis)
            ),
            None,
        )
        if matchIndex is None:
            return ""
        right = remaining.pop(matchIndex)
        kind = left.kind
        if kind == "translate":
            if left.percentX != right.percentX or left.percentY != right.percentY:
                return ""
            xUnit = "%" if left.percentX else "px"
            yUnit = "%" if left.percentY else "px"
            if left.axis == "x":
                output.append(f"translateX({_lerp(left.x, right.x, ratio):g}{xUnit})")
            elif left.axis == "y":
                output.append(f"translateY({_lerp(left.y, right.y, ratio):g}{yUnit})")
            else:
                output.append(
                    f"translate("
                    f"{_lerp(left.x, right.x, ratio):g}{xUnit} "
                    f"{_lerp(left.y, right.y, ratio):g}{yUnit})"
                )
        elif kind == "scale":
            if left.axis == "x":
                output.append(f"scaleX({_lerp(left.x, right.x, ratio):g})")
            elif left.axis == "y":
                output.append(f"scaleY({_lerp(left.y, right.y, ratio):g})")
            else:
                output.append(
                    f"scaleX({_lerp(left.x, right.x, ratio):g}) "
                    f"scaleY({_lerp(left.y, right.y, ratio):g})"
                )
        elif kind in ("rotate", "rotateX", "rotateY", "rotateZ", "skewX", "skewY"):
            output.append(f"{kind}({_lerp(left.x, right.x, ratio):g}deg)")
        elif kind == "translateZ":
            output.append(f"translateZ({_lerp(left.x, right.x, ratio):g}px)")
        elif kind == "scaleZ":
            output.append(f"scaleZ({_lerp(left.x, right.x, ratio):g})")
        elif kind == "perspective":
            output.append(f"perspective({_lerp(left.x, right.x, ratio):g}px)")
        else:
            return ""
    if remaining:
        return ""
    return " ".join(output)


def _interpolateTransform(start: str, end: str, ratio: float) -> str | None:
    first = _parseTransforms(start)
    second = _parseTransforms(end)
    if not first or len(first) != len(second):
        return None
    rendered = _renderInterpolatedTransforms(first, second, ratio)
    return rendered or None


_INTERPOLATION_TOKEN = re.compile(r"[^\s,]+|,")


def _interpolateTokenLists(start: str, end: str, ratio: float) -> str | None:
    """Interpolate parallel token lists (shadows, filters, gradients...)."""
    first = _INTERPOLATION_TOKEN.findall(start)
    second = _INTERPOLATION_TOKEN.findall(end)
    if not first or len(first) != len(second):
        return None
    output: list[str] = []
    for left, right in zip(first, second, strict=True):
        if left == right:
            output.append(left)
            continue
        if left == "," or right == ",":
            return None
        leftMatch = re.fullmatch(r"(-?[\d.]+)([a-z%]*)", left.lower())
        rightMatch = re.fullmatch(r"(-?[\d.]+)([a-z%]*)", right.lower())
        if leftMatch and rightMatch and leftMatch.group(2) == rightMatch.group(2):
            value = (
                float(leftMatch.group(1))
                + (float(rightMatch.group(1)) - float(leftMatch.group(1))) * ratio
            )
            output.append(f"{value:g}{leftMatch.group(2)}")
            continue
        leftColor = _parseColor(left)
        rightColor = _parseColor(right)
        if leftColor is not None and rightColor is not None:
            channels = [
                leftColor[index] + (rightColor[index] - leftColor[index]) * ratio
                for index in range(4)
            ]
            red, green, blue, alpha = (round(channel * 255) for channel in channels)
            if alpha >= 255:
                output.append(f"#{red:02X}{green:02X}{blue:02X}")
            else:
                output.append(f"#{red:02X}{green:02X}{blue:02X}{alpha:02X}")
            continue
        return None
    text = ""
    for token in output:
        if token == ",":
            text = text.rstrip() + ", "
        elif text:
            text += token + " "
        else:
            text = token + " "
    return text.strip()


_FUNCTION_CALL_RE = re.compile(r"([a-zA-Z-]+)\(([^()]*)\)")


def _interpolateFunctions(start: str, end: str, ratio: float) -> str | None:
    """Interpolate matching function lists such as ``blur(0px) blur(4px)``."""
    first = list(_FUNCTION_CALL_RE.finditer(start))
    second = list(_FUNCTION_CALL_RE.finditer(end))
    if not first or len(first) != len(second):
        return None
    if [item.group(1) for item in first] != [item.group(1) for item in second]:
        return None
    if _FUNCTION_CALL_RE.sub("", start) != _FUNCTION_CALL_RE.sub("", end):
        return None
    output = ""
    last = 0
    for left, right in zip(first, second, strict=True):
        output += start[last : left.start()]
        arguments = _interpolateTokenLists(left.group(2), right.group(2), ratio)
        if arguments is None:
            return None
        output += f"{left.group(1)}({arguments})"
        last = left.end()
    output += start[last:]
    return output


def _interpolatedValue(start: str, end: str, ratio: float) -> str:
    if "(" in start and "(" in end:
        transformed = _interpolateTransform(start, end, ratio)
        if transformed is not None:
            return transformed
        functions = _interpolateFunctions(start, end, ratio)
        if functions is not None:
            return functions
    first = re.fullmatch(r"\s*(-?[\d.]+)\s*([a-z%]*)\s*", start.lower())
    second = re.fullmatch(r"\s*(-?[\d.]+)\s*([a-z%]*)\s*", end.lower())
    if first and second and first.group(2) == second.group(2):
        value = float(first.group(1)) + (float(second.group(1)) - float(first.group(1))) * ratio
        return f"{value:g}{first.group(2)}"
    interpolated = _interpolate(start, end, ratio)
    if isinstance(interpolated, float):
        return f"{interpolated:g}"
    tokens = _interpolateTokenLists(start, end, ratio)
    if tokens is not None:
        return tokens
    return str(interpolated)


def _interpolateDeclarations(keyframes: Any, progress: float) -> dict[str, str]:
    """The declarations of a keyframes set at *progress* (0..1)."""
    tracks: dict[str, list[tuple[float, str]]] = {}
    for frame in keyframes.frames:
        for name, value in frame.declarations.items():
            tracks.setdefault(name, []).append((frame.offset, value))
    result: dict[str, str] = {}
    for name, track in tracks.items():
        track.sort()
        if progress <= track[0][0]:
            result[name] = track[0][1]
            continue
        if progress >= track[-1][0]:
            result[name] = track[-1][1]
            continue
        for (offsetA, valueA), (offsetB, valueB) in itertools.pairwise(track):
            if offsetA <= progress <= offsetB:
                span = offsetB - offsetA
                ratio = 0.0 if span <= 0 else (progress - offsetA) / span
                result[name] = _interpolatedValue(valueA, valueB, ratio)
                break
    return result


def _splitTokens(value: str) -> list[str]:
    """Split on top-level whitespace, keeping functions such as rgb(...) whole."""
    parts: list[str] = []
    current = ""
    depth = 0
    for char in value:
        if char == "(":
            depth += 1
        elif char == ")":
            depth = max(depth - 1, 0)
        if char.isspace() and depth == 0:
            if current:
                parts.append(current)
                current = ""
            continue
        current += char
    if current:
        parts.append(current)
    return parts


def _splitTopLevel(value: str, separator: str) -> list[str]:
    parts: list[str] = []
    current = ""
    depth = 0
    for char in value:
        if char == "(":
            depth += 1
        elif char == ")":
            depth = max(depth - 1, 0)
        if char == separator and depth == 0:
            parts.append(current)
            current = ""
            continue
        current += char
    parts.append(current)
    return [part for part in parts if part.strip()]


# -- corner shapes -------------------------------------------------------

_CORNER_SHAPE_KEYWORDS: dict[str, float] = {
    "round": 1.0,
    "squircle": 2.0,
    "bevel": 0.0,
    "square": math.inf,
    "scoop": -1.0,
    "notch": -math.inf,
}


_PAGE_SIZES_MM: dict[str, tuple[float, float]] = {
    "a3": (297.0, 420.0),
    "a4": (210.0, 297.0),
    "a5": (148.0, 210.0),
    "b4": (250.0, 353.0),
    "b5": (176.0, 250.0),
    "letter": (215.9, 279.4),
    "legal": (215.9, 355.6),
    "ledger": (279.4, 431.8),
    "tabloid": (279.4, 431.8),
}


def _pageLength(token: Any) -> float | None:
    """CSS length in PDF points (1pt = 1/72in)."""
    match = re.fullmatch(r"\s*(-?[\d.]+)\s*(px|pt|mm|cm|in|pc|q)?\s*", str(token).strip().lower())
    if match is None:
        return None
    value = float(match.group(1))
    unit = match.group(2) or "px"
    factors = {
        "px": 0.75,
        "pt": 1.0,
        "mm": 72 / 25.4,
        "cm": 72 / 2.54,
        "in": 72.0,
        "pc": 12.0,
        "q": 72 / 101.6,
    }
    return value * factors[unit]


def _pageSize(value: Any, width: float, height: float) -> tuple[float, float]:
    if not value:
        return float(width), float(height)
    text = str(value).strip().lower()
    orientation = "landscape" if "landscape" in text else "portrait" if "portrait" in text else None
    for name, (millimetresX, millimetresY) in _PAGE_SIZES_MM.items():
        if re.search(rf"\b{name}\b", text):
            pageWidth = millimetresX * 72 / 25.4
            pageHeight = millimetresY * 72 / 25.4
            if orientation == "landscape":
                pageWidth, pageHeight = max(pageWidth, pageHeight), min(pageWidth, pageHeight)
            elif orientation == "portrait":
                pageWidth, pageHeight = min(pageWidth, pageHeight), max(pageWidth, pageHeight)
            return pageWidth, pageHeight
    lengths = [length for token in _splitTokens(text) if (length := _pageLength(token)) is not None]
    if len(lengths) >= 2:
        return lengths[0], lengths[1]
    if len(lengths) == 1:
        return lengths[0], lengths[0]
    return float(width), float(height)


def _pageMargins(value: Any) -> tuple[float, float, float, float]:
    """(top, right, bottom, left) margins in points."""
    if not value:
        return 0.0, 0.0, 0.0, 0.0
    lengths = [_pageLength(token) or 0.0 for token in _splitTokens(str(value))[:4]]
    if not lengths:
        return 0.0, 0.0, 0.0, 0.0
    top = lengths[0]
    right = lengths[1] if len(lengths) > 1 else top
    bottom = lengths[2] if len(lengths) > 2 else top
    left = lengths[3] if len(lengths) > 3 else right
    return top, right, bottom, left


def _cornerShapeExponent(token: str) -> float | None:
    """CSS corner-shape keyword or superellipse() function to its exponent."""
    text = token.strip().lower()
    keyword = _CORNER_SHAPE_KEYWORDS.get(text)
    if keyword is not None:
        return keyword
    if text.startswith("superellipse(") and text.endswith(")"):
        inner = text[len("superellipse(") : -1].strip()
        if inner in {"infinity", "+infinity"}:
            return math.inf
        if inner == "-infinity":
            return -math.inf
        try:
            return float(inner)
        except ValueError:
            return None
    return None


def _cornerShapeExponents(value: Any) -> tuple[float, float, float, float]:
    """Expand the 1-4 value shorthand to top-left, top-right, bottom-right, bottom-left."""
    if not isinstance(value, str):
        return (1.0, 1.0, 1.0, 1.0)
    tokens = _splitTokens(value)[:4]
    if not tokens:
        return (1.0, 1.0, 1.0, 1.0)
    if len(tokens) == 1:
        expanded = [tokens[0]] * 4
    elif len(tokens) == 2:
        expanded = [tokens[0], tokens[1], tokens[0], tokens[1]]
    elif len(tokens) == 3:
        expanded = [tokens[0], tokens[1], tokens[2], tokens[1]]
    else:
        expanded = tokens
    exponents: list[float] = []
    for token in expanded:
        exponent = _cornerShapeExponent(token)
        if exponent is None:
            return (1.0, 1.0, 1.0, 1.0)
        exponents.append(exponent)
    return (exponents[0], exponents[1], exponents[2], exponents[3])


def _superellipseOffset(u: float, exponent: float) -> float:
    """Return v for (1-u)^m + (1-v)^m = 1, with m = 2**exponent."""
    # Very large or small exponents are numerically indistinguishable from
    # the square and notch limits; keep the exact endpoints there.
    if exponent >= 12:
        return 0.0 if u > 0 else 1.0
    if exponent <= -12:
        return 1.0 if u < 1 else 0.0
    m = 2.0**exponent
    power = (1.0 - u) ** m
    if power >= 1.0:
        return 0.0
    return -math.expm1(math.log1p(-power) / m)


def _cornerPoints(
    corner: tuple[float, float],
    ex: tuple[float, float],
    ey: tuple[float, float],
    radius: float,
    exponent: float,
    reverse: bool,
) -> list[tuple[float, float]]:
    """Points along one corner, from the ey tangent to the ex tangent."""
    cx, cy = corner
    entry = (cx + radius * ey[0], cy + radius * ey[1])
    exitPoint = (cx + radius * ex[0], cy + radius * ex[1])

    points: list[tuple[float, float]]
    if exponent >= 12:  # square: follow both edges through the corner
        points = [entry, corner, exitPoint]
    elif exponent <= -12:  # notch: follow both edges through the opposite corner
        far = (
            cx + radius * (ex[0] + ey[0]),
            cy + radius * (ex[1] + ey[1]),
        )
        points = [entry, far, exitPoint]
    elif abs(exponent) < 1e-9:  # bevel: straight line
        points = [entry, exitPoint]
    else:
        steps = 16
        points = []
        for index in range(steps + 1):
            u = index / steps
            v = _superellipseOffset(u, exponent)
            points.append(
                (
                    cx + radius * (u * ex[0] + v * ey[0]),
                    cy + radius * (u * ex[1] + v * ey[1]),
                )
            )
    if reverse:
        points.reverse()
    return points


def _cursorFor(style: Style | None, fallback: str) -> str:
    """CSS ``cursor`` when set, else the backend's contextual cursor."""
    if style is not None and isinstance(style.cursor, str) and style.cursor.strip():
        return style.cursor.strip().lower()
    return fallback


def _textSelectable(node: Any | None) -> TypeGuard[Any]:
    if node is None or getattr(node, "kind", "") != "Text":
        return False
    style = node.props.get("style")
    if not isinstance(style, Style):
        return True
    return (style.userSelect or "auto").strip().lower() != "none"


def _unicodeRanges(value: Any) -> tuple[tuple[int, int], ...]:
    """Parse a CSS ``unicode-range`` descriptor into inclusive codepoint ranges."""
    if not isinstance(value, str) or not value.strip():
        return ((0, 0x10FFFF),)
    ranges: list[tuple[int, int]] = []
    for token in value.split(","):
        text = token.strip().upper()
        if not text.startswith("U+"):
            continue
        body = text[2:].replace("-", "")
        if "?" in body:
            low = int(body.replace("?", "0"), 16)
            high = int(body.replace("?", "F"), 16)
            ranges.append((low, high))
            continue
        if "-" in text[2:]:
            start, _, end = text[2:].partition("-")
            with contextlib.suppress(ValueError):
                ranges.append((int(start, 16), int(end, 16)))
            continue
        with contextlib.suppress(ValueError):
            code = int(body, 16)
            ranges.append((code, code))
    return tuple(ranges) or ((0, 0x10FFFF),)


_KEY_NAMES: dict[int, str] = {
    0x20: " ",
    0xFF09: "Tab",
    0xFF0D: "Enter",
    0xFF1B: "Escape",
    0xFF50: "Home",
    0xFF51: "ArrowLeft",
    0xFF52: "ArrowUp",
    0xFF53: "ArrowRight",
    0xFF54: "ArrowDown",
    0xFF57: "End",
}


def _keyName(keyval: int) -> str | None:
    named = _KEY_NAMES.get(keyval)
    if named is not None:
        return named
    if 32 <= keyval < 0x110000:
        return chr(keyval)
    return None


def _dispatchKey(node: Any, key: str) -> bool:
    """Bubble a key event to the nearest ancestor with ``onKeyDown``."""
    current = node
    while current is not None:
        handler = current.props.get("onKeyDown")
        if callable(handler):
            handler(key)
            return True
        current = getattr(current, "parent", None)
    return False


_DRAG_HANDLER_PROPS = ("onDragStart", "onDrag", "onDragEnd")


def _dragHandler(nodes: Any) -> Any:
    """Topmost node of a hit list that handles drag events."""
    for item in reversed(list(nodes)):
        if any(callable(item.props.get(name)) for name in _DRAG_HANDLER_PROPS):
            return item
    return None


_DROP_HANDLER_PROPS = ("onDragEnter", "onDragOver", "onDragLeave", "onDrop")


def _dropTarget(nodes: Any) -> Any:
    """Topmost node of a hit list that accepts HTML5 drop events."""
    for item in reversed(list(nodes)):
        if any(callable(item.props.get(name)) for name in _DROP_HANDLER_PROPS):
            return item
    return None


_RTL_RANGES = (
    (0x0590, 0x05FF),
    (0x0600, 0x06FF),
    (0x0700, 0x074F),
    (0x0780, 0x07BF),
    (0x08A0, 0x08FF),
    (0xFB1D, 0xFDFF),
    (0xFE70, 0xFEFF),
    (0x10800, 0x10FFF),
    (0x1E800, 0x1EFFF),
)


def _isRtlChar(char: str) -> bool:
    code = ord(char)
    return any(start <= code <= end for start, end in _RTL_RANGES)


def _bidiText(text: str, baseRtl: bool = False) -> str:
    """Simplified UBA reordering for one run of text (strong L/R classes)."""
    if not text:
        return text
    base = 1 if baseRtl else 0
    strong: list[int | None] = [
        1 if _isRtlChar(char) else 0 if char.isalpha() else None for char in text
    ]
    resolved: list[int] = []
    for index, value in enumerate(strong):
        if value is not None:
            resolved.append(value)
            continue
        before = next((strong[i] for i in range(index - 1, -1, -1) if strong[i] is not None), None)
        after = next(
            (strong[i] for i in range(index + 1, len(strong)) if strong[i] is not None), None
        )
        if before is not None and before == after:
            resolved.append(before)
        elif before is None and after is not None:
            resolved.append(after)
        elif after is None and before is not None:
            resolved.append(before)
        else:
            resolved.append(base)
    levels = [base if value == base else base + 1 for value in resolved]
    order = list(range(len(text)))
    highest = max(levels, default=0)
    lowestOdd = min((level for level in levels if level % 2 == 1), default=highest + 1)
    for level in range(highest, lowestOdd - 1, -1):
        index = 0
        while index < len(order):
            if levels[order[index]] < level:
                index += 1
                continue
            end = index
            while end < len(order) and levels[order[end]] >= level:
                end += 1
            order[index:end] = reversed(order[index:end])
            index = end
    return "".join(text[position] for position in order)


def _nodeText(node: _Node) -> str:
    if node.kind == "#text":
        return str(node.text or "")
    return "".join(
        child.text for child in node.children if isinstance(child, _Node) and child.kind == "#text"
    )


def _radiusLength(value: Any, fallback: float = 0.0) -> float:
    if value is None:
        return fallback
    if isinstance(value, (int, float)) and not isinstance(value, bool):
        return float(value)
    text = str(value).strip().lower()
    if "/" in text:
        # Elliptical radii: Skia's RRect has one radius per corner, so use
        # the mean of the horizontal and vertical radii.
        first, _, second = text.partition("/")
        values = [_lengthValue(token) for token in (first, second)]
        numbers = [number for number in values if number is not None]
        return sum(numbers) / len(numbers) if numbers else fallback
    number = _lengthValue(text)
    return number if number is not None else fallback


def _cornerRadii(style: Style, base: float = 0.0) -> tuple[float, float, float, float]:
    """Per-corner radii (top-left, top-right, bottom-right, bottom-left)."""
    uniform = _radiusLength(style.borderRadius, base)
    return (
        _radiusLength(style.borderTopLeftRadius, uniform),
        _radiusLength(style.borderTopRightRadius, uniform),
        _radiusLength(style.borderBottomRightRadius, uniform),
        _radiusLength(style.borderBottomLeftRadius, uniform),
    )


def _insetRadii(
    radii: tuple[float, float, float, float], amount: float
) -> tuple[float, float, float, float]:
    return (
        max(radii[0] - amount, 0.0),
        max(radii[1] - amount, 0.0),
        max(radii[2] - amount, 0.0),
        max(radii[3] - amount, 0.0),
    )


def _rrectFor(rect: Any, style: Style) -> Any:
    """RRect honouring per-corner radii, falling back to the uniform radius."""
    assert skia is not None
    uniform = _radiusLength(style.borderRadius)
    radii = (
        _radiusLength(style.borderTopLeftRadius, uniform),
        _radiusLength(style.borderTopRightRadius, uniform),
        _radiusLength(style.borderBottomRightRadius, uniform),
        _radiusLength(style.borderBottomLeftRadius, uniform),
    )
    if all(radius == radii[0] for radius in radii):
        return skia.RRect.MakeRectXY(rect, radii[0], radii[0])
    rrect = skia.RRect.MakeEmpty()
    rrect.setRectRadii(
        rect,
        [skia.Point(radius, radius) for radius in radii],
    )
    return rrect


def _cornerShapePath(rect: Any, radius: float, value: Any) -> Any | None:
    """Skia path for a rounded rect with CSS corner shapes, or None for plain round."""
    if skia is None or radius <= 0:
        return None
    exponents = _cornerShapeExponents(value)
    if all(abs(exponent - 1.0) < 1e-9 for exponent in exponents):
        return None
    width = rect.width()
    height = rect.height()
    r = min(radius, width / 2, height / 2)
    if r <= 0:
        return None
    x = rect.x()
    y = rect.y()
    corners = (
        ((x, y), (1.0, 0.0), (0.0, 1.0), False, exponents[0]),
        ((x + width, y), (-1.0, 0.0), (0.0, 1.0), True, exponents[1]),
        ((x + width, y + height), (-1.0, 0.0), (0.0, -1.0), False, exponents[2]),
        ((x, y + height), (1.0, 0.0), (0.0, -1.0), True, exponents[3]),
    )
    path = skia.Path()
    started = False
    for corner, ex, ey, reverse, exponent in corners:
        for pointX, pointY in _cornerPoints(corner, ex, ey, r, exponent, reverse):
            if not started:
                path.moveTo(pointX, pointY)
                started = True
            else:
                path.lineTo(pointX, pointY)
    path.close()
    return path


def _lengthValue(token: str) -> float | None:
    text = token.strip().lower()
    try:
        if text.endswith("px"):
            return float(text[:-2])
        if text.endswith("rem"):
            return float(text[:-3]) * 16
        if text.endswith("em"):
            return float(text[:-2]) * 16
        return float(text)
    except ValueError:
        return None


def _angleValue(token: str) -> float | None:
    text = token.strip().lower()
    try:
        if text.endswith("deg"):
            return float(text[:-3])
        if text.endswith("rad"):
            return math.degrees(float(text[:-3]))
        if text.endswith("turn"):
            return float(text[:-4]) * 360
        if text.endswith("grad"):
            return float(text[:-4]) * 0.9
        return float(text)
    except ValueError:
        return None


@dataclass(frozen=True)
class BorderImageSpec:
    """A parsed ``border-image`` shorthand."""

    source: str
    slices: tuple[str, str, str, str]
    widths: tuple[str, str, str, str] | None = None
    repeat: str = "stretch"
    fill: bool = False


_REPEAT_KEYWORDS = ("stretch", "repeat", "round", "space")


def _parseBorderImage(value: Any) -> BorderImageSpec | None:
    if not isinstance(value, str) or not value.strip():
        return None
    text = value.strip()
    match = re.search(r"url\(\s*['\"]?([^'\")]+)['\"]?\s*\)", text)
    if match is None:
        return None
    source = match.group(1)
    rest = (text[: match.start()] + " " + text[match.end() :]).strip()
    fill = bool(re.search(r"\bfill\b", rest))
    rest = re.sub(r"\bfill\b", " ", rest)
    repeat = next((token for token in _splitTokens(rest) if token in _REPEAT_KEYWORDS), "stretch")
    for token in _REPEAT_KEYWORDS:
        rest = re.sub(rf"\b{token}\b", " ", rest)
    beforeSlash, slash, afterSlash = rest.partition("/")
    sliceTokens = _splitTokens(beforeSlash)[:4]
    widthTokens = _splitTokens(afterSlash)[:4] if slash else []
    if not sliceTokens:
        return None

    def expand(tokens: list[str]) -> tuple[str, str, str, str]:
        if len(tokens) == 1:
            return (tokens[0],) * 4
        if len(tokens) == 2:
            return (tokens[0], tokens[1], tokens[0], tokens[1])
        if len(tokens) == 3:
            return (tokens[0], tokens[1], tokens[2], tokens[1])
        return (tokens[0], tokens[1], tokens[2], tokens[3])

    return BorderImageSpec(
        source=source,
        slices=expand(sliceTokens),
        widths=expand(widthTokens) if widthTokens else None,
        repeat=repeat,
        fill=fill,
    )


def _parseShadows(value: Any) -> list[Shadow]:
    """Parse a CSS ``box-shadow`` value (comma-separated list)."""
    if not isinstance(value, str) or not value.strip():
        return []
    shadows: list[Shadow] = []
    for part in _splitTopLevel(value, ","):
        inset = False
        lengths: list[float] = []
        color = "#00000080"
        for token in _splitTokens(part):
            if token.lower() == "inset":
                inset = True
                continue
            if _parseCssColor(token) is not None:
                color = token
                continue
            number = _lengthValue(token)
            if number is not None:
                lengths.append(number)
        if not lengths:
            continue
        shadows.append(
            Shadow(
                offsetX=lengths[0],
                offsetY=lengths[1] if len(lengths) > 1 else 0.0,
                blur=lengths[2] if len(lengths) > 2 else 0.0,
                spread=lengths[3] if len(lengths) > 3 else 0.0,
                color=color,
                inset=inset,
            )
        )
    return shadows


_TRANSFORM_CALL = re.compile(r"([a-zA-Z][a-zA-Z0-9-]*)\(([^)]*)\)")


def _translateValue(token: str) -> tuple[float, bool] | None:
    """(value, isPercentage) for a translate argument."""
    text = token.strip().lower()
    if text.endswith("%"):
        with contextlib.suppress(ValueError):
            return float(text[:-1]), True
        return None
    number = _lengthValue(text)
    return (number, False) if number is not None else None


def _resolveTransforms(transforms: list[Transform], frame: Frame) -> list[Transform]:
    """Resolve percentage translations against the box size."""
    resolved: list[Transform] = []
    for transform in transforms:
        x = transform.x * frame.width / 100 if transform.percentX else transform.x
        y = transform.y * frame.height / 100 if transform.percentY else transform.y
        resolved.append(Transform(transform.kind, x, y))
    return resolved


def _parseTransforms(value: Any) -> list[Transform]:
    """Parse a CSS ``transform`` value or its list form."""
    if value is None:
        return []
    entries: list[tuple[str, str]] = []
    if isinstance(value, str):
        entries = [(match.group(1), match.group(2)) for match in _TRANSFORM_CALL.finditer(value)]
    elif isinstance(value, (list, tuple)):
        for item in value:
            if isinstance(item, str):
                match = _TRANSFORM_CALL.fullmatch(item.strip())
                if match is not None:
                    entries.append((match.group(1), match.group(2)))
            elif isinstance(item, (list, tuple)) and len(item) == 2:
                entries.append((str(item[0]), str(item[1])))
    transforms: list[Transform] = []
    for rawKind, rawArgs in entries:
        kind = rawKind.strip().lower()
        tokens = _splitTokens(rawArgs.replace(",", " "))
        numbers = [
            number for number in (_lengthValue(token) for token in tokens) if number is not None
        ]
        angles = [angle for angle in (_angleValue(token) for token in tokens) if angle is not None]
        if kind in ("translate", "translatex", "translatey"):
            translated = [
                value for value in (_translateValue(token) for token in tokens) if value is not None
            ]
            first = translated[0] if translated else (0.0, False)
            second = translated[1] if len(translated) > 1 else (0.0, False)
            if kind == "translatex":
                transforms.append(Transform("translate", first[0], 0.0, first[1], False, "x"))
            elif kind == "translatey":
                transforms.append(Transform("translate", 0.0, first[0], False, first[1], "y"))
            else:
                transforms.append(
                    Transform("translate", first[0], second[0], first[1], second[1], "xy")
                )
        elif kind in ("scale", "scalex", "scaley"):
            scaleFirst = numbers[0] if numbers else 1.0
            if kind == "scalex":
                transforms.append(Transform("scale", scaleFirst, 1.0, axis="x"))
            elif kind == "scaley":
                transforms.append(Transform("scale", 1.0, scaleFirst, axis="y"))
            else:
                transforms.append(
                    Transform(
                        "scale",
                        scaleFirst,
                        numbers[1] if len(numbers) > 1 else scaleFirst,
                        axis="xy",
                    )
                )
        elif kind == "rotate":
            transforms.append(Transform("rotate", angles[0] if angles else 0.0, 0.0))
        elif kind in ("rotatex", "rotatey", "rotatez"):
            transforms.append(
                Transform(kind[:-1] + kind[-1].upper(), angles[0] if angles else 0.0, 0.0)
            )
        elif kind == "rotate3d":
            axisX = numbers[0] if numbers else 0.0
            axisY = numbers[1] if len(numbers) > 1 else 0.0
            axisZ = numbers[2] if len(numbers) > 2 else 1.0
            angle = angles[0] if angles else 0.0
            transforms.append(Transform("rotateX", angle * axisX, 0.0))
            transforms.append(Transform("rotateY", angle * axisY, 0.0))
            transforms.append(Transform("rotateZ", angle * axisZ, 0.0))
        elif kind == "translatez":
            translated = [
                value for value in (_translateValue(token) for token in tokens) if value is not None
            ]
            transforms.append(Transform("translateZ", translated[0][0] if translated else 0.0, 0.0))
        elif kind == "translate3d":
            translated = [
                value for value in (_translateValue(token) for token in tokens) if value is not None
            ]
            first = translated[0] if translated else (0.0, False)
            second = translated[1] if len(translated) > 1 else (0.0, False)
            transforms.append(
                Transform("translate", first[0], second[0], first[1], second[1], "xy")
            )
            transforms.append(
                Transform("translateZ", translated[2][0] if len(translated) > 2 else 0.0, 0.0)
            )
        elif kind == "scalez":
            transforms.append(Transform("scaleZ", numbers[0] if numbers else 1.0, 0.0))
        elif kind == "scale3d":
            transforms.append(
                Transform(
                    "scale",
                    numbers[0] if numbers else 1.0,
                    numbers[1] if len(numbers) > 1 else 1.0,
                    axis="xy",
                )
            )
            transforms.append(Transform("scaleZ", numbers[2] if len(numbers) > 2 else 1.0, 0.0))
        elif kind == "perspective":
            transforms.append(Transform("perspective", numbers[0] if numbers else 0.0, 0.0))
        elif kind == "matrix3d":
            if len(numbers) >= 16:
                w = numbers[15] or 1.0
                transforms.append(
                    Transform(
                        "matrix",
                        matrix=(
                            numbers[0] / w,
                            numbers[1] / w,
                            numbers[4] / w,
                            numbers[5] / w,
                            numbers[12] / w,
                            numbers[13] / w,
                        ),
                    )
                )
            else:
                transforms.append(Transform("matrix", matrix=(1.0, 0.0, 0.0, 1.0, 0.0, 0.0)))
        elif kind == "matrix":
            if len(numbers) >= 6:
                transforms.append(
                    Transform(
                        "matrix",
                        matrix=(
                            numbers[0],
                            numbers[1],
                            numbers[2],
                            numbers[3],
                            numbers[4],
                            numbers[5],
                        ),
                    )
                )
            else:
                transforms.append(Transform("matrix", matrix=(1.0, 0.0, 0.0, 1.0, 0.0, 0.0)))
        elif kind == "skewx":
            transforms.append(Transform("skewX", angles[0] if angles else 0.0, 0.0))
        elif kind == "skewy":
            transforms.append(Transform("skewY", angles[0] if angles else 0.0, 0.0))
        elif kind == "skew":
            transforms.append(
                Transform(
                    "skewX",
                    angles[0] if angles else 0.0,
                    angles[1] if len(angles) > 1 else 0.0,
                )
            )
    return transforms


def _originFraction(token: str, size: float, default: float) -> float:
    text = token.strip().lower()
    if text in ("left", "top"):
        return 0.0
    if text in ("right", "bottom"):
        return 1.0
    if text == "center":
        return 0.5
    if text.endswith("%"):
        with contextlib.suppress(ValueError):
            return float(text[:-1]) / 100
        return default
    number = _lengthValue(text)
    if number is not None and size:
        return number / size
    return default


def _transformOrigin(value: Any, frame: Frame) -> tuple[float, float]:
    """Absolute transform origin from a CSS ``transform-origin``."""
    centerX = frame.x + frame.width / 2
    centerY = frame.y + frame.height / 2
    if not isinstance(value, str) or not value.strip():
        return centerX, centerY
    tokens = _splitTokens(value)
    xToken = tokens[0] if tokens else "center"
    yToken = tokens[1] if len(tokens) > 1 else "center"
    return (
        frame.x + _originFraction(xToken, frame.width, 0.5) * frame.width,
        frame.y + _originFraction(yToken, frame.height, 0.5) * frame.height,
    )


def _multiply(
    first: tuple[float, float, float, float, float, float],
    second: tuple[float, float, float, float, float, float],
) -> tuple[float, float, float, float, float, float]:
    a1, b1, c1, d1, e1, f1 = first
    a2, b2, c2, d2, e2, f2 = second
    return (
        a1 * a2 + c1 * b2,
        b1 * a2 + d1 * b2,
        a1 * c2 + c1 * d2,
        b1 * c2 + d1 * d2,
        a1 * e2 + c1 * f2 + e1,
        b1 * e2 + d1 * f2 + f1,
    )


def _invert(
    matrix: tuple[float, float, float, float, float, float],
) -> tuple[float, float, float, float, float, float]:
    a, b, c, d, e, f = matrix
    determinant = a * d - b * c
    if abs(determinant) < 1e-9:
        return (1.0, 0.0, 0.0, 1.0, 0.0, 0.0)
    return (
        d / determinant,
        -b / determinant,
        -c / determinant,
        a / determinant,
        (c * f - d * e) / determinant,
        (b * e - a * f) / determinant,
    )


def _applyPoint(
    matrix: tuple[float, float, float, float, float, float], x: float, y: float
) -> tuple[float, float]:
    a, b, c, d, e, f = matrix
    return a * x + c * y + e, b * x + d * y + f


Matrix4 = tuple[
    float, float, float, float,
    float, float, float, float,
    float, float, float, float,
    float, float, float, float,
]  # fmt: skip


def _mat4Multiply(left: Matrix4, right: Matrix4) -> Matrix4:
    output = [0.0] * 16
    for row in range(4):
        for column in range(4):
            output[row * 4 + column] = sum(
                left[row * 4 + index] * right[index * 4 + column] for index in range(4)
            )
    return tuple(output)  # type: ignore[return-value]


def _mat4Translate(x: float, y: float, z: float = 0.0) -> Matrix4:
    return (1.0, 0.0, 0.0, x, 0.0, 1.0, 0.0, y, 0.0, 0.0, 1.0, z, 0.0, 0.0, 0.0, 1.0)


def _mat4Scale(x: float, y: float, z: float = 1.0) -> Matrix4:
    return (x, 0.0, 0.0, 0.0, 0.0, y, 0.0, 0.0, 0.0, 0.0, z, 0.0, 0.0, 0.0, 0.0, 1.0)


def _mat4RotateX(degrees: float) -> Matrix4:
    radians = math.radians(degrees)
    cos, sin = math.cos(radians), math.sin(radians)
    return (1.0, 0.0, 0.0, 0.0, 0.0, cos, -sin, 0.0, 0.0, sin, cos, 0.0, 0.0, 0.0, 0.0, 1.0)


def _mat4RotateY(degrees: float) -> Matrix4:
    radians = math.radians(degrees)
    cos, sin = math.cos(radians), math.sin(radians)
    return (cos, 0.0, sin, 0.0, 0.0, 1.0, 0.0, 0.0, -sin, 0.0, cos, 0.0, 0.0, 0.0, 0.0, 1.0)


def _mat4RotateZ(degrees: float) -> Matrix4:
    radians = math.radians(degrees)
    cos, sin = math.cos(radians), math.sin(radians)
    return (cos, -sin, 0.0, 0.0, sin, cos, 0.0, 0.0, 0.0, 0.0, 1.0, 0.0, 0.0, 0.0, 0.0, 1.0)


def _mat4Perspective(distance: float) -> Matrix4:
    if distance <= 0:
        return _mat4Scale(1, 1, 1)
    return (
        1.0,
        0.0,
        0.0,
        0.0,
        0.0,
        1.0,
        0.0,
        0.0,
        0.0,
        0.0,
        1.0,
        0.0,
        0.0,
        0.0,
        -1.0 / distance,
        1.0,
    )


def _mat4FromAffine(a: float, b: float, c: float, d: float, e: float, f: float) -> Matrix4:
    return (a, c, 0.0, e, b, d, 0.0, f, 0.0, 0.0, 1.0, 0.0, 0.0, 0.0, 0.0, 1.0)


def _mat4Operation(transform: Transform) -> Matrix4:
    """4x4 matrix of one transform function (CSS column-vector convention)."""
    kind = transform.kind
    if kind == "translate":
        return _mat4Translate(transform.x, transform.y)
    if kind == "translateZ":
        return _mat4Translate(0, 0, transform.x)
    if kind == "scale":
        return _mat4Scale(transform.x, transform.y)
    if kind == "scaleZ":
        return _mat4Scale(1, 1, transform.x)
    if kind in ("rotate", "rotateZ"):
        return _mat4RotateZ(transform.x)
    if kind == "rotateX":
        return _mat4RotateX(transform.x)
    if kind == "rotateY":
        return _mat4RotateY(transform.x)
    if kind == "perspective":
        return _mat4Perspective(transform.x)
    if kind == "matrix" and transform.matrix is not None:
        return _mat4FromAffine(*transform.matrix)
    if kind == "skewX":
        return (
            1.0,
            math.tan(math.radians(transform.x)),
            0.0,
            0.0,
            0.0,
            1.0,
            0.0,
            0.0,
            0.0,
            0.0,
            1.0,
            0.0,
            0.0,
            0.0,
            0.0,
            1.0,
        )
    return (
        1.0,
        0.0,
        0.0,
        0.0,
        math.tan(math.radians(transform.x)),
        1.0,
        0.0,
        0.0,
        0.0,
        0.0,
        1.0,
        0.0,
        0.0,
        0.0,
        0.0,
        1.0,
    )


def _projectPoint4(matrix: Matrix4, x: float, y: float) -> tuple[float, float] | None:
    """Project a point through a 4x4 matrix (single homogeneous divide).

    Backends with affine-only canvases (GSk, Cairo) can use this to paint 3D
    geometry by projecting each corner themselves.
    """
    w = matrix[12] * x + matrix[13] * y + matrix[15]
    if abs(w) < 1e-9:
        return None
    projectedX = matrix[0] * x + matrix[1] * y + matrix[3]
    projectedY = matrix[4] * x + matrix[5] * y + matrix[7]
    return projectedX / w, projectedY / w


def _projectQuad(
    matrix: Matrix4, points: list[tuple[float, float]]
) -> list[tuple[float, float]] | None:
    """Project every point of a quad; ``None`` if any point is at infinity."""
    projected: list[tuple[float, float]] = []
    for x, y in points:
        point = _projectPoint4(matrix, x, y)
        if point is None:
            return None
        projected.append(point)
    return projected


def _affineForQuad(
    quad: list[tuple[float, float]], width: float, height: float
) -> tuple[float, float, float, float, float, float] | None:
    """Best affine map of a ``width x height`` box onto a projected quad.

    Affine-only backends (GSk, Cairo) can approximate a projected 3D box with
    this: the first, second and fourth corners define the matrix exactly, and
    the third corner is only reached if the projection is a parallelogram.
    """
    if len(quad) != 4 or width <= 0 or height <= 0:
        return None
    origin, right, _opposite, down = quad
    scaleX = (right[0] - origin[0]) / width
    skewY = (right[1] - origin[1]) / width
    skewX = (down[0] - origin[0]) / height
    scaleY = (down[1] - origin[1]) / height
    if abs(scaleX * scaleY - skewX * skewY) < 1e-9:
        return None
    return scaleX, skewY, skewX, scaleY, origin[0], origin[1]


def _cairoTransformTuple(
    style: Style, frame: Frame
) -> tuple[float, float, float, float, float, float] | None:
    """Affine approximation of an element's (possibly 3D) transform for Cairo."""
    transforms = _resolveTransforms(_parseTransforms(style.transform), frame)
    if not transforms:
        return None
    matrix = _elementMatrix4(style, transforms, frame)
    quad = _projectQuad(
        matrix,
        [
            (frame.x, frame.y),
            (frame.x + frame.width, frame.y),
            (frame.x + frame.width, frame.y + frame.height),
            (frame.x, frame.y + frame.height),
        ],
    )
    if quad is None:
        return None
    affine = _affineForQuad(quad, frame.width, frame.height)
    if affine is None:
        return None
    scaleX, skewY, skewX, scaleY, originX, originY = affine
    # _affineForQuad maps box-local coordinates; shift it to absolute ones so
    # Cairo can keep drawing at frame coordinates.
    return (
        scaleX,
        skewY,
        skewX,
        scaleY,
        originX - (scaleX * frame.x + skewX * frame.y),
        originY - (skewY * frame.x + scaleY * frame.y),
    )


def _mat4ToMatrix(values: Any) -> Any:
    assert skia is not None
    return skia.Matrix.MakeAll(
        values[0],
        values[1],
        values[3],
        values[4],
        values[5],
        values[7],
        values[12],
        values[13],
        values[15],
    )


def _elementMatrix4(style: Style, transforms: list[Transform], frame: Frame) -> Matrix4:
    """4x4 matrix of an element's own transforms around its transform origin."""
    centerX, centerY = _transformOrigin(style.transformOrigin, frame)
    matrix = _mat4Translate(centerX, centerY)
    for transform in transforms:
        matrix = _mat4Multiply(matrix, _mat4Operation(transform))
    return _mat4Multiply(matrix, _mat4Translate(-centerX, -centerY))


def _perspective4(style: Style, frame: Frame) -> Matrix4 | None:
    """4x4 perspective projection of the ``perspective`` property, or None."""
    distance = _perspectiveDistance(style.perspective)
    if distance <= 0:
        return None
    originX, originY = _transformOrigin(style.perspectiveOrigin, frame)
    return _mat4Multiply(
        _mat4Multiply(_mat4Translate(originX, originY), _mat4Perspective(distance)),
        _mat4Translate(-originX, -originY),
    )


def _perspectiveDistance(value: Any) -> float:
    if value is None:
        return 0.0
    if isinstance(value, (int, float)) and not isinstance(value, bool):
        return float(value)
    return _lengthValue(str(value)) or 0.0


def _perspectiveMatrix(style: Style, frame: Frame) -> Any | None:
    """Projective matrix of the CSS ``perspective`` property around its origin."""
    value = style.perspective
    if value is None:
        return None
    if isinstance(value, (int, float)) and not isinstance(value, bool):
        distance = float(value)
    else:
        distance = _lengthValue(str(value)) or 0.0
    if distance <= 0:
        return None
    originX, originY = _transformOrigin(style.perspectiveOrigin, frame)
    return _transformMatrix44([Transform("perspective", distance)], originX, originY)


def _transformMatrix44(transforms: list[Transform], centerX: float, centerY: float) -> Any:
    """Projective 2D matrix of a (possibly 3D) transform list around an origin."""
    assert skia is not None
    accumulated = _mat4Scale(1, 1, 1)
    for transform in transforms:
        accumulated = _mat4Multiply(accumulated, _mat4Operation(transform))
    accumulated = _mat4Multiply(
        _mat4Multiply(_mat4Translate(centerX, centerY), accumulated),
        _mat4Translate(-centerX, -centerY),
    )
    return skia.Matrix.MakeAll(
        accumulated[0],
        accumulated[1],
        accumulated[3],
        accumulated[4],
        accumulated[5],
        accumulated[7],
        accumulated[12],
        accumulated[13],
        accumulated[15],
    )


def _transformMatrix(
    transforms: list[Transform], centerX: float, centerY: float
) -> tuple[float, float, float, float, float, float]:
    matrix: tuple[float, float, float, float, float, float] = (1.0, 0.0, 0.0, 1.0, 0.0, 0.0)
    matrix = _multiply(matrix, (1.0, 0.0, 0.0, 1.0, centerX, centerY))
    perspective = 0.0
    for transform in transforms:
        kind = transform.kind
        if kind == "translate":
            operation = (1.0, 0.0, 0.0, 1.0, transform.x, transform.y)
        elif kind == "scale":
            operation = (transform.x, 0.0, 0.0, transform.y, 0.0, 0.0)
        elif kind in ("rotate", "rotateZ"):
            radians = math.radians(transform.x)
            cos = math.cos(radians)
            sin = math.sin(radians)
            operation = (cos, sin, -sin, cos, 0.0, 0.0)
        elif kind == "rotateX":
            # Orthographic projection of a flat plane: vertical foreshortening.
            operation = (1.0, 0.0, 0.0, math.cos(math.radians(transform.x)), 0.0, 0.0)
        elif kind == "rotateY":
            operation = (math.cos(math.radians(transform.x)), 0.0, 0.0, 1.0, 0.0, 0.0)
        elif kind == "translateZ":
            if perspective > 0:
                scale = perspective / max(perspective - transform.x, 1e-6)
                operation = (scale, 0.0, 0.0, scale, 0.0, 0.0)
            else:
                operation = (1.0, 0.0, 0.0, 1.0, 0.0, 0.0)
        elif kind == "scaleZ":
            operation = (1.0, 0.0, 0.0, 1.0, 0.0, 0.0)
        elif kind == "perspective":
            perspective = transform.x
            operation = (1.0, 0.0, 0.0, 1.0, 0.0, 0.0)
        elif kind == "matrix":
            operation = transform.matrix or (1.0, 0.0, 0.0, 1.0, 0.0, 0.0)
        elif kind == "skewX":
            operation = (1.0, 0.0, math.tan(math.radians(transform.x)), 1.0, 0.0, 0.0)
        else:
            operation = (1.0, math.tan(math.radians(transform.x)), 0.0, 1.0, 0.0, 0.0)
        matrix = _multiply(matrix, operation)
    return _multiply(matrix, (1.0, 0.0, 0.0, 1.0, -centerX, -centerY))


_SVG_PATH_TOKEN = re.compile(r"[MmLlHhVvCcSsQqTtAaZz]|-?(?:\d+\.?\d*|\.\d+)(?:e-?\d+)?")


def _parseSvgPath(text: str) -> Any:
    """A small SVG path parser (M, L, H, V, C, S, Q, T, A, Z, absolute/relative)."""
    if skia is None:
        return None
    tokens = _SVG_PATH_TOKEN.findall(text)
    if not tokens:
        return None
    path = skia.Path()
    index = 0
    command = ""
    currentX = currentY = 0.0
    startX = startY = 0.0
    lastControlX = lastControlY = 0.0

    def number() -> float:
        nonlocal index
        value = float(tokens[index])
        index += 1
        return value

    while index < len(tokens):
        token = tokens[index]
        if token.isalpha():
            command = token
            index += 1
            if command in ("Z", "z"):
                path.close()
                currentX, currentY = startX, startY
                continue
        if not command:
            return None
        relative = command.islower()
        kind = command.upper()
        if kind == "M":
            x, y = number(), number()
            if relative:
                x, y = currentX + x, currentY + y
            path.moveTo(x, y)
            currentX, currentY = x, y
            startX, startY = x, y
            command = "l" if relative else "L"
        elif kind == "L":
            x, y = number(), number()
            if relative:
                x, y = currentX + x, currentY + y
            path.lineTo(x, y)
            currentX, currentY = x, y
        elif kind == "H":
            x = number()
            if relative:
                x += currentX
            path.lineTo(x, currentY)
            currentX = x
        elif kind == "V":
            y = number()
            if relative:
                y += currentY
            path.lineTo(currentX, y)
            currentY = y
        elif kind == "C":
            x1, y1, x2, y2, x, y = (number() for _ in range(6))
            if relative:
                x1, x2, x = currentX + x1, currentX + x2, currentX + x
                y1, y2, y = currentY + y1, currentY + y2, currentY + y
            path.cubicTo(x1, y1, x2, y2, x, y)
            lastControlX, lastControlY = x2, y2
            currentX, currentY = x, y
        elif kind == "S":
            x2, y2, x, y = (number() for _ in range(4))
            if relative:
                x2, x = currentX + x2, currentX + x
                y2, y = currentY + y2, currentY + y
            x1 = 2 * currentX - lastControlX
            y1 = 2 * currentY - lastControlY
            path.cubicTo(x1, y1, x2, y2, x, y)
            lastControlX, lastControlY = x2, y2
            currentX, currentY = x, y
        elif kind == "Q":
            x1, y1, x, y = (number() for _ in range(4))
            if relative:
                x1, x = currentX + x1, currentX + x
                y1, y = currentY + y1, currentY + y
            path.quadTo(x1, y1, x, y)
            lastControlX, lastControlY = x1, y1
            currentX, currentY = x, y
        elif kind == "T":
            x, y = number(), number()
            if relative:
                x, y = currentX + x, currentY + y
            x1 = 2 * currentX - lastControlX
            y1 = 2 * currentY - lastControlY
            path.quadTo(x1, y1, x, y)
            lastControlX, lastControlY = x1, y1
            currentX, currentY = x, y
        elif kind == "A":
            _rx, _ry, _rotation, _large, _sweep, x, y = (number() for _ in range(7))
            if relative:
                x, y = currentX + x, currentY + y
            # Arcs are approximated by a straight line to their endpoint.
            path.lineTo(x, y)
            currentX, currentY = x, y
        else:
            return None
    return path


def _pathLength(value: Any, frame: Frame, axis: str | None = None) -> float:
    """CSS length in an offset-path, resolving percentages against the box."""
    text = str(value).strip()
    if text.endswith("%"):
        with contextlib.suppress(ValueError):
            ratio = float(text[:-1]) / 100
            if axis == "x":
                return frame.width * ratio
            if axis == "y":
                return frame.height * ratio
            return math.hypot(frame.width, frame.height) / math.sqrt(2) * ratio
        return 0.0
    return _lengthValue(text) or 0.0


def _offsetSkiaPath(value: str, frame: Frame) -> Any:
    """Skia path from a CSS ``offset-path`` value, or ``None``."""
    text = value.strip()
    function = re.match(r"([a-z-]+)\((.*)\)$", text, re.DOTALL | re.IGNORECASE)
    if function is None:
        return None
    name, argument = function.group(1).lower(), function.group(2).strip()
    if name == "path":
        argument = argument.strip().strip("'\"")
        return _parseSvgPath(argument)
    if name == "circle":
        match = re.match(r"([\d.]+[a-z%]*)?\s*(?:at\s+(.+))?$", argument, re.IGNORECASE)
        if match is None:
            return None
        radius = _pathLength(match.group(1) or "0", frame)
        centerX, centerY = _originPoint(match.group(2), frame)
        path = skia.Path() if skia is not None else None
        if path is None:
            return None
        path.addCircle(centerX, centerY, max(radius, 0.0))
        return path
    if name == "ellipse":
        match = re.match(
            r"([\d.]+[a-z%]*)\s+([\d.]+[a-z%]*)\s*(?:at\s+(.+))?$", argument, re.IGNORECASE
        )
        if match is None:
            return None
        radiusX = _pathLength(match.group(1), frame, axis="x")
        radiusY = _pathLength(match.group(2), frame, axis="y")
        centerX, centerY = _originPoint(match.group(3), frame)
        path = skia.Path() if skia is not None else None
        if path is None:
            return None
        path.addOval(
            skia.Rect.MakeLTRB(
                centerX - radiusX, centerY - radiusY, centerX + radiusX, centerY + radiusY
            )
        )
        return path
    if name in ("inset", "rect"):
        tokens = _splitTokens(argument)
        lengths = [_lengthValue(token) for token in tokens[:4]]
        top = lengths[0] or 0.0
        right = lengths[1] if len(lengths) > 1 and lengths[1] is not None else top
        bottom = lengths[2] if len(lengths) > 2 and lengths[2] is not None else top
        left = lengths[3] if len(lengths) > 3 and lengths[3] is not None else right
        path = skia.Path() if skia is not None else None
        if path is None:
            return None
        path.addRect(
            skia.Rect.MakeLTRB(
                frame.x + left,
                frame.y + top,
                frame.x + frame.width - right,
                frame.y + frame.height - bottom,
            )
        )
        return path
    return None


def _originPoint(value: Any, frame: Frame) -> tuple[float, float]:
    return _transformOrigin(value, frame)


def _offsetTransform(style: Style, frame: Frame) -> tuple[float, float, float, float, float] | None:
    """(x, y, angle, anchorX, anchorY) from ``offset-path`` / ``offset-distance``."""
    if skia is None or not isinstance(style.offsetPath, str) or not style.offsetPath.strip():
        return None
    path = _offsetSkiaPath(style.offsetPath, frame)
    if path is None:
        return None
    measure = skia.PathMeasure(path, False)
    length = measure.getLength()
    if length <= 0:
        return None
    rawDistance: Any = style.offsetDistance
    distance = 0.0
    if isinstance(rawDistance, str) and rawDistance.strip().endswith("%"):
        with contextlib.suppress(ValueError):
            distance = length * float(rawDistance.strip()[:-1]) / 100
    elif isinstance(rawDistance, (int, float)) and not isinstance(rawDistance, bool):
        distance = float(rawDistance)
    elif rawDistance is not None:
        distance = _lengthValue(str(rawDistance)) or 0.0
    position, tangent = measure.getPosTan(max(0.0, min(distance, length)))
    angle = math.degrees(math.atan2(tangent.y(), tangent.x()))
    rawRotate = style.offsetRotate
    if isinstance(rawRotate, str) and rawRotate.strip():
        text = rawRotate.strip().lower()
        if text.startswith("reverse"):
            angle += 180
        elif text.startswith("auto"):
            rest = text[4:].strip()
            if rest:
                angle += _angleValue(rest) or 0.0
        else:
            angle = _angleValue(text) or 0.0
    anchorX, anchorY = _transformOrigin(style.offsetAnchor or style.offsetPosition, frame)
    return position.x(), position.y(), angle, anchorX, anchorY


def _canAnimate(value: Any) -> bool:
    if isinstance(value, (int, float)) and not isinstance(value, bool):
        return True
    if _parseColor(value) is not None:
        return True
    return isinstance(value, str) and "(" in value


def _ease(t: float) -> float:
    """Cubic ease-out, the closest to the web's default feel."""
    t = max(0.0, min(t, 1.0))
    return 1.0 - (1.0 - t) ** 3


def _interpolate(start: Any, end: Any, t: float) -> Any:
    if isinstance(start, (int, float)) and isinstance(end, (int, float)):
        return start + (end - start) * t
    first = _parseColor(start)
    second = _parseColor(end)
    if first is not None and second is not None:
        channels = [first[i] + (second[i] - first[i]) * t for i in range(4)]
        red, green, blue, alpha = (round(channel * 255) for channel in channels)
        if alpha >= 255:
            return f"#{red:02X}{green:02X}{blue:02X}"
        return f"#{red:02X}{green:02X}{blue:02X}{alpha:02X}"
    return end


def _editText(value: str, index: int, operation: str, char: str = "") -> tuple[str, int]:
    """Apply a text-editing *operation* at *index*; return (value, caret)."""
    index = max(0, min(index, len(value)))
    if operation == "backspace":
        if index == 0:
            return value, 0
        return value[: index - 1] + value[index:], index - 1
    if operation == "delete":
        if index >= len(value):
            return value, index
        return value[:index] + value[index + 1 :], index
    if operation == "left":
        return value, max(index - 1, 0)
    if operation == "right":
        return value, min(index + 1, len(value))
    if operation == "home":
        return value, 0
    if operation == "end":
        return value, len(value)
    if operation == "insert":
        return value[:index] + char + value[index:], index + len(char)
    return value, index


def _composeDead(mark: str, char: str) -> str:
    """Combine a dead-key mark with the next typed character."""
    if not mark:
        return char
    return unicodedata.normalize("NFC", char + mark)


def _transformText(text: str, style: Style) -> str:
    transform = style.textTransform
    if transform == "uppercase":
        return text.upper()
    if transform == "lowercase":
        return text.lower()
    if transform == "capitalize":
        return " ".join(word[:1].upper() + word[1:] for word in text.split(" "))
    return text


def _ellipsize(line: str, maxWidth: float, measure: Callable[[str], float]) -> str:
    """Cut *line* to fit *maxWidth* with an ellipsis."""
    if maxWidth <= 0 or measure(line) <= maxWidth:
        return line
    ellipsis = "…"
    if measure(ellipsis) > maxWidth:
        return ""
    low, high = 0, len(line)
    while low < high:
        middle = (low + high + 1) // 2
        if measure(line[:middle] + ellipsis) <= maxWidth:
            low = middle
        else:
            high = middle - 1
    return line[:low] + ellipsis


def _blurOffsets(blur: float) -> list[tuple[float, float]]:
    """A few offsets approximating a blurred text shadow."""
    if blur <= 0:
        return [(0.0, 0.0)]
    offsets = [(0.0, 0.0)]
    for step in range(4):
        angle = math.pi / 2 * step
        offsets.append((math.cos(angle) * blur / 2, math.sin(angle) * blur / 2))
    return offsets


def _splitWord(
    word: str,
    limit: float,
    measure: Callable[[str], float],
    hyphenate: bool,
) -> tuple[str | None, str]:
    """Split an over-long word at a hyphen (or soft hyphen) for wrapping."""
    for index in range(len(word) - 1, 0, -1):
        marker = word[index - 1]
        if marker == "-":
            head, tail = word[:index], word[index:]
        elif hyphenate and marker == "\u00ad":
            head, tail = word[: index - 1] + "-", word[index:]
        else:
            continue
        if measure(head) <= limit:
            return head, tail
    return None, word


def _canBreakInsideWord(style: Style) -> bool:
    overflowWrap = (style.overflowWrap or "normal").strip().lower()
    wordBreak = (style.wordBreak or "normal").strip().lower()
    return overflowWrap in {"anywhere", "break-word"} or wordBreak in {
        "break-all",
        "break-word",
    }


def _breakWord(
    word: str,
    limit: float,
    measure: Callable[[str], float],
    style: Style,
) -> tuple[str, str] | None:
    """Break an over-long word only where CSS allows it.

    Prefers a real hyphen (always) or a soft hyphen (with `hyphens`), then
    character breaks for `overflow-wrap: break-word|anywhere` and
    `word-break: break-all`. Returns ``None`` when the word may overflow.
    """
    hyphenate = style.hyphens in ("manual", "auto")
    for index in range(len(word) - 1, 0, -1):
        marker = word[index - 1]
        if marker == "-":
            head, tail = word[:index], word[index:]
        elif hyphenate and marker == "\u00ad":
            head, tail = word[: index - 1] + "-", word[index:]
        else:
            continue
        if measure(head) <= limit:
            return head, tail
    if not _canBreakInsideWord(style):
        return None
    low, high = 1, len(word) - 1
    best = 0
    while low <= high:
        middle = (low + high) // 2
        if measure(word[:middle]) <= limit:
            best = middle
            low = middle + 1
        else:
            high = middle - 1
    if best == 0:
        return None
    return word[:best], word[best:]


def _wrapParagraph(
    paragraph: str,
    limit: float,
    measure: Callable[[str], float],
    style: Style,
    firstLineLimit: float,
) -> list[str]:
    """Greedy HTML-like line breaking: words move before they are split."""
    lines: list[str] = []
    line = ""
    currentLimit = firstLineLimit
    for word in paragraph.split(" "):
        if not word:
            continue
        trial = word if not line else f"{line} {word}"
        if measure(trial) <= currentLimit:
            line = trial
            continue
        if line:
            lines.append(line)
            line = ""
            currentLimit = limit
        while measure(word) > currentLimit:
            broken = _breakWord(word, currentLimit, measure, style)
            if broken is None:
                break
            head, word = broken
            lines.append(head)
        line = word
    if line or not lines:
        lines.append(line)
    return lines


def _balancedLines(
    paragraph: str,
    lines: list[str],
    maxWidth: float,
    measure: Callable[[str], float],
    style: Style,
    firstLineLimit: float,
) -> list[str]:
    """Narrow the wrap width while keeping the same line count (text-wrap: balance)."""
    lowest = max(measure(line) for line in lines)
    highest = maxWidth
    best = lines
    for _ in range(8):
        middle = (lowest + highest) / 2
        candidate = _wrapParagraph(paragraph, middle, measure, style, min(firstLineLimit, middle))
        if len(candidate) == len(lines):
            best = candidate
            highest = middle
        elif len(candidate) > len(lines):
            lowest = middle
        else:
            best = candidate
            highest = middle
    return best


def _textLines(
    text: str,
    maxWidth: float,
    measure: Callable[[str], float],
    style: Style,
) -> list[str]:
    """Break text into lines with HTML-like white-space, wrapping and ellipsis."""
    text = _transformText(text, style)
    spacing = style.letterSpacing
    if isinstance(spacing, (int, float)) and spacing:
        baseMeasure = measure

        def spaced(value: str) -> float:
            return baseMeasure(value) + spacing * len(value)

        measure = spaced
    whiteSpace = (style.whiteSpace or "normal").strip().lower()
    textWrap = (style.textWrap or "wrap").strip().lower()
    preserveNewlines = whiteSpace in ("pre", "pre-wrap", "pre-line", "break-spaces")
    preserveSpaces = whiteSpace in ("pre", "pre-wrap", "break-spaces")
    paragraphs = text.split("\n") if preserveNewlines else [text]
    wrap = whiteSpace not in ("nowrap", "pre") and textWrap not in ("nowrap",) and maxWidth > 0
    indent = float(style.textIndent) if isinstance(style.textIndent, (int, float)) else 0.0
    lines: list[str] = []
    firstLine = True
    for paragraph in paragraphs:
        if not preserveSpaces:
            paragraph = " ".join(paragraph.split())
        if not wrap:
            lines.append(paragraph)
            firstLine = False
            continue
        firstLineLimit = max(maxWidth - (indent if firstLine else 0.0), 0.0)
        wrapped = _wrapParagraph(paragraph, maxWidth, measure, style, firstLineLimit)
        if textWrap == "balance" and len(wrapped) > 1:
            wrapped = _balancedLines(paragraph, wrapped, maxWidth, measure, style, firstLineLimit)
        elif textWrap == "pretty" and len(wrapped) > 1 and len(wrapped[-1].split()) == 1:
            narrowed = maxWidth
            for _ in range(5):
                narrowed *= 0.97
                candidate = _wrapParagraph(paragraph, narrowed, measure, style, firstLineLimit)
                if len(candidate) == len(wrapped) and len(candidate[-1].split()) > 1:
                    wrapped = candidate
                    break
        lines.extend(wrapped)
        firstLine = False
    clamp = style.lineClamp
    if isinstance(clamp, int) and clamp > 0 and len(lines) > clamp:
        lines = lines[:clamp]
        lines[-1] = _ellipsize(lines[-1] + "…", maxWidth, measure)
    if style.textOverflow == "ellipsis":
        lines = [_ellipsize(line, maxWidth, measure) for line in lines]
    return lines


def _stacked(children: list[Any], styleOf: Callable[[Any], Style]) -> list[Any]:
    """Children in paint order: document order, then z-index (CSS stacking)."""
    nodes = [child for child in children if hasattr(child, "kind")]
    return sorted(
        nodes,
        key=lambda child: (
            bool(child.props.get("_topLayer")),
            styleOf(child).zIndex or 0,
        ),
    )


def _zIndex(node: _Node) -> int:
    style = node.props.get("style")
    if isinstance(style, Style) and style.zIndex is not None:
        return int(style.zIndex)
    return 0


def _clipped(frame: Frame | None, clip: Frame | None) -> Frame | None:
    if frame is None:
        return None
    if clip is None:
        return frame
    x0 = max(frame.x, clip.x)
    y0 = max(frame.y, clip.y)
    x1 = min(frame.x + frame.width, clip.x + clip.width)
    y1 = min(frame.y + frame.height, clip.y + clip.height)
    if x1 <= x0 or y1 <= y0:
        return None
    return Frame(x0, y0, x1 - x0, y1 - y0)


def _insetValue(value: Any) -> float | None:
    """A sticky inset as a number, or ``None``."""
    if isinstance(value, (int, float)) and not isinstance(value, bool):
        return float(value)
    if isinstance(value, str):
        return _lengthValue(value)
    return None


def _stickyOffset(
    frame: Frame,
    containing: Frame,
    scrollX: float,
    scrollY: float,
    *,
    top: float | None = None,
    right: float | None = None,
    bottom: float | None = None,
    left: float | None = None,
    viewport: Frame | None = None,
) -> tuple[float, float]:
    """Clamped offset that keeps a sticky box inside its scrollport.

    *frame* and *containing* are in document coordinates; *scrollX/Y* are the
    offsets of the ancestor scroll containers; *viewport* is the scrollport
    before scrolling (defaults to *containing*).
    """
    port = viewport if viewport is not None else containing
    portX = port.x + scrollX
    portY = port.y + scrollY

    def axis(
        position: float,
        size: float,
        containerPosition: float,
        containerSize: float,
        portPosition: float,
        portSize: float,
        startInset: float | None,
        endInset: float | None,
    ) -> float:
        lower = float("-inf")
        upper = float("inf")
        if startInset is not None:
            lower = portPosition + startInset - position
        if endInset is not None:
            upper = portPosition + portSize - endInset - size - position
        offset = 0.0
        if offset < lower:
            offset = lower
        if offset > upper:
            offset = upper
        minimum = containerPosition - position
        maximum = containerPosition + containerSize - size - position
        if minimum > maximum:
            minimum = maximum
        return min(max(offset, minimum), maximum)

    return (
        axis(
            frame.x,
            frame.width,
            containing.x,
            containing.width,
            portX,
            port.width,
            left,
            right,
        ),
        axis(
            frame.y,
            frame.height,
            containing.y,
            containing.height,
            portY,
            port.height,
            top,
            bottom,
        ),
    )


_BLEND_MODE_NAMES = {
    "multiply": "kMultiply",
    "screen": "kScreen",
    "overlay": "kOverlay",
    "darken": "kDarken",
    "lighten": "kLighten",
    "color-dodge": "kColorDodge",
    "color-burn": "kColorBurn",
    "hard-light": "kHardLight",
    "soft-light": "kSoftLight",
    "difference": "kDifference",
    "exclusion": "kExclusion",
    "hue": "kHue",
    "saturation": "kSaturation",
    "color": "kColor",
    "luminosity": "kLuminosity",
    "plus-lighter": "kPlus",
}


def _skiaBlendMode(name: Any) -> Any:
    """Skia blend mode for a CSS ``mix-blend-mode`` keyword, or ``None``."""
    if skia is None or not isinstance(name, str):
        return None
    key = name.strip().lower()
    attribute = _BLEND_MODE_NAMES.get(key)
    if attribute is None:
        return None
    return getattr(skia.BlendMode, attribute, None)


_CAIRO_BLEND_OPERATORS = {
    "multiply": "OPERATOR_MULTIPLY",
    "screen": "OPERATOR_SCREEN",
    "overlay": "OPERATOR_OVERLAY",
    "darken": "OPERATOR_DARKEN",
    "lighten": "OPERATOR_LIGHTEN",
    "color-dodge": "OPERATOR_COLOR_DODGE",
    "color-burn": "OPERATOR_COLOR_BURN",
    "hard-light": "OPERATOR_HARD_LIGHT",
    "soft-light": "OPERATOR_SOFT_LIGHT",
    "difference": "OPERATOR_DIFFERENCE",
    "exclusion": "OPERATOR_EXCLUSION",
    "hue": "OPERATOR_HSL_HUE",
    "saturation": "OPERATOR_HSL_SATURATION",
    "color": "OPERATOR_HSL_COLOR",
    "luminosity": "OPERATOR_HSL_LUMINOSITY",
}


def _cairoBlendOperator(name: Any) -> str | None:
    """Cairo operator name for a CSS ``mix-blend-mode`` keyword, or ``None``."""
    if not isinstance(name, str):
        return None
    return _CAIRO_BLEND_OPERATORS.get(name.strip().lower())


def _underlineOffset(style: Style) -> float:
    """Resolved ``text-underline-offset`` in CSS pixels (``auto`` = 0)."""
    value = style.textUnderlineOffset
    if isinstance(value, (int, float)) and not isinstance(value, bool):
        return float(value)
    if isinstance(value, str) and value.strip().lower() != "auto":
        return _lengthValue(value) or 0.0
    return 0.0


_OUTLINE_STYLES = {
    "solid",
    "dashed",
    "dotted",
    "double",
    "groove",
    "ridge",
    "inset",
    "outset",
    "none",
    "hidden",
}


def _outlineParts(style: Style) -> tuple[float, str | None, float, str]:
    """(width, color, offset, line style) of an outline, from shorthand and longhands."""
    width = 0.0
    if isinstance(style.outlineWidth, (int, float)):
        width = float(style.outlineWidth)
    elif isinstance(style.outlineWidth, str):
        width = _lengthValue(style.outlineWidth) or 0.0
    offset = 0.0
    if isinstance(style.outlineOffset, (int, float)):
        offset = float(style.outlineOffset)
    elif isinstance(style.outlineOffset, str):
        offset = _lengthValue(style.outlineOffset) or 0.0
    color = style.outlineColor
    lineStyle = str(style.outlineStyle or "solid").strip().lower()
    if isinstance(style.outline, str):
        for token in _splitTokens(style.outline):
            lowered = token.lower()
            number = _lengthValue(token)
            if number is not None:
                width = number
            elif lowered in _OUTLINE_STYLES:
                lineStyle = lowered
            elif _parseCssColor(token) is not None:
                color = token
    return width, color, offset, lineStyle


def _svgIntrinsicSize(markup: str) -> Size | None:
    """Intrinsic size declared by an SVG: viewBox, or width/height."""
    viewBox = re.search(r"viewBox=\"([\d.\-\s]+)\"", markup)
    if viewBox is not None:
        parts = viewBox.group(1).split()
        if len(parts) == 4:
            return Size(float(parts[2]), float(parts[3]))
    width = re.search(r"width=\"([\d.]+)", markup)
    height = re.search(r"height=\"([\d.]+)", markup)
    if width is not None and height is not None:
        return Size(float(width.group(1)), float(height.group(1)))
    return None


def _objectPosition(value: Any) -> tuple[float, float]:
    """(x, y) fractions from a CSS ``object-position`` value."""
    if not isinstance(value, str) or not value.strip():
        return (0.5, 0.5)
    x: float | None = None
    y: float | None = None
    for token in value.strip().lower().split():
        if token in ("left", "right") and x is None:
            x = 0.0 if token == "left" else 1.0
        elif token in ("top", "bottom") and y is None:
            y = 0.0 if token == "top" else 1.0
        elif token == "center":
            if x is None:
                x = 0.5
            elif y is None:
                y = 0.5
        elif token.endswith("%"):
            with contextlib.suppress(ValueError):
                number = float(token[:-1]) / 100
                if x is None:
                    x = number
                elif y is None:
                    y = number
    return (x if x is not None else 0.5, y if y is not None else 0.5)


def _objectFitRect(
    frame: Frame,
    imageWidth: float,
    imageHeight: float,
    fit: str | None,
    position: tuple[float, float] = (0.5, 0.5),
) -> Frame:
    """The drawn image box inside *frame* for a CSS ``object-fit``."""
    if imageWidth <= 0 or imageHeight <= 0 or frame.width <= 0 or frame.height <= 0:
        return frame
    mode = (fit or "fill").lower()
    if mode == "fill":
        return frame
    if mode == "none":
        width, height = imageWidth, imageHeight
    else:
        scale = min(frame.width / imageWidth, frame.height / imageHeight)
        if mode == "cover":
            scale = max(frame.width / imageWidth, frame.height / imageHeight)
        elif mode == "scale-down":
            scale = min(scale, 1.0)
        width, height = imageWidth * scale, imageHeight * scale
    return Frame(
        frame.x + (frame.width - width) * position[0],
        frame.y + (frame.height - height) * position[1],
        width,
        height,
    )


def _snapOffset(offset: float, targets: list[float], threshold: float | None = None) -> float:
    """Snap *offset* to the nearest target, always or within *threshold*."""
    if not targets:
        return offset
    nearest = min(targets, key=lambda target: abs(target - offset))
    if threshold is not None and abs(nearest - offset) > threshold:
        return offset
    return nearest


def _snapTargets(
    container: Frame,
    children: list[tuple[Frame, str | None]],
    axis: str = "y",
) -> list[float]:
    """Scroll offsets that align children with the container's snap edges."""
    start = container.y if axis == "y" else container.x
    size = container.height if axis == "y" else container.width
    targets: list[float] = []
    for frame, align in children:
        if not align:
            continue
        tokens = align.lower().split()
        value = tokens[0] if tokens else "start"
        if axis == "x" and len(tokens) > 1:
            value = tokens[1]
        childStart = frame.y if axis == "y" else frame.x
        childSize = frame.height if axis == "y" else frame.width
        if value == "center":
            targets.append(childStart + childSize / 2 - size / 2 - start)
        elif value == "end":
            targets.append(childStart + childSize - size - start)
        else:
            targets.append(childStart - start)
    return targets


def _backdropRegion(frame: Frame, viewport: Frame, clip: Frame | None = None) -> Frame | None:
    """The visible part of a node's backdrop, in device coordinates."""
    region = _clipped(frame, viewport)
    if region is not None and clip is not None:
        region = _clipped(region, clip)
    return region


def _contentExtent(node: _Node) -> Size:
    """The extent of a container's descendants, relative to its origin."""
    maxX = 0.0
    maxY = 0.0

    def walk(item: _Node) -> None:
        nonlocal maxX, maxY
        frame = item.frame
        maxX = max(maxX, frame.x + frame.width)
        maxY = max(maxY, frame.y + frame.height)
        for child in item.children:
            if isinstance(child, _Node):
                walk(child)

    for child in node.children:
        if isinstance(child, _Node):
            walk(child)
    return Size(max(maxX - node.frame.x, 0.0), max(maxY - node.frame.y, 0.0))


def _scrollPortOf(node: _Node) -> Frame:
    """The nearest scrollable ancestor frame, or the topmost ancestor."""
    item = node.parent
    top: _Node = node
    values = {"hidden", "scroll", "auto", "clip"}
    while item is not None:
        style = item.props.get("style")
        if isinstance(style, Style):
            clipX = style.overflowX if style.overflowX is not None else style.overflow
            clipY = style.overflowY if style.overflowY is not None else style.overflow
            if clipX in values or clipY in values:
                return item.frame
        top = item
        item = item.parent
    return top.frame


def _hitPoints(node: _Node, x: float, y: float) -> list[tuple[_Node, float, float]]:
    """Hit-test in paint order (bottom to top) with node-local points."""
    hits: list[tuple[_Node, float, float]] = []

    def visit(
        item: _Node,
        clip: Frame | None,
        pointX: float,
        pointY: float,
        scrollX: float,
        scrollY: float,
    ) -> None:
        if item.kind == "#text":
            return
        style = item.props.get("style")
        if isinstance(style, Style) and (style.display == "none" or style.visibility == "hidden"):
            return
        if isinstance(style, Style):
            transforms = _resolveTransforms(_parseTransforms(style.transform), item.frame)
            if transforms:
                centerX, centerY = _transformOrigin(style.transformOrigin, item.frame)
                matrix = _transformMatrix44(transforms, centerX, centerY)
                inverse = skia.Matrix() if skia is not None else None
                if inverse is not None and matrix.invert(inverse):
                    pointX, pointY = inverse.mapXY(pointX, pointY)
                else:
                    pointX, pointY = _applyPoint(
                        _invert(_transformMatrix(transforms, centerX, centerY)),
                        pointX,
                        pointY,
                    )
        stickyX = 0.0
        stickyY = 0.0
        if isinstance(style, Style) and style.position == "sticky":
            stickyX, stickyY = _stickyOffset(
                item.frame,
                item.parent.frame if item.parent is not None else item.frame,
                scrollX,
                scrollY,
                top=_insetValue(style.top),
                right=_insetValue(style.right),
                bottom=_insetValue(style.bottom),
                left=_insetValue(style.left),
                viewport=_scrollPortOf(item),
            )
        shifted = Frame(
            item.frame.x + stickyX,
            item.frame.y + stickyY,
            item.frame.width,
            item.frame.height,
        )
        frame = _clipped(shifted, clip)
        if (
            frame is not None
            and frame.width > 0
            and frame.height > 0
            and frame.x <= pointX <= frame.x + frame.width
            and frame.y <= pointY <= frame.y + frame.height
        ):
            pointer = style.pointerEvents if isinstance(style, Style) else None
            if pointer not in {"none", "box-none"}:
                hits.append((item, pointX - shifted.x, pointY - shifted.y))
        childClip = clip
        if isinstance(style, Style):
            clipX = style.overflowX if style.overflowX is not None else style.overflow
            clipY = style.overflowY if style.overflowY is not None else style.overflow
            clipValues = {"hidden", "scroll", "auto", "clip"}
            clipsX = clipX in clipValues
            clipsY = clipY in clipValues
            if clipsX or clipsY:
                if frame is None:
                    return
                band = Frame(
                    shifted.x if clipsX else -1e9,
                    shifted.y if clipsY else -1e9,
                    shifted.width if clipsX else 2e9,
                    shifted.height if clipsY else 2e9,
                )
                childClip = _clipped(band, clip)
                if childClip is None:
                    return
        scrollX += item.scrollX
        scrollY += item.scrollY
        if (item.scrollX or item.scrollY) and childClip is not None:
            childClip = Frame(
                childClip.x + item.scrollX,
                childClip.y + item.scrollY,
                childClip.width,
                childClip.height,
            )
        pointX = pointX - stickyX + item.scrollX
        pointY = pointY - stickyY + item.scrollY
        children = [child for child in item.children if isinstance(child, _Node)]
        children.sort(key=_zIndex)
        for child in children:
            visit(child, childClip, pointX, pointY, scrollX, scrollY)

    visit(node, None, x, y, 0.0, 0.0)
    return hits


def _hit(node: _Node, x: float, y: float) -> list[_Node]:
    """Hit-test in paint order (bottom to top); callers iterate reversed."""
    return [item for item, _, _ in _hitPoints(node, x, y)]


def _focusables(node: _Node) -> list[_Node]:
    """Nodes that can take focus, in paint order."""
    found: list[_Node] = []

    def walk(item: _Node) -> None:
        style = item.props.get("style")
        if isinstance(style, Style) and (style.display == "none" or style.visibility == "hidden"):
            return
        if item.kind == "Input" or callable(item.props.get("onPress")):
            found.append(item)
        children = [child for child in item.children if isinstance(child, _Node)]
        children.sort(key=_zIndex)
        for child in children:
            walk(child)

    walk(node)
    return found


def _nearestScope(node: _Node) -> _Node | None:
    """The closest focus scope containing *node*."""
    item: _Node | None = node
    while item is not None:
        if item.props.get("_focusScope"):
            return item
        item = item.parent
    return None


def _topScope(node: _Node) -> _Node | None:
    """The last focus scope in paint order (the topmost dialog)."""
    found: _Node | None = node if node.props.get("_focusScope") else None
    children = [child for child in node.children if isinstance(child, _Node)]
    children.sort(key=_zIndex)
    for child in children:
        nested = _topScope(child)
        if nested is not None:
            found = nested
    return found


def run(
    app: Element | Callable[[], Element],
    *,
    title: str = "Ruo",
    size: tuple[int, int] = (800, 600),
    watch: Path | None = None,
    styles: StyleSheet | Callable[[], StyleSheet] | None = None,
) -> None:
    """Render a Ruo tree with Skia and display it in an interactive GTK window."""
    import gi

    gi.require_version("Gtk", "4.0")
    gi.require_version("Gdk", "4.0")
    from gi.repository import Gdk, GLib, Gtk

    width, height = size
    backend = SkiaBackend(defaultTransition=0.12)
    # This runner paints through Cairo, so lay out with Cairo's text metrics.
    backend.textMeasurer = backend.measureTextCairo
    state: dict[str, Any] = {
        "node": None,
        "root": None,
        "focused": None,
        "w": width,
        "h": height,
        "scroll": 0.0,
        "scrollX": 0.0,
        "focusScope": None,
    }

    def currentStyles() -> StyleSheet:
        if styles is None:
            return StyleSheet(classes={})
        return styles() if callable(styles) else styles

    def mount() -> None:
        node = backend.createInstance("View", {"style": Style(width=state["w"], height=state["h"])})
        root = Root(
            backend,
            node,
            size=Size(state["w"], state["h"]),
            styles=currentStyles(),
        )
        element = app() if callable(app) else app
        root.render(element)
        state["node"] = node
        state["root"] = root
        state["scroll"] = 0.0
        state["scrollX"] = 0.0
        backend.setScroll(0.0, 0.0)

    mount()
    appGtk = Gtk.Application(application_id="dev.ruo.skia")

    def onActivate(application: Gtk.Application) -> None:
        window = Gtk.ApplicationWindow(application=application, title=title)
        window.set_default_size(width, height)
        picture = Gtk.Picture()
        picture.set_can_shrink(True)
        picture.set_hexpand(True)
        picture.set_vexpand(True)
        with contextlib.suppress(Exception):
            picture.set_content_fit(Gtk.ContentFit.FILL)

        def redraw() -> None:
            node = state["node"]
            root = state["root"]
            if node is None or root is None:
                return
            backend.setDocumentExtent(root.contentSize)
            scale = 1.0
            with contextlib.suppress(Exception):
                scale = float(picture.get_scale_factor())
            width = max(state["w"], 1)
            height = max(state["h"], 1)
            result = None
            with contextlib.suppress(Exception):
                result = backend.renderPixelsIncremental(node, width, height, scale)
            if result is not None:
                pixels, pxWidth, pxHeight = result
                texture = Gdk.MemoryTexture.new(
                    pxWidth,
                    pxHeight,
                    Gdk.MemoryFormat.B8G8R8A8_PREMULTIPLIED,
                    GLib.Bytes.new(pixels),
                    pxWidth * 4,
                )
                picture.set_paintable(texture)
            capture = os.environ.get("RUO_SCREENSHOT")
            if capture:
                with contextlib.suppress(OSError):
                    Path(capture).write_bytes(backend.renderPng(node, width, height, scale))

        ticks: dict[str, int] = {}

        def nextFrame(name: str, action: Callable[[], None]) -> None:
            """Coalesce *action* into the next frame clock tick."""
            if ticks.get(name):
                return

            def onTick(_widget: Any, _clock: Any) -> bool:
                ticks[name] = 0
                action()
                return False

            ticks[name] = picture.add_tick_callback(onTick)

        def requestRedraw() -> None:
            nextFrame("redraw", redraw)

        def commitFrame() -> None:
            root = state["root"]
            if root is not None:
                root.flush()
            syncFocus()
            pumpAnimations()
            requestRedraw()

        def requestCommit() -> None:
            nextFrame("commit", commitFrame)

        def pumpAnimations() -> None:
            if backend.hasAnimations():
                backend.advanceAnimations()
                requestRedraw()
                nextFrame("anim", pumpAnimations)
            drainAnimationEvents()

        def drainAnimationEvents() -> None:
            """Dispatch queued animation/transition events through the runtime."""
            for item, event in backend.takeAnimationEvents():
                if item.parent is None and item is not state.get("node"):
                    continue
                dispatchEvent(event, item)

        def dispatch(action: Any) -> None:
            """Run app callbacks as a single atomic commit."""
            root = state["root"]
            if root is None:
                action()
            else:
                with root.batch():
                    action()
            pumpAnimations()

        def eventPath(item: Any) -> list[str]:
            """Target-first node ids, the path :meth:`Root.dispatch` expects."""
            path: list[str] = []
            current = item
            while current is not None:
                path.append(str(id(current)))
                current = current.parent
            return path

        def dispatchEvent(event: Any, item: Any) -> Any:
            root = state["root"]
            if root is None or item is None:
                return None
            return root.dispatch(event, eventPath(item))

        def sendKey(kind: str, keyval: int, modifiers: int) -> Any:
            """Dispatch a DOM keyboard event from a GDK key signal."""
            name = Gdk.keyval_name(keyval) or ""
            key = name
            if len(name) == 1 and name.isalpha():
                key = name.upper() if modifiers & Gdk.ModifierType.SHIFT_MASK else name.lower()
            code = f"Key{name.upper()}" if len(name) == 1 and name.isalpha() else name
            names: set[str] = set()
            if modifiers & Gdk.ModifierType.CONTROL_MASK:
                names.add("Control")
            if modifiers & Gdk.ModifierType.SHIFT_MASK:
                names.add("Shift")
            if modifiers & Gdk.ModifierType.ALT_MASK:
                names.add("Alt")
            if modifiers & (Gdk.ModifierType.META_MASK | Gdk.ModifierType.SUPER_MASK):
                names.add("Meta")
            focused = state.get("focused")
            item = focused if isinstance(focused, _Node) else state.get("node")
            return dispatchEvent(
                KeyboardEvent(kind, key=key, code=code, modifiers=frozenset(names)),
                item,
            )

        def maxScroll() -> float:
            root = state["root"]
            if root is None:
                return 0.0
            content = float(root.contentSize.height)
            return max(content - float(state["h"]), 0.0)

        def maxScrollX() -> float:
            root = state["root"]
            if root is None:
                return 0.0
            content = float(root.contentSize.width)
            return max(content - float(state["w"]), 0.0)

        def setScroll(y: float, x: float | None = None) -> None:
            value = min(max(y, 0.0), maxScroll())
            valueX = state["scrollX"] if x is None else min(max(x, 0.0), maxScrollX())
            if value == state["scroll"] and valueX == state["scrollX"]:
                return
            state["scroll"] = value
            state["scrollX"] = valueX
            backend.setScroll(value, valueX)
            root = state["root"]
            if root is not None:
                root.setScroll(valueX, value)
            pointer = state.get("pointer")
            if pointer is not None:
                updateHoverAt(*pointer)
            requestRedraw()

        snap: dict[str, Any] = {"id": 0, "node": None}

        def scheduleSnap(node: _Node) -> None:
            """Snap a container after the wheel has settled."""
            if snap["id"]:
                GLib.source_remove(snap["id"])
            snap["node"] = node

            def applySnap() -> bool:
                snap["id"] = 0
                target = snap["node"]
                if isinstance(target, _Node) and backend.snapScroll(target):
                    requestRedraw()
                return False

            snap["id"] = GLib.timeout_add(140, applySnap)

        caret = {"id": 0, "on": True}

        def stopCaret() -> None:
            if caret["id"]:
                GLib.source_remove(caret["id"])
                caret["id"] = 0

        def startCaret(node: _Node) -> None:
            stopCaret()
            caret["on"] = True
            node.props["_caret"] = True

            def blink() -> bool:
                current = state.get("focused")
                if not isinstance(current, _Node):
                    caret["id"] = 0
                    return False
                caret["on"] = not caret["on"]
                current.props["_caret"] = caret["on"]
                backend.invalidate(current)
                requestRedraw()
                return True

            caret["id"] = GLib.timeout_add(530, blink)

        def syncSize(*_: Any) -> None:
            # Use the picture allocation; the window size includes decorations.
            w = int(picture.get_width() or 0)
            h = int(picture.get_height() or 0)
            if w <= 1 or h <= 1:
                w, h = int(window.get_width() or width), int(window.get_height() or height)
            if w <= 1 or h <= 1:
                return
            if w == state["w"] and h == state["h"]:
                return
            state["w"], state["h"] = max(w, 1), max(h, 1)
            root = state["root"]
            node = state["node"]
            if root is not None and node is not None:
                node.props["style"] = Style(width=state["w"], height=state["h"])
                root.setSize(Size(state["w"], state["h"]))
                setScroll(state["scroll"], state["scrollX"])
                requestRedraw()

        def focusNode(target: _Node | None) -> None:
            previous = state.get("focused")
            previousId = str(id(previous)) if isinstance(previous, _Node) else None
            targetId = str(id(target)) if isinstance(target, _Node) else None
            stopCaret()
            if isinstance(previous, _Node) and previous is not target:
                previous.props["_focused"] = False
                backend.invalidate(previous)
                if callable(previous.props.get("onFocus")):
                    previous.props["onFocus"](False)
                for kind in ("blur", "focusout"):
                    dispatchEvent(FocusEvent(kind, related_target=targetId), previous)
            if isinstance(target, _Node):
                target.props["_focused"] = True
                if previous is not target:
                    caretIndex = len(str(target.props.get("value", "")))
                    target.props["_caretIndex"] = caretIndex
                    target.props["_selectionAnchor"] = caretIndex
                backend.invalidate(target)
                if callable(target.props.get("onFocus")):
                    target.props["onFocus"](True)
                for kind in ("focus", "focusin"):
                    dispatchEvent(FocusEvent(kind, related_target=previousId), target)
                if target.kind == "Input":
                    startCaret(target)
            backend._focusedNode = target
            state["focused"] = target

        def syncFocus() -> None:
            """Enter the topmost dialog scope, keep focus inside, restore on close."""
            node = state["node"]
            if node is None:
                return
            scope = _topScope(node)
            current = state.get("focusScope")
            if scope is None:
                if current is not None:
                    previous = current.get("previous")
                    state["focusScope"] = None
                    if isinstance(previous, _Node):
                        focusNode(previous)
                return
            focused = state.get("focused")
            if current is None or current.get("node") is not scope:
                state["focusScope"] = {"node": scope, "previous": focused}
                items = _focusables(scope)
                if items:
                    focusNode(items[0])
            elif not isinstance(focused, _Node) or _nearestScope(focused) is not scope:
                items = _focusables(scope)
                if items:
                    focusNode(items[0])

        def pointerEvent(
            eventType: str, x: float, y: float, target: Any, button: int = 0, buttons: int = 0
        ) -> Any:
            """Dispatch a DOM-shaped pointer event at window (x, y)."""
            if target is None:
                return None
            return dispatchEvent(
                PointerEvent(
                    eventType,
                    x=x,
                    y=y,
                    page_x=x,
                    page_y=y,
                    button=button,
                    buttons=buttons,
                    pointer_type="mouse",
                ),
                target,
            )

        def onClick(_gesture: Any, _n: int, x: float, y: float) -> None:
            node = state["node"]
            if node is None:
                return
            hits = _hit(node, x + state["scrollX"], y + state["scroll"])
            if hits:
                result = pointerEvent("pointerdown", x, y, hits[-1], button=1, buttons=1)
                if result is not None and result.calls:
                    backend._pointerTarget = hits[-1]
            # focus text input or a keyboard surface (tabIndex) if clicked
            focused = None
            for item in reversed(hits):
                if item.kind == "Input" or item.props.get("tabIndex") is not None:
                    focused = item
                    break
            focusNode(focused)
            for item in reversed(hits):
                handler = item.props.get("onPress")
                if callable(handler):
                    backend._pressedNode = item
                    try:
                        dispatch(handler)
                    finally:
                        backend._pressedNode = None
                    requestRedraw()
                    return
            requestRedraw()

        def onKey(_controller: Any, keyval: int, _keycode: int, modifiers: int) -> bool:
            pressed = sendKey("keydown", keyval, modifiers)
            if pressed is not None and pressed.default_prevented:
                return True
            focused = state["focused"]
            keyName = _keyName(keyval)
            if (
                keyName is not None
                and isinstance(focused, _Node)
                and focused.kind != "Input"
                and _dispatchKey(focused, keyName)
            ):
                return True
            if keyval == Gdk.KEY_Tab:
                scope = _nearestScope(focused) if isinstance(focused, _Node) else None
                if scope is None and state["node"] is not None:
                    scope = _topScope(state["node"])
                if scope is not None:
                    items = _focusables(scope)
                    if items:
                        index = next(
                            (position for position, item in enumerate(items) if item is focused),
                            -1,
                        )
                        step = -1 if modifiers & Gdk.ModifierType.SHIFT_MASK else 1
                        focusNode(items[(index + step) % len(items)])
                        requestRedraw()
                        return True
            if keyval == Gdk.KEY_Escape:
                scope = _nearestScope(focused) if isinstance(focused, _Node) else None
                if scope is None and state["node"] is not None:
                    scope = _topScope(state["node"])
                handler = scope.props.get("_onClose") if scope is not None else None
                if callable(handler):
                    dispatch(handler)
                    return True
            if not isinstance(focused, _Node) or focused.kind != "Input":
                page = max(state["h"] * 0.9, 1)
                if keyval == Gdk.KEY_Page_Down:
                    setScroll(state["scroll"] + page)
                    return True
                if keyval == Gdk.KEY_Page_Up:
                    setScroll(state["scroll"] - page)
                    return True
                if keyval == Gdk.KEY_Down:
                    setScroll(state["scroll"] + 48)
                    return True
                if keyval == Gdk.KEY_Up:
                    setScroll(state["scroll"] - 48)
                    return True
                if keyval == Gdk.KEY_Home:
                    setScroll(0)
                    return True
                if keyval == Gdk.KEY_End:
                    setScroll(maxScroll())
                    return True
                return False
            from ruo_skia.gsk import _clipboardText, _editInput

            display = Gdk.Display.get_default()
            clipboard = display.get_clipboard() if display is not None else None

            def readClipboard(callback: Callable[[str], None]) -> None:
                def done(source: Any, result: Any) -> None:
                    with contextlib.suppress(Exception):
                        callback(source.read_text_finish(result))

                reader = getattr(clipboard, "read_text_async", None)
                if reader is not None:
                    reader(None, done)

            deadMarks = {
                Gdk.KEY_dead_grave: "\u0300",
                Gdk.KEY_dead_acute: "\u0301",
                Gdk.KEY_dead_circumflex: "\u0302",
                Gdk.KEY_dead_tilde: "\u0303",
                Gdk.KEY_dead_diaeresis: "\u0308",
                Gdk.KEY_dead_cedilla: "\u0327",
            }
            if keyval in deadMarks:
                state["deadMark"] = deadMarks[keyval]
                return True
            if keyval == Gdk.KEY_Escape:
                state["deadMark"] = ""
            uni = Gdk.keyval_to_unicode(keyval)
            text = chr(uni) if uni and uni >= 32 else ""
            mark = str(state.get("deadMark") or "")
            if mark and text:
                text = _composeDead(mark, text)
                state["deadMark"] = ""
            handled = _editInput(
                focused,
                keyval,
                shift=bool(modifiers & Gdk.ModifierType.SHIFT_MASK),
                shortcut=bool(
                    modifiers & (Gdk.ModifierType.CONTROL_MASK | Gdk.ModifierType.META_MASK)
                ),
                text=text,
                setClipboard=_clipboardText(clipboard),
                readClipboard=readClipboard,
            )
            if handled:
                startCaret(focused)
                backend.invalidate(focused)
                requestRedraw()
            return handled

        def updateHoverAt(x: float, y: float) -> None:
            node = state["node"]
            if node is None:
                return
            target = None
            pointer = "default"
            for item in reversed(_hit(node, x + state["scrollX"], y + state["scroll"])):
                if item.kind == "Input":
                    target, pointer = item, "text"
                    break
                if callable(item.props.get("onPress")) or item.kind == "Button":
                    target, pointer = item, "pointer"
                    break
            if isinstance(target, _Node):
                pointer = _cursorFor(backend._style(target), pointer)
            with contextlib.suppress(Exception):
                picture.set_cursor_from_name(pointer)
            hovered = state.get("hovered")
            if target is hovered:
                return

            def updateHover() -> None:
                if isinstance(hovered, _Node) and callable(hovered.props.get("onHover")):
                    hovered.props["onHover"](False)
                state["hovered"] = target
                backend._hoveredNode = target
                if isinstance(target, _Node) and callable(target.props.get("onHover")):
                    target.props["onHover"](True)

            dispatch(updateHover)
            requestRedraw()

        def onMotion(_controller: Any, x: float, y: float) -> None:
            state["pointer"] = (x, y)
            if backend._pointerTarget is not None:
                # Pointer capture: a drag keeps receiving moves outside its handle.
                pointerEvent("pointermove", x, y, backend._pointerTarget, buttons=1)
                requestRedraw()
            updateHoverAt(x, y)

        def onRelease(_gesture: Any, _n: int, x: float, y: float) -> None:
            target = backend._pointerTarget
            if target is not None:
                backend._pointerTarget = None
                pointerEvent("pointerup", x, y, target)
                requestRedraw()

        def onScroll(controller: Any, dx: float, dy: float) -> bool:
            unit = Gdk.ScrollUnit.WHEEL
            with contextlib.suppress(Exception):
                unit = controller.get_unit()
            step = 48.0 if unit == Gdk.ScrollUnit.WHEEL else 1.0
            deltaX = dx * step
            deltaY = dy * step
            pointer = state.get("pointer")
            node = state["node"]
            if pointer is not None and node is not None:
                # Scroll the deepest scrollable container first, then chain up.
                for item in reversed(
                    _hit(node, pointer[0] + state["scrollX"], pointer[1] + state["scroll"])
                ):
                    style = item.props.get("style")
                    if not isinstance(style, Style):
                        continue
                    scrollX = style.overflowX if style.overflowX is not None else style.overflow
                    scrollY = style.overflowY if style.overflowY is not None else style.overflow
                    stepX = deltaX if scrollX in {"scroll", "auto"} else 0.0
                    stepY = deltaY if scrollY in {"scroll", "auto"} else 0.0
                    if not (stepX or stepY):
                        continue
                    if backend.scrollBy(item, stepX, stepY):
                        dispatchEvent(
                            ScrollEvent(
                                "scroll",
                                scroll_x=item.scrollX,
                                scroll_y=item.scrollY,
                            ),
                            item,
                        )
                        scheduleSnap(item)
                        updateHoverAt(*pointer)
                        requestRedraw()
                        return True
            setScroll(state["scroll"] + deltaY, state["scrollX"] + deltaX)
            rootNode = state.get("node")
            if rootNode is not None:
                dispatchEvent(
                    ScrollEvent(
                        "scroll",
                        scroll_x=state["scrollX"],
                        scroll_y=state["scroll"],
                    ),
                    rootNode,
                )
            return True

        dragging: dict[str, Any] = {
            "node": None,
            "shift": 0.0,
            "handler": None,
            "drop": None,
            "dropAllowed": False,
            "dropX": 0.0,
            "dropY": 0.0,
        }

        def onDragBegin(_gesture: Any, x: float, y: float) -> None:
            node = state["node"]
            if node is None:
                return
            hits = _hit(node, x + state["scrollX"], y + state["scroll"])
            handler = _dragHandler(hits)
            dragging["handler"] = handler
            if handler is not None:
                if callable(handler.props.get("onDragStart")):
                    handler.props["onDragStart"](x + state["scrollX"], y + state["scroll"])
                dispatchEvent(DragEvent("dragstart", x=x, y=y), handler)
                dragging["drop"] = None
                dragging["dropAllowed"] = False
                return
            target = None
            textTarget = None
            for item in reversed(hits):
                if item.kind == "Input":
                    target = item
                    break
                if textTarget is None and _textSelectable(item):
                    textTarget = item
            if target is None and textTarget is not None and textTarget.frame is not None:
                index = backend._textIndexAt(textTarget, x + state["scrollX"], y + state["scroll"])
                textTarget.props["_selectionAnchor"] = index
                textTarget.props["_selectionFocus"] = index
                dragging["node"] = textTarget
                backend.invalidate(textTarget)
                requestRedraw()
                return
            if target is None or target.frame is None:
                dragging["node"] = None
                return
            focusNode(target)
            measure = backend._measureContext()
            if measure is None:
                dragging["node"] = None
                return
            style = backend._style(target)
            dragging["shift"] = backend._textInputShiftCairo(measure, target, style, target.frame)
            index = backend._textInputIndexAtCairo(
                measure,
                target,
                style,
                target.frame,
                x + state["scrollX"],
                dragging["shift"],
            )
            target.props["_selectionAnchor"] = index
            target.props["_caretIndex"] = index
            dragging["node"] = target
            backend.invalidate(target)
            requestRedraw()

        def onDragUpdate(gesture: Any, offsetX: float, offsetY: float) -> None:
            handler = dragging.get("handler")
            if handler is not None:
                if callable(handler.props.get("onDrag")):
                    handler.props["onDrag"](offsetX, offsetY)
                dispatchEvent(DragEvent("drag", x=offsetX, y=offsetY), handler)
                node = state["node"]
                _ok, startX, startY = gesture.get_start_point()
                docX = startX + offsetX + state["scrollX"]
                docY = startY + offsetY + state["scroll"]
                target = _dropTarget(_hit(node, docX, docY)) if node is not None else None
                previous = dragging.get("drop")
                if target is not previous:
                    if previous is not None:
                        dispatchEvent(DragEvent("dragleave", x=docX, y=docY), previous)
                    if target is not None:
                        dispatchEvent(DragEvent("dragenter", x=docX, y=docY), target)
                    dragging["drop"] = target
                    dragging["dropAllowed"] = False
                dragging["dropX"], dragging["dropY"] = docX, docY
                if target is not None:
                    result = dispatchEvent(DragEvent("dragover", x=docX, y=docY), target)
                    dragging["dropAllowed"] = bool(
                        callable(target.props.get("onDrop"))
                        or (result is not None and result.default_prevented)
                    )
                return
            target = dragging["node"]
            if target is None or target.frame is None:
                return
            _ok, startX, startY = gesture.get_start_point()
            if _textSelectable(target):
                index = backend._textIndexAt(
                    target,
                    startX + offsetX + state["scrollX"],
                    startY + offsetY + state["scroll"],
                )
                target.props["_selectionFocus"] = index
                backend.invalidate(target)
                requestRedraw()
                return
            measure = backend._measureContext()
            if measure is None:
                return
            index = backend._textInputIndexAtCairo(
                measure,
                target,
                backend._style(target),
                target.frame,
                startX + offsetX + state["scrollX"],
                dragging["shift"],
            )
            target.props["_caretIndex"] = index
            backend.invalidate(target)
            requestRedraw()

        def onDragEnd(_gesture: Any, _offsetX: float, _offsetY: float) -> None:
            handler = dragging.get("handler")
            dragging["handler"] = None
            target = dragging.get("drop")
            dragging["drop"] = None
            if target is not None:
                # drop is only allowed when the target accepted the drag or
                # declares an onDrop handler; otherwise it is a leave.
                kind = "drop" if dragging.get("dropAllowed") else "dragleave"
                dispatchEvent(DragEvent(kind, x=dragging["dropX"], y=dragging["dropY"]), target)
            dragging["dropAllowed"] = False
            if handler is not None and callable(handler.props.get("onDragEnd")):
                handler.props["onDragEnd"]()
            if handler is not None:
                dispatchEvent(DragEvent("dragend"), handler)

        drag = Gtk.GestureDrag()
        drag.connect("drag-begin", onDragBegin)
        drag.connect("drag-update", onDragUpdate)
        drag.connect("drag-end", onDragEnd)
        picture.add_controller(drag)

        click = Gtk.GestureClick()
        click.connect("pressed", onClick)
        click.connect("released", onRelease)
        picture.add_controller(click)

        key = Gtk.EventControllerKey()
        key.connect("key-pressed", onKey)

        def onKeyReleased(_controller: Any, keyval: int, _keycode: int, modifiers: int) -> bool:
            sendKey("keyup", keyval, modifiers)
            return False

        key.connect("key-released", onKeyReleased)
        window.add_controller(key)

        motion = Gtk.EventControllerMotion()
        motion.connect("motion", onMotion)
        picture.add_controller(motion)

        wheel = Gtk.EventControllerScroll.new(Gtk.EventControllerScrollFlags.BOTH_AXES)
        wheel.connect("scroll", onScroll)
        picture.add_controller(wheel)

        window.set_child(picture)
        window.present()
        GLib.idle_add(syncSize)

        def syncScale(*_: Any) -> None:
            requestRedraw()

        def queueSyncSize(*_: Any) -> None:
            nextFrame("size", syncSize)

        def onMapped(*_: Any) -> None:
            surface = window.get_surface()
            if surface is None:
                return
            for prop in ("width", "height"):
                with contextlib.suppress(Exception):
                    surface.connect(f"notify::{prop}", queueSyncSize)
            with contextlib.suppress(Exception):
                surface.connect("notify::scale-factor", syncScale)
            queueSyncSize()

        window.connect("map", onMapped)
        for prop in ("default-width", "default-height"):
            with contextlib.suppress(Exception):
                window.connect(f"notify::{prop}", queueSyncSize)
        if state["root"] is not None:
            state["root"].onUpdate = requestCommit
        redraw()

        if watch is not None:
            mtimes: dict[Path, float] = {}

            def snapshot() -> dict[Path, float]:
                return {
                    path: path.stat().st_mtime
                    for path in watch.rglob("*.py")
                    if "__pycache__" not in path.parts
                }

            mtimes.update(snapshot())

            def poll() -> bool:
                current = snapshot()
                if current == mtimes:
                    return True
                mtimes.clear()
                mtimes.update(current)
                import sys

                for name, mod in list(sys.modules.items()):
                    modPath = getattr(mod, "__file__", None)
                    if not modPath:
                        continue
                    try:
                        p = Path(modPath).resolve()
                    except Exception:
                        continue
                    if watch.resolve() in p.parents or p == watch.resolve():
                        sys.modules.pop(name, None)
                try:
                    mount()
                    if state["root"] is not None:
                        state["root"].onUpdate = requestCommit
                    syncSize()
                    requestRedraw()
                except Exception as exc:
                    print(f"[ruo] reload error: {exc}")
                return True

            GLib.timeout_add(400, poll)

    appGtk.connect("activate", onActivate)
    appGtk.run(None)
