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
from collections.abc import Callable, Mapping
from dataclasses import dataclass, field, fields, replace
from pathlib import Path
from typing import Any

from ruo import DEFAULT_THEME, Element, Root, Style, Theme
from ruo.css import styleFromMapping
from ruo.layout import Frame, Size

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


def _fontSize(style: Style) -> float:
    """Font size in pixels, accepting numbers or CSS length strings."""
    value = style.fontSize
    if isinstance(value, (int, float)) and not isinstance(value, bool):
        return float(value)
    if isinstance(value, str):
        text = value.strip().lower()
        with contextlib.suppress(ValueError):
            return float(text[:-2] if text.endswith("px") else text)
    return 14.0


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


def _parseCssColor(value: str) -> tuple[float, float, float, float] | None:
    """Parse a CSS color: hex, named, rgb(), hsl() or hwb()."""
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
    parent: _Node | None = None
    scrollX: float = 0.0
    scrollY: float = 0.0


@dataclass
class _Animation:
    node: _Node
    prop: str
    start: float
    duration: float
    fromValue: Any
    toValue: Any


class _SvgCanvas:
    """SVG canvas adapter: Skia SVGCanvas drops content inside saveLayer."""

    def __init__(self, target: Any) -> None:
        self.target = target

    def saveLayer(self, _bounds: Any, _paint: Any) -> int:
        return int(self.target.save())

    def __getattr__(self, name: str) -> Any:
        return getattr(self.target, name)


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
        self._scrollY = 0.0
        self._documentExtent = Size(0, 0)
        self._documentScrollbarStyle = Style()
        self._lastViewport: tuple[float, float] = (0, 0)
        self._animations: dict[int, dict[str, _Animation]] = {}
        self._animated: dict[int, dict[str, Any]] = {}
        self._filterStack: list[list[Filter]] = []
        self._keyframes: dict[str, Any] = {}
        self._cssAnimations: dict[int, _CssAnimation] = {}
        self._cssAnimated: dict[int, dict[str, Any]] = {}
        self._imageCache: dict[tuple[str, int, int], Any] = {}
        self._svgImageSources: list[str | None] | None = None
        self._textCache: dict[tuple[Any, ...], list[str]] = {}
        self._measureCtx: Any = None
        self._measureReady = False
        self._fontCache: dict[tuple[str, int, float], Any] = {}
        self._typefaceCache: dict[tuple[str, int], Any] = {}
        self.textMeasurer: Callable[[str, Style, float], Size] | None = None

    # -- tree ---------------------------------------------------------------

    def createInstance(self, kind: str, props: Mapping[str, Any]) -> _Node:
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
        path = Path(text)
        if text.lstrip().startswith("<svg") or (path.is_file() and path.suffix.lower() == ".svg"):
            markup = text if text.lstrip().startswith("<svg") else path.read_text()
            return _svgIntrinsicSize(markup)
        if path.is_file() and skia is not None:
            image = skia.Image.MakeFromEncoded(skia.Data.MakeWithCopy(path.read_bytes()))
            if image is not None:
                return Size(float(image.width()), float(image.height()))
        return None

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
            return Size(width, max(len(lines), 1) * lineHeight)
        ctx = self._measureContext()
        if ctx is not None:
            import cairo

            weight = (
                cairo.FONT_WEIGHT_BOLD
                if str(style.fontWeight).lower() in {"bold", "700", "600", "semibold"}
                else cairo.FONT_WEIGHT_NORMAL
            )
            ctx.select_font_face(self._family(style), cairo.FONT_SLANT_NORMAL, weight)
            ctx.set_font_size(fontSize)
            ctx.set_font_options(self._cairoFontOptions(cairo))
            lines = _textLines(text, maxWidth, lambda value: ctx.text_extents(value).width, style)
            width = max((ctx.text_extents(line).width for line in lines), default=0.0)
            if maxWidth > 0:
                width = min(width, maxWidth)
            return Size(width, max(len(lines), 1) * lineHeight)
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
            image = surface.makeImageSnapshot()
            data = image.encodeToData()
            if data is None:
                raise RuntimeError("failed to encode Skia image")
            return bytes(data)
        return self._renderPngCairo(node, width, height, scale)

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
        if self._surface is None or self._surfaceSize != (pixelWidth, pixelHeight):
            self._surface = cairo.ImageSurface(cairo.FORMAT_ARGB32, pixelWidth, pixelHeight)
            self._surfaceSize = (pixelWidth, pixelHeight)
            self._fullDamage = True
            self._damage.clear()

        ctx = cairo.Context(self._surface)
        ctx.scale(scale, scale)
        self._paintClip = None
        scroll = self._scrollY
        self._paintScroll = (0.0, scroll)
        if self._fullDamage:
            ctx.set_operator(cairo.OPERATOR_CLEAR)
            ctx.paint()
            ctx.set_operator(cairo.OPERATOR_OVER)
            ctx.save()
            ctx.translate(0, -scroll)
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
        self._damage.clear()
        self._surface.flush()
        return bytes(self._surface.get_data()), pixelWidth, pixelHeight

    def setScroll(self, y: float) -> None:
        """Translate the document by *y* pixels; forces a full repaint."""
        if y != self._scrollY:
            self._scrollY = y
            self._fullDamage = True
            self._damage.clear()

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
            0.0,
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
            0.0,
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
        allowed = _transitionProperties(current)
        animations = self._animations.get(id(node))
        overlay = self._animated.get(id(node))
        for prop in _ANIMATABLE:
            oldValue = getattr(previous, prop, None) if isinstance(previous, Style) else None
            newValue = getattr(current, prop)
            if oldValue == newValue:
                continue
            canAnimate = (
                duration > 0
                and (allowed is None or prop in allowed)
                and _canAnimate(oldValue)
                and _canAnimate(newValue)
            )
            if not canAnimate:
                if animations:
                    animations.pop(prop, None)
                if overlay:
                    overlay.pop(prop, None)
                continue
            fromValue = overlay.get(prop, oldValue) if overlay else oldValue
            if animations is None:
                animations = {}
                self._animations[id(node)] = animations
            animations[prop] = _Animation(
                node, prop, time.monotonic(), duration, fromValue, newValue
            )
        if animations is not None and not animations:
            self._animations.pop(id(node), None)
        if overlay is not None and not overlay:
            self._animated.pop(id(node), None)

    def hasAnimations(self) -> bool:
        """Whether transitions or CSS animations are still running."""
        return bool(self._animations) or any(
            not animation.finished for animation in self._cssAnimations.values()
        )

    def defineKeyframes(self, name: str, keyframes: Any) -> None:
        """Register a parsed ``@keyframes`` block for animations."""
        self._keyframes[name] = keyframes

    def _ensureCssAnimation(self, node: _Node) -> None:
        """Start, keep or stop the CSS animation declared by a node's style."""
        raw = node.props.get("style")
        style = raw if isinstance(raw, Style) else Style()
        spec = _parseAnimation(style.animation)
        current = self._cssAnimations.get(id(node))
        if spec is None or spec.name not in self._keyframes:
            if current is not None:
                self._cssAnimations.pop(id(node), None)
                self._cssAnimated.pop(id(node), None)
            return
        if current is not None and current.key == spec.key:
            return
        self._cssAnimations[id(node)] = _CssAnimation(
            node=node,
            key=spec.key,
            spec=spec,
            keyframes=self._keyframes[spec.name],
            start=time.monotonic(),
        )

    def advanceAnimations(self, now: float | None = None) -> bool:
        """Step running transitions; return whether any remains active."""
        now = time.monotonic() if now is None else now
        active = False
        for nodeId, animations in list(self._animations.items()):
            overlay = self._animated.get(nodeId)
            for prop, animation in list(animations.items()):
                elapsed = (
                    0.0 if animation.duration <= 0 else (now - animation.start) / animation.duration
                )
                if elapsed >= 1.0:
                    if overlay:
                        overlay.pop(prop, None)
                    animations.pop(prop, None)
                    self._invalidate(animation.node.frame)
                    continue
                if overlay is None:
                    overlay = {}
                    self._animated[nodeId] = overlay
                overlay[prop] = _interpolate(animation.fromValue, animation.toValue, _ease(elapsed))
                self._invalidate(animation.node.frame)
                active = True
            if not animations:
                self._animations.pop(nodeId, None)
                if not self._animated.get(nodeId):
                    self._animated.pop(nodeId, None)
        for nodeId, cssAnimation in list(self._cssAnimations.items()):
            if cssAnimation.finished:
                continue
            progress, finished = cssAnimation.progress(now - cssAnimation.start)
            declarations = _interpolateDeclarations(cssAnimation.keyframes, progress)
            cssOverlay: dict[str, Any] = {}
            style = styleFromMapping(declarations) if declarations else None
            if style is not None:
                for item in fields(Style):
                    value = getattr(style, item.name)
                    if value is not None:
                        cssOverlay[item.name] = value
            if cssOverlay:
                self._cssAnimated[nodeId] = cssOverlay
            self._invalidate(self._paintBounds(cssAnimation.node))
            if finished:
                cssAnimation.finished = True
                if cssAnimation.spec.fill not in ("forwards", "both"):
                    self._cssAnimated.pop(nodeId, None)
            else:
                active = True
        return active

    def _coalesceDamage(self, width: float, height: float) -> list[Frame]:
        """Clip, scroll and merge pending damage rects into a few regions."""
        rects: list[Frame] = []
        scroll = self._scrollY
        for frame in self._damage:
            # one pixel of margin for antialiasing and rounded corners
            x0 = max(frame.x - 1, 0)
            y0 = max(frame.y - 1 - scroll, 0)
            x1 = min(frame.x + frame.width + 1, width)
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
        return style

    def _drawNode(self, canvas: Any, node: _Node) -> None:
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
        radius = float(rawRadius) if isinstance(rawRadius, (int, float)) else 0.0
        rrect = skia.RRect.MakeRectXY(rect, radius, radius)

        clipX = style.overflowX if style.overflowX is not None else style.overflow
        clipY = style.overflowY if style.overflowY is not None else style.overflow
        clipValues = {"hidden", "scroll", "auto", "clip"}
        clipsX = clipX in clipValues
        clipsY = clipY in clipValues
        filters = _parseFilters(style.filter) + _parseFilters(style.backdropFilter)
        colorMatrix = _filterMatrix(filters)
        blur = next((entry.value for entry in filters if entry.kind == "blur"), 0.0)
        needsLayer = opacity < 1.0 or clipsX or clipsY or colorMatrix is not None or blur > 0
        if needsLayer:
            paint = skia.Paint(Alphaf=opacity)
            if colorMatrix is not None:
                paint.setColorFilter(skia.ColorFilters.Matrix(list(colorMatrix)))
            if blur > 0 and hasattr(skia.ImageFilters, "Blur"):
                paint.setImageFilter(skia.ImageFilters.Blur(blur / 2, blur / 2))
            canvas.saveLayer(rect, paint)
        else:
            canvas.save()

        transforms = _resolveTransforms(_parseTransforms(style.transform), frame)
        if transforms:
            centerX, centerY = _transformOrigin(style.transformOrigin, frame)
            canvas.translate(centerX, centerY)
            for transform in transforms:
                if transform.kind == "translate":
                    canvas.translate(transform.x, transform.y)
                elif transform.kind == "scale":
                    canvas.scale(transform.x, transform.y)
                elif transform.kind == "rotate":
                    canvas.rotate(transform.x)
                elif transform.kind == "skewX":
                    canvas.skew(math.tan(math.radians(transform.x)), 0)
                elif transform.kind == "skewY":
                    canvas.skew(0, math.tan(math.radians(transform.x)))
            canvas.translate(-centerX, -centerY)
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
            canvas.drawRRect(
                skia.RRect.MakeRectXY(
                    skia.Rect.MakeXYWH(
                        frame.x + shadow.offsetX,
                        frame.y + shadow.offsetY,
                        frame.width,
                        frame.height,
                    ),
                    radius,
                    radius,
                ),
                shadowPaint,
            )

        if style.backgroundColor:
            paint = skia.Paint(AntiAlias=True, Color=self._skColor(style.backgroundColor, 1.0))
            canvas.drawRRect(rrect, paint)
        gradient = _parseGradient(style.backgroundImage)
        if gradient is not None:
            # The shader API differs across skia-python versions: a missing
            # gradient must never break the frame.
            with contextlib.suppress(Exception):
                shader = self._gradientShader(gradient, frame)
                if shader is not None:
                    canvas.drawRRect(rrect, skia.Paint(AntiAlias=True, Shader=shader))

        self._drawBorders(canvas, rect, style, radius)

        outlineWidth, outlineColor, outlineOffset = _outlineParts(style)
        if outlineWidth > 0:
            outlinePaint = skia.Paint(
                AntiAlias=True,
                Color=self._skColor(outlineColor or style.color or "#FAFAFA"),
            )
            outer = outlineWidth + outlineOffset
            for outline in (
                skia.Rect.MakeXYWH(
                    frame.x - outer,
                    frame.y - outer,
                    frame.width + 2 * outer,
                    outlineWidth,
                ),
                skia.Rect.MakeXYWH(
                    frame.x - outer,
                    frame.y + frame.height + outlineOffset,
                    frame.width + 2 * outer,
                    outlineWidth,
                ),
                skia.Rect.MakeXYWH(
                    frame.x - outer,
                    frame.y - outlineOffset,
                    outlineWidth,
                    frame.height + 2 * outlineOffset,
                ),
                skia.Rect.MakeXYWH(
                    frame.x + frame.width + outlineOffset,
                    frame.y - outlineOffset,
                    outlineWidth,
                    frame.height + 2 * outlineOffset,
                ),
            ):
                canvas.drawRect(outline, outlinePaint)

        if clipsX and clipsY:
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
            self._drawImage(canvas, node, style, frame, rrect)
        elif node.kind == "TextInput":
            self._drawTextInput(canvas, node, style, frame)

        for child in _stacked(node.children, self._style):
            if child.kind == "#text":
                if node.kind != "Text" and child.frame is not None:
                    self._drawText(canvas, child, style, child.frame, plain=True)
                continue
            self._drawNode(canvas, child)
            self._drawNodeScrollbarSkia(canvas, child)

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

    def _clipPathSkia(self, canvas: Any, style: Style, frame: Frame) -> None:
        clip = _parseClipPath(style.clipPath)
        if clip is None or skia is None:
            return

        def length(value: tuple[float, bool], base: float) -> float:
            return value[0] * base / 100 if value[1] else value[0]

        path = skia.Path()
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

    def _drawBorders(self, canvas: Any, rect: Any, style: Style, radius: float) -> None:
        assert skia is not None
        top, right, bottom, left = self._borderEdges(style)
        sides = ("Top", "Right", "Bottom", "Left")
        colors: list[str | None] = [
            getattr(style, f"border{side}Color") or style.borderColor for side in sides
        ]
        if not any(colors) or max(top, right, bottom, left) <= 0:
            return
        color = self._skColor(colors[0], 1.0)
        if top == right == bottom == left and len(set(colors)) == 1:
            width = top
            inner = skia.Rect.MakeXYWH(
                rect.x() + width / 2,
                rect.y() + width / 2,
                max(rect.width() - width, 0.0),
                max(rect.height() - width, 0.0),
            )
            paint = skia.Paint(
                AntiAlias=True,
                Color=color,
                Style=skia.Paint.kStroke_Style,
                StrokeWidth=width,
            )
            innerRadius = max(radius - width / 2, 0.0)
            canvas.drawRRect(skia.RRect.MakeRectXY(inner, innerRadius, innerRadius), paint)
            return
        paint = skia.Paint(AntiAlias=True, Color=color, Style=skia.Paint.kStroke_Style)
        roundedClip = radius > 0
        if roundedClip:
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
        for (width, x1, y1, x2, y2), borderColor in zip(edges, colors, strict=True):
            if width <= 0:
                continue
            paint.setStrokeWidth(width)
            paint.setColor(self._skColor(borderColor, 1.0))
            canvas.drawLine(x1, y1, x2, y2, paint)
        if roundedClip:
            canvas.restore()

    def _family(self, style: Style) -> str:
        return style.fontFamily or "Adwaita Sans"

    def _font(self, style: Style) -> Any:
        assert skia is not None
        size = _fontSize(style)
        weight = style.fontWeight
        skWeight = skia.FontStyle.kNormal_Weight
        if isinstance(weight, (int, float)):
            skWeight = int(weight)
        elif isinstance(weight, str) and weight.lower() in {"bold", "semibold", "700", "600"}:
            skWeight = 700
        family = self._family(style)
        key = (family, skWeight, size)
        font = self._fontCache.get(key)
        if font is not None:
            return font
        faceKey = (family, skWeight)
        if faceKey in self._typefaceCache:
            typeface = self._typefaceCache[faceKey]
        else:
            fontStyle = skia.FontStyle(skWeight, 5, skia.FontStyle.kUpright_Slant)
            typeface = None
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
        font = self._font(style)
        paint = skia.Paint(AntiAlias=True, Color=self._skColor(style.color or "#FAFAFA", 1.0))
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
        lines = _textLines(text, maxWidth, font.measureText, style)
        align = (style.textAlign or "start").strip().lower()
        for index, line in enumerate(lines):
            if not line:
                continue
            lineWidth = font.measureText(line)
            offset = 0.0
            if align == "center":
                offset = (maxWidth - lineWidth) / 2
            elif align in {"right", "end"}:
                offset = maxWidth - lineWidth
            canvas.drawString(line, self._snap(x + offset), y + index * lineHeight, font, paint)

    def _drawImage(self, canvas: Any, node: _Node, style: Style, frame: Frame, rrect: Any) -> None:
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
        canvas.clipRRect(rrect, skia.ClipOp.kIntersect, True)
        canvas.drawImageRect(image, dst)
        canvas.restore()

    def _drawTextInput(self, canvas: Any, node: _Node, style: Style, frame: Frame) -> None:
        assert skia is not None
        value = str(node.props.get("value") or "")
        placeholder = str(node.props.get("placeholder") or "")
        text = value or placeholder
        if not text and not node.props.get("_focused"):
            return
        font = self._font(style)
        color = style.color or ("#71717A" if not value else "#FAFAFA")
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
        if src.lstrip().startswith("<svg"):
            image = _rasterSvgMarkup(src, scaled)
            if image is None:
                return None
            if tracker is not None:
                tracker.append(src)
            return image
        path = Path(src)
        if path.is_file() and path.suffix.lower() == ".svg":
            markup = path.read_text()
            image = _rasterSvgMarkup(markup, scaled)
            if image is None:
                return None
            if tracker is not None:
                tracker.append(markup)
            return image
        if path.is_file():
            data = path.read_bytes()
            image = skia.Image.MakeFromEncoded(skia.Data.MakeWithCopy(data))
            if image is None:
                return None
            if tracker is not None:
                tracker.append(None)
            return image
        return None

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

    def _roundedRect(self, ctx: Any, x: float, y: float, w: float, h: float, r: float) -> None:
        r = max(0.0, min(r, min(w, h) / 2))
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

    def _drawInsetShadowCairo(self, ctx: Any, frame: Frame, radius: float, shadow: Shadow) -> None:
        """Approximate an inset shadow with rings stroked inside the box."""
        red, green, blue, alpha = self._cairoColor(shadow.color)
        if alpha <= 0:
            return
        ctx.save()
        self._roundedRect(ctx, frame.x, frame.y, frame.width, frame.height, radius)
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
            )
            ctx.set_source_rgba(red, green, blue, alpha / steps)
            ctx.set_line_width(max(blur / steps, 1.0))
            ctx.stroke()
        ctx.restore()

    def _paintBackdropCairo(
        self, ctx: Any, frame: Frame, radius: float, filters: list[Filter]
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
        self._roundedRect(ctx, frame.x, frame.y, frame.width, frame.height, radius)
        ctx.clip()
        ctx.identity_matrix()
        ctx.translate(region.x, region.y)
        ctx.scale(width / smallWidth, height / smallHeight)
        ctx.set_source_surface(snapshot, 0, 0)
        pattern = ctx.get_source()
        pattern.set_filter(cairo.FILTER_BILINEAR)
        ctx.paint()
        ctx.restore()

    def _drawShadowCairo(self, ctx: Any, frame: Frame, radius: float, shadow: Shadow) -> None:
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
            )
            ctx.fill()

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
            for child in node.children:
                if isinstance(child, _Node):
                    self._drawNodeCairo(ctx, child)
            return
        opacity = 1.0 if style.opacity is None else float(style.opacity)
        if opacity <= 0:
            return
        rawRadius = style.borderRadius
        radius = float(rawRadius) if isinstance(rawRadius, (int, float)) else 0.0
        ctx.save()
        if transforms:
            centerX, centerY = _transformOrigin(style.transformOrigin, frame)
            ctx.translate(centerX, centerY)
            for transform in transforms:
                if transform.kind == "translate":
                    ctx.translate(transform.x, transform.y)
                elif transform.kind == "scale":
                    ctx.scale(transform.x, transform.y)
                elif transform.kind == "rotate":
                    ctx.rotate(math.radians(transform.x))
                elif transform.kind in ("skewX", "skewY"):
                    import cairo

                    if transform.kind == "skewX":
                        matrix = cairo.Matrix(1, 0, math.tan(math.radians(transform.x)), 1, 0, 0)
                    else:
                        matrix = cairo.Matrix(1, math.tan(math.radians(transform.x)), 0, 1, 0, 0)
                    ctx.transform(matrix)
            ctx.translate(-centerX, -centerY)
        backdrop = _parseFilters(style.backdropFilter)
        if backdrop:
            self._paintBackdropCairo(ctx, frame, radius, backdrop)
        filters = _parseFilters(style.filter)
        blur = next((entry.value for entry in filters if entry.kind == "blur"), 0.0)
        if filters:
            self._filterStack.append(filters)
        if opacity < 1.0:
            # CSS opacity is a group: draw the subtree opaque, composite once.
            ctx.push_group()
        if blur > 0:
            ctx.push_group()
        for shadow in _parseShadows(style.boxShadow):
            if not shadow.inset:
                self._drawShadowCairo(ctx, frame, radius, shadow)
        for entry in filters:
            if entry.kind == "drop-shadow" and entry.shadow is not None:
                self._drawShadowCairo(ctx, frame, radius, entry.shadow)
        clipX = style.overflowX if style.overflowX is not None else style.overflow
        clipY = style.overflowY if style.overflowY is not None else style.overflow
        clipValues = {"hidden", "scroll", "auto", "clip"}
        clipsX = clipX in clipValues
        clipsY = clipY in clipValues
        if clipsX and clipsY:
            self._roundedRect(ctx, frame.x, frame.y, frame.width, frame.height, radius)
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
        self._roundedRect(ctx, frame.x, frame.y, frame.width, frame.height, radius)
        if style.backgroundColor:
            r, g, b, a = self._cairoColor(style.backgroundColor, 1.0)
            ctx.set_source_rgba(r, g, b, a)
            ctx.fill_preserve()
        gradient = _parseGradient(style.backgroundImage)
        if gradient is not None:
            self._paintGradientCairo(ctx, frame, gradient)
        for shadow in _parseShadows(style.boxShadow):
            if shadow.inset:
                self._drawInsetShadowCairo(ctx, frame, radius, shadow)
        top, right, bottom, left = self._borderEdges(style)
        sides = ("Top", "Right", "Bottom", "Left")
        colors: list[str | None] = [
            getattr(style, f"border{side}Color") or style.borderColor for side in sides
        ]
        if any(colors) and max(top, right, bottom, left) > 0:
            r, g, b, a = self._cairoColor(colors[0], 1.0)
            ctx.set_source_rgba(r, g, b, a)
            if top == right == bottom == left and len(set(colors)) == 1:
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
                )
                ctx.stroke()
                ctx.restore()
            else:
                if radius > 0:
                    ctx.save()
                    self._roundedRect(ctx, frame.x, frame.y, frame.width, frame.height, radius)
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
                for (width, x1, y1, x2, y2), borderColor in zip(edges, colors, strict=True):
                    if width <= 0:
                        continue
                    if y1 == y2:
                        y1, width = self._snapLine(y1, width)
                        y2 = y1
                    else:
                        x1, width = self._snapLine(x1, width)
                        x2 = x1
                    r, g, b, a = self._cairoColor(borderColor, 1.0)
                    ctx.set_source_rgba(r, g, b, a)
                    ctx.set_line_width(width)
                    ctx.move_to(x1, y1)
                    ctx.line_to(x2, y2)
                    ctx.stroke()
                if radius > 0:
                    ctx.restore()
        ctx.new_path()

        outlineWidth, outlineColor, outlineOffset = _outlineParts(style)
        if outlineWidth > 0:
            red, green, blue, alpha = self._cairoColor(
                outlineColor or style.color or "#FAFAFA", 1.0
            )
            ctx.set_source_rgba(red, green, blue, alpha)
            outer = outlineWidth + outlineOffset
            ctx.rectangle(
                frame.x - outer,
                frame.y - outer,
                frame.width + 2 * outer,
                outlineWidth,
            )
            ctx.rectangle(
                frame.x - outer,
                frame.y + frame.height + outlineOffset,
                frame.width + 2 * outer,
                outlineWidth,
            )
            ctx.rectangle(
                frame.x - outer,
                frame.y - outlineOffset,
                outlineWidth,
                frame.height + 2 * outlineOffset,
            )
            ctx.rectangle(
                frame.x + frame.width + outlineOffset,
                frame.y - outlineOffset,
                outlineWidth,
                frame.height + 2 * outlineOffset,
            )
            ctx.fill()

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
        elif node.kind == "TextInput":
            self._drawTextInputCairo(ctx, node, style, frame, 1.0)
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
        if opacity < 1.0:
            ctx.pop_group_to_source()
            ctx.paint_with_alpha(opacity)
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
        import cairo

        size = _fontSize(style)
        weight = (
            cairo.FONT_WEIGHT_BOLD
            if str(style.fontWeight).lower() in {"bold", "700", "600", "semibold"}
            else cairo.FONT_WEIGHT_NORMAL
        )
        ctx.select_font_face(self._family(style), cairo.FONT_SLANT_NORMAL, weight)
        ctx.set_font_size(size)
        ctx.set_font_options(self._cairoFontOptions(cairo))
        rawLineHeight = style.lineHeight
        lineHeight = float(rawLineHeight) if isinstance(rawLineHeight, (int, float)) else size * 1.4
        r, g, b, a = self._cairoColor(style.color or "#FAFAFA", opacity)
        ctx.set_source_rgba(r, g, b, a)
        x, y0, maxWidth, _h = self._contentBox(style, frame)
        if plain:
            x, y0, maxWidth = frame.x, frame.y, frame.width
        ascent = ctx.font_extents()[0]
        x = self._snap(x)
        y = self._snap(y0 + ascent)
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
            lines = _textLines(text, maxWidth, lambda value: ctx.text_extents(value).width, style)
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
            lineWidth = ctx.text_extents(line).width + spacing * max(len(line) - 1, 0)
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
            if "underline" in decoration or "line-through" in decoration:
                ctx.set_line_width(1)
                if "underline" in decoration:
                    ctx.move_to(lineX, lineY + 2)
                    ctx.line_to(lineX + lineWidth, lineY + 2)
                if "line-through" in decoration:
                    middle = lineY - ascent / 2
                    ctx.move_to(lineX, middle)
                    ctx.line_to(lineX + lineWidth, middle)
                ctx.stroke()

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
        self._roundedRect(ctx, frame.x, frame.y, frame.width, frame.height, radius)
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
            if srcText.lstrip().startswith("<svg") or (
                Path(srcText).is_file() and Path(srcText).suffix.lower() == ".svg"
            ):
                import gi

                gi.require_version("Rsvg", "2.0")
                from gi.repository import Rsvg

                markup = (
                    srcText if srcText.lstrip().startswith("<svg") else Path(srcText).read_text()
                )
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
            path = Path(srcText)
            if path.is_file():
                source = cairo.ImageSurface.create_from_png(str(path))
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

    def _drawTextInputCairo(
        self, ctx: Any, node: _Node, style: Style, frame: Frame, opacity: float
    ) -> None:
        value = str(node.props.get("value") or "")
        placeholder = str(node.props.get("placeholder") or "")
        text = value or placeholder
        if not text and not node.props.get("_focused"):
            return
        import cairo

        size = _fontSize(style)
        ctx.select_font_face(self._family(style), cairo.FONT_SLANT_NORMAL, cairo.FONT_WEIGHT_NORMAL)
        ctx.set_font_size(size)
        ctx.set_font_options(self._cairoFontOptions(cairo))
        color = style.color or ("#71717A" if not value else "#FAFAFA")
        r, g, b, a = self._cairoColor(color, opacity)
        ctx.set_source_rgba(r, g, b, a)
        ascent, descent = ctx.font_extents()[:2]
        x = self._snap(frame.x + 2)
        y = self._snap(frame.y + frame.height / 2 + (ascent - descent) / 2)
        clips = _textInputClips(style)
        if clips:
            ctx.save()
            ctx.rectangle(frame.x, frame.y, frame.width, frame.height)
            ctx.clip()
        if text:
            ctx.move_to(x, y)
            ctx.show_text(text)
        if node.props.get("_focused") and node.props.get("_caret", True):
            index = int(node.props.get("_caretIndex", len(value)))
            prefix = value[: max(0, min(index, len(value)))]
            ext = ctx.text_extents(prefix) if prefix else (0, 0, 0, 0, 0, 0)
            caret_x = self._snap(x + (ext.x_advance if hasattr(ext, "x_advance") else ext[4]) + 1)
            ctx.set_line_width(1)
            ctx.move_to(caret_x, frame.y + 4)
            ctx.line_to(caret_x, frame.y + frame.height - 4)
            ctx.stroke()
        if clips:
            ctx.restore()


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


def _rasterSvgMarkup(markup: str, frame: Frame) -> Any:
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


_ANIMATABLE = ("backgroundColor", "color", "opacity", "borderRadius", "borderColor")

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


def _transitionProperties(style: Style) -> set[str] | None:
    """Properties opted into transitions, or ``None`` for all of them."""
    raw = style.transitionProperty
    if raw is None:
        return None
    names = {part.strip() for part in str(raw).split(",") if part.strip()}
    if not names or "all" in names:
        return None
    return {_TRANSITION_ALIASES.get(name, name) for name in names}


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
        )


@dataclass
class _CssAnimation:
    node: _Node
    key: tuple[object, ...]
    spec: AnimationSpec
    keyframes: Any
    start: float
    finished: bool = False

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
    match = re.fullmatch(r"\s*(inset|circle|ellipse|polygon)\((.*)\)\s*", value, re.S | re.I)
    if match is None:
        return None
    kind = match.group(1).lower()
    body = match.group(2).strip()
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
        if lower in _TIMING_KEYWORDS or lower.startswith(("cubic-bezier(", "steps(")):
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


def _easing(name: str, t: float) -> float:
    t = max(0.0, min(t, 1.0))
    if name == "linear":
        return t
    if name == "ease-in":
        return t * t
    if name == "ease-out":
        return 1 - (1 - t) ** 2
    if name == "ease-in-out":
        return t * t * (3 - 2 * t)
    return t * t * (3 - 2 * t)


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
        elif kind in ("rotate", "skewX", "skewY"):
            output.append(f"{kind}({_lerp(left.x, right.x, ratio):g}deg)")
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


def _interpolatedValue(start: str, end: str, ratio: float) -> str:
    if "(" in start and "(" in end:
        transformed = _interpolateTransform(start, end, ratio)
        if transformed is not None:
            return transformed
    first = re.fullmatch(r"\s*(-?[\d.]+)\s*([a-z%]*)\s*", start.lower())
    second = re.fullmatch(r"\s*(-?[\d.]+)\s*([a-z%]*)\s*", end.lower())
    if first and second and first.group(2) == second.group(2):
        value = float(first.group(1)) + (float(second.group(1)) - float(first.group(1))) * ratio
        return f"{value:g}{first.group(2)}"
    interpolated = _interpolate(start, end, ratio)
    if isinstance(interpolated, float):
        return f"{interpolated:g}"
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


_TRANSFORM_CALL = re.compile(r"([a-zA-Z]+)\(([^)]*)\)")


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


def _transformMatrix(
    transforms: list[Transform], centerX: float, centerY: float
) -> tuple[float, float, float, float, float, float]:
    matrix: tuple[float, float, float, float, float, float] = (1.0, 0.0, 0.0, 1.0, 0.0, 0.0)
    matrix = _multiply(matrix, (1.0, 0.0, 0.0, 1.0, centerX, centerY))
    for transform in transforms:
        if transform.kind == "translate":
            operation = (1.0, 0.0, 0.0, 1.0, transform.x, transform.y)
        elif transform.kind == "scale":
            operation = (transform.x, 0.0, 0.0, transform.y, 0.0, 0.0)
        elif transform.kind == "rotate":
            radians = math.radians(transform.x)
            cos = math.cos(radians)
            sin = math.sin(radians)
            operation = (cos, sin, -sin, cos, 0.0, 0.0)
        elif transform.kind == "skewX":
            operation = (1.0, 0.0, math.tan(math.radians(transform.x)), 1.0, 0.0, 0.0)
        else:
            operation = (1.0, math.tan(math.radians(transform.x)), 0.0, 1.0, 0.0, 0.0)
        matrix = _multiply(matrix, operation)
    return _multiply(matrix, (1.0, 0.0, 0.0, 1.0, -centerX, -centerY))


def _canAnimate(value: Any) -> bool:
    if isinstance(value, (int, float)) and not isinstance(value, bool):
        return True
    return _parseColor(value) is not None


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
    preserveNewlines = whiteSpace in ("pre", "pre-wrap", "pre-line", "break-spaces")
    preserveSpaces = whiteSpace in ("pre", "pre-wrap", "break-spaces")
    paragraphs = text.split("\n") if preserveNewlines else [text]
    wrap = whiteSpace not in ("nowrap", "pre") and maxWidth > 0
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
    return sorted(nodes, key=lambda child: styleOf(child).zIndex or 0)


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


def _outlineParts(style: Style) -> tuple[float, str | None, float]:
    """(width, color, offset) of an outline, from shorthand and longhands."""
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
    if isinstance(style.outline, str):
        for token in _splitTokens(style.outline):
            number = _lengthValue(token)
            if number is not None:
                width = number
            elif _parseCssColor(token) is not None:
                color = token
    return width, color, offset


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


def _hit(node: _Node, x: float, y: float) -> list[_Node]:
    """Hit-test in paint order (bottom to top); callers iterate reversed."""
    hits: list[_Node] = []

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
                matrix = _invert(_transformMatrix(transforms, centerX, centerY))
                pointX, pointY = _applyPoint(matrix, pointX, pointY)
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
                hits.append(item)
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


def _focusables(node: _Node) -> list[_Node]:
    """Nodes that can take focus, in paint order."""
    found: list[_Node] = []

    def walk(item: _Node) -> None:
        style = item.props.get("style")
        if isinstance(style, Style) and (style.display == "none" or style.visibility == "hidden"):
            return
        if item.kind == "TextInput" or callable(item.props.get("onPress")):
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
) -> None:
    """Render a Ruo tree with Skia and display it in an interactive GTK window."""
    import gi

    gi.require_version("Gtk", "4.0")
    gi.require_version("Gdk", "4.0")
    from gi.repository import Gdk, GLib, Gtk

    width, height = size
    backend = SkiaBackend(defaultTransition=0.12)
    state: dict[str, Any] = {
        "node": None,
        "root": None,
        "focused": None,
        "w": width,
        "h": height,
        "scroll": 0.0,
        "focusScope": None,
    }

    def mount() -> None:
        node = backend.createInstance("View", {"style": Style(width=state["w"], height=state["h"])})
        root = Root(backend, node, size=Size(state["w"], state["h"]))
        element = app() if callable(app) else app
        root.render(element)
        state["node"] = node
        state["root"] = root
        state["scroll"] = 0.0
        backend.setScroll(0.0)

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
            if not backend.hasAnimations():
                return
            backend.advanceAnimations()
            requestRedraw()
            nextFrame("anim", pumpAnimations)

        def dispatch(action: Any) -> None:
            """Run app callbacks as a single atomic commit."""
            root = state["root"]
            if root is None:
                action()
            else:
                with root.batch():
                    action()
            pumpAnimations()

        def maxScroll() -> float:
            root = state["root"]
            if root is None:
                return 0.0
            content = float(root.contentSize.height)
            return max(content - float(state["h"]), 0.0)

        def setScroll(y: float) -> None:
            value = min(max(y, 0.0), maxScroll())
            if value == state["scroll"]:
                return
            state["scroll"] = value
            backend.setScroll(value)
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
                setScroll(state["scroll"])
                requestRedraw()

        def focusNode(target: _Node | None) -> None:
            previous = state.get("focused")
            stopCaret()
            if isinstance(previous, _Node) and previous is not target:
                previous.props["_focused"] = False
                backend.invalidate(previous)
                if callable(previous.props.get("onFocus")):
                    previous.props["onFocus"](False)
            if isinstance(target, _Node):
                target.props["_focused"] = True
                target.props["_caretIndex"] = len(str(target.props.get("value", "")))
                backend.invalidate(target)
                if callable(target.props.get("onFocus")):
                    target.props["onFocus"](True)
                if target.kind == "TextInput":
                    startCaret(target)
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

        def onClick(_gesture: Any, _n: int, x: float, y: float) -> None:
            node = state["node"]
            if node is None:
                return
            hits = _hit(node, x, y + state["scroll"])
            # focus text input if clicked
            focused = None
            for item in reversed(hits):
                if item.kind == "TextInput":
                    focused = item
                    break
            focusNode(focused)
            for item in reversed(hits):
                handler = item.props.get("onPress")
                if callable(handler):
                    dispatch(handler)
                    requestRedraw()
                    return
            requestRedraw()

        def onKey(_controller: Any, keyval: int, _keycode: int, modifiers: int) -> bool:
            focused = state["focused"]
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
            if not isinstance(focused, _Node) or focused.kind != "TextInput":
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
            handler = focused.props.get("onChange")
            if not callable(handler):
                return False
            value = str(focused.props.get("value", ""))
            index = int(focused.props.get("_caretIndex", len(value)))
            focused.props["_caret"] = True
            caret["on"] = True

            operations = {
                Gdk.KEY_BackSpace: "backspace",
                Gdk.KEY_Delete: "delete",
                Gdk.KEY_Left: "left",
                Gdk.KEY_Right: "right",
                Gdk.KEY_Home: "home",
                Gdk.KEY_End: "end",
            }
            operation = operations.get(keyval)
            if operation is not None:
                newValue, newIndex = _editText(value, index, operation)
                focused.props["_caretIndex"] = newIndex
                if newValue != value:
                    dispatch(lambda: handler(newValue))
                backend.invalidate(focused)
                requestRedraw()
                return True
            if keyval in (Gdk.KEY_Return, Gdk.KEY_KP_Enter):
                submit = focused.props.get("onSubmit")
                if callable(submit):
                    dispatch(submit)
                    requestRedraw()
                    return True
                return False
            if keyval in (Gdk.KEY_Escape, Gdk.KEY_Tab):
                if keyval == Gdk.KEY_Escape:
                    state["deadMark"] = ""
                return False
            # Shortcuts (copy, paste, select all) are not implemented: never
            # turn Ctrl/Alt combinations into typed characters.
            if modifiers & (Gdk.ModifierType.CONTROL_MASK | Gdk.ModifierType.ALT_MASK):
                return False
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
            uni = Gdk.keyval_to_unicode(keyval)
            if uni and uni >= 32:
                char = _composeDead(str(state.get("deadMark") or ""), chr(uni))
                state["deadMark"] = ""
                newValue, newIndex = _editText(value, index, "insert", char)
                focused.props["_caretIndex"] = newIndex
                dispatch(lambda: handler(newValue))
                requestRedraw()
                return True
            return False

        def updateHoverAt(x: float, y: float) -> None:
            node = state["node"]
            if node is None:
                return
            target = None
            pointer = "default"
            for item in reversed(_hit(node, x, y + state["scroll"])):
                if item.kind == "TextInput":
                    target, pointer = item, "text"
                    break
                if callable(item.props.get("onPress")) or item.kind == "Button":
                    target, pointer = item, "pointer"
                    break
            with contextlib.suppress(Exception):
                picture.set_cursor_from_name(pointer)
            hovered = state.get("hovered")
            if target is hovered:
                return

            def updateHover() -> None:
                if isinstance(hovered, _Node) and callable(hovered.props.get("onHover")):
                    hovered.props["onHover"](False)
                state["hovered"] = target
                if isinstance(target, _Node) and callable(target.props.get("onHover")):
                    target.props["onHover"](True)

            dispatch(updateHover)
            requestRedraw()

        def onMotion(_controller: Any, x: float, y: float) -> None:
            state["pointer"] = (x, y)
            updateHoverAt(x, y)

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
                for item in reversed(_hit(node, pointer[0], pointer[1] + state["scroll"])):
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
                        scheduleSnap(item)
                        updateHoverAt(*pointer)
                        requestRedraw()
                        return True
            setScroll(state["scroll"] + deltaY)
            return True

        click = Gtk.GestureClick()
        click.connect("pressed", onClick)
        picture.add_controller(click)

        key = Gtk.EventControllerKey()
        key.connect("key-pressed", onKey)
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
