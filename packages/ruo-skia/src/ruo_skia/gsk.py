"""GPU painting for Ruo trees with GtkSnapshot (GTK4 render nodes).

Unlike the bitmap renderer, this path hands every box, border and text run to
GTK's scene graph, so painting is composited on the GPU by the same engine that
renders HTML-like CSS widgets, and text is shaped by Pango.
"""

from __future__ import annotations

import contextlib
import math
import os
import queue
import re
import sys
import time
from collections.abc import Callable, Iterator, Mapping
from pathlib import Path
from typing import Any, cast

from ruo import Element, Root, Style, StyleSheet, View, mergeStyles
from ruo.devices import Device, androidDevices, iosDevices, launchHint, launchTarget
from ruo.devkeys import installKeyCommands as _installKeyCommands
from ruo.events import (
    ClipboardEvent,
    CompositionEvent,
    DragEvent,
    FocusEvent,
    GestureEvent,
    InputEvent,
    KeyboardEvent,
    MouseEvent,
    PointerCapture,
    PointerEvent,
    ScrollEvent,
    TouchEvent,
    TouchPoint,
    WheelEvent,
    hoverEvents,
)
from ruo.gestures import GestureDetector
from ruo.inspector import DevBar, DevTools, ErrorOverlay, Reloading
from ruo.layout import Frame, Size
from ruo.net import localAddress as _lanAddress
from ruo.pairing import PairingStore
from ruo.qr import terminalQr
from ruo.source import readSourceBytes
from ruo.term import printError
from ruo_skia import (
    _cairoTransformTuple,
    _contentExtent,
    _cornerRadii,
    _cursorFor,
    _dispatchKey,
    _dragHandler,
    _filterMatrix,
    _fontSize,
    _hit,
    _hitPoints,
    _insetValue,
    _isSvgSource,
    _keyName,
    _lengthValue,
    _objectFitRect,
    _objectPosition,
    _outlineParts,
    _parseBorderImage,
    _parseFilters,
    _parseGradient,
    _parseMaskLayers,
    _parseTransforms,
    _readSourceText,
    _resolveCurrentColor,
    _resolveTransforms,
    _scrollbar,
    _scrollbarColors,
    _scrollbarRadius,
    _scrollbarThickness,
    _stickyOffset,
    _svgIntrinsicSize,
    _textInputClips,
    _textSelectable,
    _transformMatrix,
    _transformOrigin,
    _underlineOffset,
    _zIndex,
)

__all__ = ["run"]


def _rgba(value: str | None, opacity: float = 1.0) -> Any:
    from gi.repository import Gdk

    from ruo_skia import _parseCssColor

    color = Gdk.RGBA()
    parsed = _parseCssColor(value or "")
    alpha = max(0.0, min(1.0, opacity))
    if parsed is None:
        color.red = color.green = color.blue = 0.0
        color.alpha = alpha
        return color
    color.red, color.green, color.blue, colorAlpha = parsed
    color.alpha = colorAlpha * alpha
    return color


def _px(value: Any) -> float:
    return float(value) if isinstance(value, (int, float)) else 0.0


def _isLight(background: str | None) -> bool:
    """Whether a CSS background color is light (perceived luminance)."""
    from ruo_skia import _parseCssColor

    parsed = _parseCssColor(background or "")
    if parsed is None:
        return False
    red, green, blue, _alpha = parsed
    return 0.2126 * red + 0.7152 * green + 0.0722 * blue > 0.5


def _defaultTextColor(background: str | None) -> str:
    """Readable text color on *background*: dark text on a light surface."""
    return "#09090B" if _isLight(background) else "#FAFAFA"


_GSK_BLEND_MODES = {
    "multiply": "MULTIPLY",
    "screen": "SCREEN",
    "overlay": "OVERLAY",
    "darken": "DARKEN",
    "lighten": "LIGHTEN",
    "color-dodge": "COLOR_DODGE",
    "color-burn": "COLOR_BURN",
    "hard-light": "HARD_LIGHT",
    "soft-light": "SOFT_LIGHT",
    "difference": "DIFFERENCE",
    "exclusion": "EXCLUSION",
    "hue": "HUE",
    "saturation": "SATURATION",
    "color": "COLOR",
    "luminosity": "LUMINOSITY",
}


def _gskBlendMode(name: Any) -> Any:
    """Gsk.BlendMode for a CSS ``mix-blend-mode`` keyword, or ``None``."""
    if not isinstance(name, str):
        return None
    attribute = _GSK_BLEND_MODES.get(name.strip().lower())
    if attribute is None:
        return None
    from gi.repository import Gsk

    return getattr(Gsk.BlendMode, attribute, None)


def _rounded(rect: Any, radii: tuple[float, float, float, float]) -> Any:
    """Gsk.RoundedRect with per-corner radii."""
    import gi

    gi.require_version("Graphene", "1.0")
    from gi.repository import Graphene, Gsk

    rounded = Gsk.RoundedRect()
    topLeft, topRight, bottomRight, bottomLeft = radii
    if topLeft == topRight == bottomRight == bottomLeft:
        rounded.init_from_rect(rect, topLeft)
    else:
        rounded.init(
            rect,
            Graphene.Size().init(topLeft, topLeft),
            Graphene.Size().init(topRight, topRight),
            Graphene.Size().init(bottomRight, bottomRight),
            Graphene.Size().init(bottomLeft, bottomLeft),
        )
    return rounded


def _pangoWrapMode(style: Style) -> Any:
    """Pango wrapping mode for Ruo's CSS-like word wrapping properties."""
    from gi.repository import Pango

    wordBreak = (style.wordBreak or "normal").strip().lower()
    overflowWrap = (style.overflowWrap or "normal").strip().lower()
    if wordBreak == "break-all":
        return Pango.WrapMode.CHAR
    if wordBreak == "keep-all":
        return Pango.WrapMode.WORD
    if overflowWrap in ("break-word", "anywhere") or wordBreak == "break-word":
        return Pango.WrapMode.WORD_CHAR
    return Pango.WrapMode.WORD


def _pangoWraps(style: Style) -> bool:
    """Whether CSS ``white-space`` lets the text wrap."""
    return (style.whiteSpace or "normal").strip().lower() not in ("nowrap", "pre")


def _pangoDescription(style: Style) -> Any:
    """The Pango font description matching *style*."""
    from gi.repository import Pango

    desc = Pango.FontDescription()
    desc.set_family(style.fontFamily or "Adwaita Sans")
    desc.set_absolute_size(_fontSize(style) * Pango.SCALE)
    weight = str(style.fontWeight).lower()
    if weight in {"bold", "700"}:
        desc.set_weight(Pango.Weight.BOLD)
    elif weight in {"semibold", "600"}:
        desc.set_weight(Pango.Weight.SEMIBOLD)
    elif weight in {"medium", "500"}:
        desc.set_weight(Pango.Weight.MEDIUM)
    elif weight in {"light", "300"}:
        desc.set_weight(Pango.Weight.LIGHT)
    elif weight == "100":
        desc.set_weight(Pango.Weight.THIN)
    else:
        desc.set_weight(Pango.Weight.NORMAL)
    fontStyle = str(style.fontStyle or "normal").strip().lower()
    if fontStyle == "italic":
        desc.set_style(Pango.Style.ITALIC)
    elif fontStyle.startswith("oblique"):
        desc.set_style(Pango.Style.OBLIQUE)
    else:
        desc.set_style(Pango.Style.NORMAL)
    stretch = str(style.fontStretch or "normal").strip().lower()
    stretchValues = {
        "ultra-condensed": Pango.Stretch.ULTRA_CONDENSED,
        "extra-condensed": Pango.Stretch.EXTRA_CONDENSED,
        "condensed": Pango.Stretch.CONDENSED,
        "semi-condensed": Pango.Stretch.SEMI_CONDENSED,
        "normal": Pango.Stretch.NORMAL,
        "semi-expanded": Pango.Stretch.SEMI_EXPANDED,
        "expanded": Pango.Stretch.EXPANDED,
        "extra-expanded": Pango.Stretch.EXTRA_EXPANDED,
        "ultra-expanded": Pango.Stretch.ULTRA_EXPANDED,
    }
    if stretch in stretchValues:
        desc.set_stretch(stretchValues[stretch])
    variant = str(style.fontVariant or "").strip().lower()
    if (
        "small-caps" in variant
        or "all-small-caps" in variant
        or "petite-caps" in variant
        or "unicase" in variant
    ):
        desc.set_variant(Pango.Variant.SMALL_CAPS)
    elif "titling-caps" in variant:
        desc.set_variant(Pango.Variant.TITLE_CAPS)
    else:
        desc.set_variant(Pango.Variant.NORMAL)
    return desc


def _pangoAlignment(style: Style) -> Any:
    """Pango alignment for CSS ``text-align``."""
    from gi.repository import Pango

    align = (style.textAlign or "start").strip().lower()
    if align == "center":
        return Pango.Alignment.CENTER
    if align in ("right", "end"):
        return Pango.Alignment.RIGHT
    return Pango.Alignment.LEFT


def _lineHeight(style: Style) -> float:
    raw = style.lineHeight
    return float(raw) if isinstance(raw, (int, float)) else _fontSize(style) * 1.4


def _halfLeading(layout: Any, style: Style) -> float:
    """Space above the glyphs when the CSS line box exceeds Pango's.

    CSS distributes the difference between ``line-height`` and the font's
    natural height as half-leading above and below the text; without it the
    glyphs sit at the top of their box and look off-center next to an icon.
    """
    lineBox = layout.get_line_count() * _lineHeight(style)
    return float(lineBox - layout.get_pixel_size()[1]) / 2


def _pangoMeasurer(widget: Any) -> Callable[[str, Style, float], Size]:
    """A measurer backed by Pango, the engine the GSK path paints with.

    Layout otherwise measures with Skia, whose metrics differ from Pango's by
    a few percent; boxes sized from one engine then wrap differently in the
    other, splitting words at hyphens with visible space left on the line.
    """
    from gi.repository import Pango

    def measure(text: str, style: Style, maxWidth: float) -> Size:
        layout = widget.create_pango_layout(text)
        layout.set_font_description(_pangoDescription(style))
        if maxWidth > 0 and _pangoWraps(style):
            layout.set_width(math.ceil(maxWidth * Pango.SCALE))
        layout.set_wrap(_pangoWrapMode(style))
        width = 0.0
        for index in range(layout.get_line_count()):
            _ink, logical = layout.get_line(index).get_pixel_extents()
            width = max(width, float(logical.width))
        return Size(width, max(layout.get_line_count(), 1) * _lineHeight(style))

    return measure


def _gskGradientBands(
    gradient: Any, frame: Frame, count: int = 32
) -> list[tuple[tuple[float, float, float, float], Frame]]:
    """Approximate a gradient with axis-aligned color bands.

    A diagonal gradient falls back to a single band of its middle color: Gtk
    snapshots only append rectangles, so bands are the only portable approx.
    """
    from ruo_skia import _gradientColorAt

    stops = gradient.stops
    if len(stops) < 2:
        return []
    angle = gradient.angle % 360
    if angle not in (0.0, 90.0, 180.0, 270.0):
        return [(_gradientColorAt(stops, 0.5), frame)]
    horizontal = angle in (90.0, 270.0)
    reverse = angle in (0.0, 270.0)
    length = frame.width if horizontal else frame.height
    step = length / count
    bands = []
    for index in range(count):
        position = (index + 0.5) / count
        if reverse:
            position = 1 - position
        color = _gradientColorAt(stops, position)
        start = frame.x if horizontal else frame.y
        offset = length - (index + 1) * step if reverse else index * step
        if horizontal:
            band = Frame(start + offset, frame.y, step + 0.5, frame.height)
        else:
            band = Frame(frame.x, start + offset, frame.width, step + 0.5)
        bands.append((color, band))
    return bands


def _gskShadows(value: Any) -> list[tuple[float, float, float, str]]:
    """(offsetX, offsetY, blur radius, color) for outer shadows."""
    from ruo_skia import _parseShadows

    return [
        (shadow.offsetX, shadow.offsetY, max(shadow.blur / 2, 0.0), shadow.color)
        for shadow in _parseShadows(value)
        if not shadow.inset
    ]


def _gskMatrix(affine: tuple[float, float, float, float, float, float]) -> list[float]:
    """Row-major Graphene.Matrix floats from a (a, b, c, d, e, f) affine."""
    a, b, c, d, e, f = affine
    return [
        a,
        b,
        0.0,
        0.0,
        c,
        d,
        0.0,
        0.0,
        0.0,
        0.0,
        1.0,
        0.0,
        e,
        f,
        0.0,
        1.0,
    ]


def _gskColorMatrix(matrix: tuple[float, ...]) -> tuple[list[float], list[float]]:
    """(4x4 row-major matrix, rgba offset) from a 4x5 color matrix."""
    rows = [[matrix[row * 5 + column] for column in range(4)] for row in range(4)]
    offset = [matrix[row * 5 + 4] for row in range(4)]
    return [value for row in rows for value in row], offset


def _rgbaColor(color: tuple[float, float, float, float]) -> Any:
    from gi.repository import Gdk

    rgba = Gdk.RGBA()
    rgba.red, rgba.green, rgba.blue, rgba.alpha = color
    return rgba


def _side(style: Style, prefix: str, side: str, axis: str) -> float:
    value = getattr(style, f"{prefix}{side}")
    if value is None:
        value = getattr(style, f"{prefix}{axis}", None)
    if value is None:
        value = getattr(style, prefix, None)
    return _px(value)


def _borderLength(value: Any) -> float | None:
    if value is None or isinstance(value, bool):
        return None
    if isinstance(value, (int, float)):
        return max(float(value), 0.0)
    if isinstance(value, str):
        text = value.strip().lower()
        try:
            if text.endswith("px"):
                return max(float(text[:-2]), 0.0)
            if text.endswith("rem"):
                return max(float(text[:-3]) * 16, 0.0)
            if text.endswith("em"):
                return max(float(text[:-2]) * 16, 0.0)
            return max(float(text), 0.0)
        except ValueError:
            return None
    return None


def _borderEdges(style: Style) -> tuple[float, float, float, float]:
    uniform = _borderLength(style.borderWidth) or 0.0

    def edge(value: Any) -> float:
        if value is None:
            return uniform
        length = _borderLength(value)
        return 0.0 if length is None else length

    return (
        edge(style.borderTopWidth),
        edge(style.borderRightWidth),
        edge(style.borderBottomWidth),
        edge(style.borderLeftWidth),
    )


class Painter:
    """Paints a Ruo ``_Node`` tree into a ``Gtk.Snapshot``."""

    def __init__(
        self,
        widget: Any,
        scrollY: float = 0.0,
        scrollX: float = 0.0,
        background: str | None = None,
    ) -> None:
        self.widget = widget
        self.scale = float(widget.get_scale_factor() or 1)
        self.scrollX = scrollX
        self.scrollY = scrollY
        self.paintScroll: tuple[float, float] = (scrollX, scrollY)
        # Backgrounds painted by the ancestors (the window's own first), for
        # the default text color.
        self.backgrounds: list[str] = [background] if background is not None else []
        self.hoveredNode: Any = None
        self.pressedNode: Any = None
        self.focusedNode: Any = None

    def _drawMaskGsk(self, snapshot: Any, style: Style, frame: Frame, layers: list[str]) -> None:
        """Draw mask layers as white content inside a ``push_mask`` node."""
        from gi.repository import Gdk

        backend = getattr(self.widget, "backend", None)
        renderer = getattr(backend, "renderMaskPng", None)
        if callable(renderer):
            png = renderer(style, frame, layers)
            if png is not None:
                with contextlib.suppress(Exception):
                    from gi.repository import GLib

                    texture = Gdk.Texture.new_from_bytes(GLib.Bytes.new(png))
                    snapshot.append_texture(
                        texture, self._rect(frame.x, frame.y, frame.width, frame.height)
                    )
                    return
        for layer in layers:
            gradient = _parseGradient(layer)
            if gradient is not None:
                for color, band in _gskGradientBands(gradient, frame):
                    snapshot.append_color(
                        _rgbaColor(color),
                        self._rect(band.x, band.y, band.width, band.height),
                    )
                continue
            match = re.search(r"url\(\s*['\"]?([^'\")]+)['\"]?\s*\)", layer, re.IGNORECASE)
            if match is None:
                continue
            path = Path(match.group(1))
            if not path.is_file():
                continue
            with contextlib.suppress(Exception):
                texture = Gdk.Texture.new_from_filename(str(path))
                snapshot.append_texture(
                    texture, self._rect(frame.x, frame.y, frame.width, frame.height)
                )

    def _bar(self, snapshot: Any, bar: Any, style: Style | None = None) -> None:
        scrollbarStyle = style or Style()
        thumbColor, trackColor, thumbAlpha, trackAlpha = _scrollbarColors(scrollbarStyle)
        customRadius = _scrollbarRadius(scrollbarStyle)
        for frame, color, alpha in (
            (bar.track, trackColor, trackAlpha),
            (bar.thumb, thumbColor, thumbAlpha),
        ):
            rect = self._rect(frame.x, frame.y, frame.width, frame.height)
            renderedColor = _rgba(color, alpha)
            if customRadius is None or customRadius <= 0:
                snapshot.append_color(renderedColor, rect)
                continue
            from gi.repository import Gsk

            rounded = Gsk.RoundedRect()
            radius = min(customRadius, min(frame.width, frame.height) / 2)
            rounded.init_from_rect(rect, radius)
            snapshot.push_rounded_clip(rounded)
            snapshot.append_color(renderedColor, rect)
            snapshot.pop()

    def _scrollbar(self, snapshot: Any, node: Any) -> None:
        style = self._style(node)
        clipX = style.overflowX if style.overflowX is not None else style.overflow
        clipY = style.overflowY if style.overflowY is not None else style.overflow
        if clipX not in {"scroll", "auto"} and clipY not in {"scroll", "auto"}:
            return
        frame = node.frame
        content = _contentExtent(node)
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
                self._bar(snapshot, bar, style)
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
                self._bar(snapshot, bar, style)

    def _scrollPort(self, node: Any) -> Frame:
        """The nearest scrollable ancestor box, or the widget viewport."""
        item = getattr(node, "parent", None)
        values = {"hidden", "scroll", "auto", "clip"}
        while item is not None:
            style = self._style(item)
            clipX = style.overflowX if style.overflowX is not None else style.overflow
            clipY = style.overflowY if style.overflowY is not None else style.overflow
            if clipX in values or clipY in values:
                frame: Frame = item.frame
                return frame
            item = getattr(item, "parent", None)
        return Frame(0, 0, self.widget.get_width(), self.widget.get_height())

    # -- helpers ------------------------------------------------------------

    def _snap(self, value: float) -> float:
        return round(value * self.scale) / self.scale

    def _snapLine(self, value: float, width: float) -> tuple[float, float]:
        widthDev = max(round(width * self.scale), 1)
        centerDev = float(round(value * self.scale))
        if widthDev % 2 == 1:
            centerDev += 0.5
        return centerDev / self.scale, widthDev / self.scale

    def _rect(self, x: float, y: float, w: float, h: float) -> Any:
        from gi.repository import Graphene

        return Graphene.Rect().init(self._snap(x), self._snap(y), max(w, 0.0), max(h, 0.0))

    def _style(self, node: Any) -> Style:
        style = node.props.get("style")
        style = style if isinstance(style, Style) else Style()
        widget = getattr(self, "widget", None)
        for active, styleName in (
            (node is getattr(widget, "_ruoHoveredNode", None), "_whileHoverStyle"),
            (node is getattr(widget, "_ruoPressedNode", None), "_whileTapStyle"),
            (node is getattr(widget, "_ruoFocusedNode", None), "_whileFocusStyle"),
        ):
            if active:
                interaction = node.props.get(styleName)
                if isinstance(interaction, Style):
                    style = mergeStyles(style, interaction)
        return _resolveCurrentColor(style)

    # -- painting -----------------------------------------------------------

    def paint(self, snapshot: Any, node: Any) -> None:
        if node.kind == "#text":
            return
        style = self._style(node)
        if style.display == "none" or style.visibility == "hidden":
            return
        frame = node.frame
        opacity = 1.0 if style.opacity is None else float(style.opacity)
        hasBox = frame.width > 0 and frame.height > 0 and opacity > 0

        pushed: list[str] = []
        if style.backgroundColor:
            self.backgrounds.append(style.backgroundColor)
            pushed.append("background")
        previousScroll = self.paintScroll
        if hasBox:
            rect = self._rect(frame.x, frame.y, frame.width, frame.height)
            radius = _px(style.borderRadius)
            isolate = str(style.isolation or "").strip().lower() == "isolate"
            if isolate and hasattr(snapshot, "push_isolation"):
                from gi.repository import Gsk

                snapshot.push_isolation(Gsk.Isolation.BACKGROUND)
                pushed.append("isolation")
            blendMode = _gskBlendMode(style.mixBlendMode)
            if blendMode is not None and hasattr(snapshot, "push_blend"):
                snapshot.push_blend(blendMode)
                pushed.append("blend")
            maskLayers = _parseMaskLayers(style.maskImage)
            if maskLayers:
                from gi.repository import Gsk

                mode = (
                    Gsk.MaskMode.LUMINANCE
                    if "luminance" in str(style.maskMode or "").lower()
                    else Gsk.MaskMode.ALPHA
                )
                snapshot.push_mask(mode)
                self._drawMaskGsk(snapshot, style, frame, maskLayers)
                snapshot.pop()
                pushed.append("mask")
            if opacity < 1.0 and hasattr(snapshot, "push_opacity"):
                snapshot.push_opacity(opacity)
                pushed.append("opacity")
            clipX = style.overflowX if style.overflowX is not None else style.overflow
            clipY = style.overflowY if style.overflowY is not None else style.overflow
            clipValues = {"hidden", "scroll", "auto", "clip"}
            clipsX = clipX in clipValues
            clipsY = clipY in clipValues
            roundedClip = False
            if clipsX and clipsY:
                radii = _cornerRadii(style)
                if max(radii) > 0:
                    snapshot.push_rounded_clip(_rounded(rect, radii))
                    roundedClip = True
                else:
                    snapshot.push_clip(rect)
                pushed.append("clip")
            elif clipsX or clipsY:
                band = self._rect(
                    frame.x if clipsX else -1e9,
                    frame.y if clipsY else -1e9,
                    frame.width if clipsX else 2e9,
                    frame.height if clipsY else 2e9,
                )
                snapshot.push_clip(band)
                pushed.append("clip")

            if style.position == "sticky":
                stickyX, stickyY = _stickyOffset(
                    frame,
                    node.parent.frame if getattr(node, "parent", None) is not None else frame,
                    self.paintScroll[0],
                    self.paintScroll[1],
                    top=_insetValue(style.top),
                    right=_insetValue(style.right),
                    bottom=_insetValue(style.bottom),
                    left=_insetValue(style.left),
                    viewport=self._scrollPort(node),
                )
                if stickyX or stickyY:
                    from gi.repository import Graphene

                    snapshot.save()
                    pushed.append("save")
                    snapshot.translate(Graphene.Point().init(stickyX, stickyY))
            if node.scrollX or node.scrollY:
                from gi.repository import Graphene

                snapshot.save()
                pushed.append("save")
                snapshot.translate(Graphene.Point().init(-node.scrollX, -node.scrollY))
                self.paintScroll = (
                    self.paintScroll[0] + node.scrollX,
                    self.paintScroll[1] + node.scrollY,
                )

            filterMatrix = _filterMatrix(_parseFilters(style.filter))
            if filterMatrix is not None and hasattr(snapshot, "push_color_matrix"):
                try:
                    from gi.repository import Graphene

                    flat, offset = _gskColorMatrix(filterMatrix)
                    snapshot.push_color_matrix(
                        Graphene.Matrix().init_from_float(flat),
                        Graphene.Vec4().init(*offset),
                    )
                    pushed.append("color-matrix")
                except Exception:
                    pass

            shadows = _gskShadows(style.boxShadow)
            if shadows and hasattr(snapshot, "push_shadow"):
                pushedShadow = False
                try:
                    from gi.repository import Graphene, Gsk

                    boxes = []
                    for offsetX, offsetY, radius, colorText in shadows:
                        shadow = Gsk.Shadow()
                        shadow.offset = Graphene.Point().init(offsetX, offsetY)
                        shadow.color = _rgba(colorText)
                        shadow.radius = radius
                        boxes.append(shadow)
                    try:
                        snapshot.push_shadow(boxes)
                    except TypeError:
                        snapshot.push_shadow(boxes[0], len(boxes))
                    pushedShadow = True
                    snapshot.append_color(_rgba("#FFFFFF"), rect)
                except Exception:
                    pass
                finally:
                    if pushedShadow:
                        snapshot.pop()

            roundedBackground = False
            backgroundRadii = _cornerRadii(style)
            if (
                max(backgroundRadii) > 0
                and not roundedClip
                and (style.backgroundColor or style.backgroundImage)
            ):
                snapshot.push_rounded_clip(_rounded(rect, backgroundRadii))
                roundedBackground = True
            if style.backgroundColor:
                snapshot.append_color(_rgba(style.backgroundColor), rect)

            gradient = _parseGradient(style.backgroundImage)
            if gradient is not None:
                for color, band in _gskGradientBands(gradient, frame):
                    snapshot.append_color(
                        _rgbaColor(color),
                        self._rect(band.x, band.y, band.width, band.height),
                    )
            if roundedBackground:
                snapshot.pop()

            blur = next(
                (entry.value for entry in _parseFilters(style.filter) if entry.kind == "blur"),
                0.0,
            )
            if blur > 0 and hasattr(snapshot, "push_blur"):
                snapshot.push_blur(blur)
                pushed.append("blur")

            transforms = _parseTransforms(style.transform)
            if transforms:
                resolved = _resolveTransforms(transforms, frame)
                originX, originY = _transformOrigin(style.transformOrigin, frame)
                affine = _cairoTransformTuple(style, frame) or _transformMatrix(
                    resolved, originX, originY
                )
                applied = False
                if hasattr(snapshot, "save") and hasattr(snapshot, "transform"):
                    from gi.repository import Gsk

                    gskTransform = Gsk.Transform.new().matrix_2d(
                        affine[0], affine[1], affine[2], affine[3], affine[4], affine[5]
                    )
                    if gskTransform is not None:
                        snapshot.save()
                        pushed.append("save")
                        snapshot.transform(gskTransform)
                        applied = True
                if not applied:
                    offsetX = sum(t.x for t in resolved if t.kind == "translate")
                    offsetY = sum(t.y for t in resolved if t.kind == "translate")
                    if (offsetX or offsetY) and hasattr(snapshot, "save"):
                        from gi.repository import Graphene

                        snapshot.save()
                        pushed.append("save")
                        snapshot.translate(Graphene.Point().init(offsetX, offsetY))

            self._borders(snapshot, style, frame)

            outlineWidth, outlineColor, outlineOffset, outlineStyle = _outlineParts(style)
            if outlineWidth > 0 and outlineStyle not in {"none", "hidden"}:
                self._outline(
                    snapshot, frame, style, outlineWidth, outlineColor, outlineOffset, outlineStyle
                )
            elif bool(node.props.get("_focused")) and bool(node.props.get("_focusVisible")):
                # Default focus ring for keyboard focus; an explicit outline
                # (above) replaces it, which is how it gets customized.
                self._focusRing(snapshot, frame, style)

            if node.kind == "Text":
                self._text(snapshot, node, style, frame)
            elif node.kind == "Input":
                self._textInput(snapshot, node, style, frame)
            elif node.kind == "Image":
                self._image(snapshot, node, frame)

        children = sorted(
            (child for child in node.children if hasattr(child, "kind")),
            key=lambda child: (
                bool(child.props.get("_topLayer")),
                self._style(child).zIndex or 0,
            ),
        )
        for child in children:
            if getattr(child, "kind", "") == "#text":
                # Raw text is mounted inside text-capable hosts only. ``Text``
                # paints its joined children on the host frame instead.
                if node.kind != "Text" and child.frame is not None:
                    self._text(snapshot, child, style, child.frame, plain=True)
                continue
            self.paint(snapshot, child)
            self._scrollbar(snapshot, child)

        for tag in reversed(pushed):
            if tag == "background":
                self.backgrounds.pop()
            elif tag == "save":
                snapshot.restore()
            else:
                snapshot.pop()
        self.paintScroll = previousScroll

    def _outline(
        self,
        snapshot: Any,
        frame: Frame,
        style: Style,
        width: float,
        color: str | None,
        offset: float,
        lineStyle: str,
    ) -> None:
        """Paint a rounded outline, dashed/dotted/double when supported."""
        from gi.repository import Gsk

        rgba = _rgba(color or style.color or "#FAFAFA")
        corners = _cornerRadii(style)
        strokes = (
            ((width / 3, width / 6), (width / 3, width * 5 / 6))
            if lineStyle == "double" and width >= 3
            else ((width, width / 2),)
        )
        if lineStyle in {"dashed", "dotted", "double"} and hasattr(snapshot, "append_stroke"):
            for strokeWidth, center in strokes:
                outer = center + offset
                rounded = _rounded(
                    self._rect(
                        frame.x - outer,
                        frame.y - outer,
                        frame.width + 2 * outer,
                        frame.height + 2 * outer,
                    ),
                    (
                        corners[0] + outer,
                        corners[1] + outer,
                        corners[2] + outer,
                        corners[3] + outer,
                    ),
                )
                builder = Gsk.PathBuilder.new()
                builder.add_rounded_rect(rounded)
                stroke = Gsk.Stroke.new(strokeWidth)
                if lineStyle == "dashed":
                    stroke.set_dash([strokeWidth * 3, strokeWidth * 2])
                elif lineStyle == "dotted":
                    stroke.set_dash([strokeWidth, strokeWidth])
                snapshot.append_stroke(builder.to_path(), stroke, rgba)
            return
        if not hasattr(snapshot, "append_border"):
            return
        rounded = _rounded(
            self._rect(
                frame.x - offset,
                frame.y - offset,
                frame.width + 2 * offset,
                frame.height + 2 * offset,
            ),
            (
                corners[0] + offset,
                corners[1] + offset,
                corners[2] + offset,
                corners[3] + offset,
            ),
        )
        snapshot.append_border(rounded, [width] * 4, [rgba] * 4)

    def _focusRing(self, snapshot: Any, frame: Frame, style: Style) -> None:
        """Default 2px accent ring, offset 2px, following the border radius."""
        from gi.repository import Gsk

        width = 2.0
        offset = _px(style.outlineOffset) if style.outlineOffset is not None else 2.0
        color = _rgba(style.outlineColor or "#7C5CFF")
        outline = Gsk.RoundedRect()
        outline.init_from_rect(
            self._rect(
                frame.x - offset,
                frame.y - offset,
                frame.width + 2 * offset,
                frame.height + 2 * offset,
            ),
            _px(style.borderRadius) + offset,
        )
        snapshot.append_border(outline, [width] * 4, [color] * 4)

    def _appendBorderSides(
        self,
        snapshot: Any,
        frame: Frame,
        widths: tuple[float, float, float, float],
        colors: list[str | None],
        styles: list[str],
    ) -> None:
        """Paint per-side border styles (solid, dashed, dotted, double, none)."""
        top, right, bottom, left = widths
        edges = (
            (top, frame.x, frame.y, frame.width, top, True),
            (right, frame.x + frame.width - right, frame.y, right, frame.height, False),
            (bottom, frame.x, frame.y + frame.height - bottom, frame.width, bottom, True),
            (left, frame.x, frame.y, left, frame.height, False),
        )
        for (width, x, y, spanX, spanY, horizontal), color, borderStyle in zip(
            edges, colors, styles, strict=True
        ):
            if width <= 0 or color is None or borderStyle in ("none", "hidden"):
                continue
            rgba = _rgba(color)
            if borderStyle == "double":
                for offset in (0.0, width * 2 / 3):
                    if horizontal:
                        snapshot.append_color(
                            rgba, self._rect(x, y + offset, spanX, max(width / 3, 1.0))
                        )
                    else:
                        snapshot.append_color(
                            rgba, self._rect(x + offset, y, max(width / 3, 1.0), spanY)
                        )
                continue
            if borderStyle in ("dashed", "dotted"):
                dash = max(width, 1.0) if borderStyle == "dotted" else max(width * 3, 2.0)
                step = dash * 2
                position = 0.0
                extent = spanX if horizontal else spanY
                while position < extent:
                    length = min(dash, extent - position)
                    if horizontal:
                        snapshot.append_color(rgba, self._rect(x + position, y, length, spanY))
                    else:
                        snapshot.append_color(rgba, self._rect(x, y + position, spanX, length))
                    position += step
                continue
            snapshot.append_color(rgba, self._rect(x, y, spanX, spanY))

    def _borderImageGsk(self, snapshot: Any, style: Style, frame: Frame) -> bool:
        """Nine-patch ``border-image`` through clipped, scaled textures."""
        spec = _parseBorderImage(style.borderImage)
        if spec is None:
            return False
        path = Path(spec.source)
        if not path.is_file():
            return False
        try:
            from gi.repository import Gdk, Graphene

            texture = Gdk.Texture.new_from_filename(str(path))
        except Exception:
            return False
        imageWidth = float(texture.get_width())
        imageHeight = float(texture.get_height())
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
        borderTop, borderRight, borderBottom, borderLeft = _borderEdges(style)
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
        full = Graphene.Rect().init(0, 0, imageWidth, imageHeight)

        def draw(
            sourceLeft: float,
            sourceTop: float,
            sourceRight: float,
            sourceBottom: float,
            destX: float,
            destY: float,
            destWidth: float,
            destHeight: float,
        ) -> None:
            sourceWidth = imageWidth - sourceLeft - sourceRight
            sourceHeight = imageHeight - sourceTop - sourceBottom
            if sourceWidth <= 0 or sourceHeight <= 0 or destWidth <= 0 or destHeight <= 0:
                return
            snapshot.save()
            snapshot.push_clip(Graphene.Rect().init(destX, destY, destWidth, destHeight))
            snapshot.translate(Graphene.Point().init(destX, destY))
            snapshot.scale(destWidth / sourceWidth, destHeight / sourceHeight)
            snapshot.translate(Graphene.Point().init(-sourceLeft, -sourceTop))
            snapshot.append_texture(texture, full)
            snapshot.pop()
            snapshot.restore()

        x, y, width, height = frame.x, frame.y, frame.width, frame.height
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
            draw(left, top, right, bottom, x + borderLeft, y + borderTop, innerWidth, innerHeight)
        return True

    def _borders(self, snapshot: Any, style: Style, frame: Frame) -> None:
        if style.borderImage and self._borderImageGsk(snapshot, style, frame):
            return
        sides = ("Top", "Right", "Bottom", "Left")
        colors = [getattr(style, f"border{side}Color") or style.borderColor for side in sides]
        if not any(colors):
            return
        top, right, bottom, left = _borderEdges(style)
        if max(top, right, bottom, left) <= 0:
            return
        styles = [
            (getattr(style, f"border{side}Style") or style.borderStyle or "solid").lower()
            for side in sides
        ]
        if any(item != "solid" for item in styles):
            self._appendBorderSides(snapshot, frame, (top, right, bottom, left), colors, styles)
            return
        if hasattr(snapshot, "append_border"):
            from gi.repository import Gsk

            align = (style.borderAlign or "inset").strip().lower()
            widest = max(top, right, bottom, left)
            expand = widest if align == "outset" else widest / 2 if align == "center" else 0.0
            corners = _cornerRadii(style)
            outlineRadii = (
                corners[0] + expand,
                corners[1] + expand,
                corners[2] + expand,
                corners[3] + expand,
            )
            outline = _rounded(
                self._rect(
                    frame.x - expand,
                    frame.y - expand,
                    frame.width + 2 * expand,
                    frame.height + 2 * expand,
                ),
                outlineRadii,
            )
            resolvedColors = [
                color if color is not None else (style.color or "transparent") for color in colors
            ]
            snapshot.append_border(
                outline,
                [top, right, bottom, left],
                [_rgba(color) for color in resolvedColors],
            )
            return
        if top == right == bottom == left and top > 0 and len(set(colors)) == 1:
            color = _rgba(colors[0])
            width = top
            radius = _px(style.borderRadius)
            clipped = False
            if radius > 0:
                from gi.repository import Gsk

                rounded = Gsk.RoundedRect()
                rounded.init_from_rect(
                    self._rect(frame.x, frame.y, frame.width, frame.height), radius
                )
                snapshot.push_rounded_clip(rounded)
                clipped = True
            snapshot.append_color(
                color,
                self._rect(frame.x, frame.y, frame.width, width),
            )
            snapshot.append_color(
                color,
                self._rect(frame.x, frame.y + frame.height - width, frame.width, width),
            )
            snapshot.append_color(color, self._rect(frame.x, frame.y, width, frame.height))
            snapshot.append_color(
                color,
                self._rect(frame.x + frame.width - width, frame.y, width, frame.height),
            )
            if clipped:
                snapshot.pop()
            return
        if top > 0:
            snapshot.append_color(_rgba(colors[0]), self._rect(frame.x, frame.y, frame.width, top))
        if right > 0:
            snapshot.append_color(
                _rgba(colors[1]),
                self._rect(frame.x + frame.width - right, frame.y, right, frame.height),
            )
        if bottom > 0:
            snapshot.append_color(
                _rgba(colors[2]),
                self._rect(frame.x, frame.y + frame.height - bottom, frame.width, bottom),
            )
        if left > 0:
            snapshot.append_color(
                _rgba(colors[3]), self._rect(frame.x, frame.y, left, frame.height)
            )

    def _textLayout(
        self, text: str, style: Style, frame: Frame, plain: bool = False
    ) -> tuple[Any, float, float]:
        from gi.repository import Pango

        padTop = _side(style, "padding", "Top", "Vertical")
        padLeft = _side(style, "padding", "Left", "Horizontal")
        padRight = _side(style, "padding", "Right", "Horizontal")
        borderTop, borderRight, _borderBottom, borderLeft = _borderEdges(style)
        if plain:
            # The frame of a raw text child is already inset by its parent:
            # do not subtract the parent's padding and border a second time.
            width = max(frame.width, 0.0)
            originX = frame.x
            originY = frame.y
        else:
            width = max(frame.width - padLeft - padRight - borderLeft - borderRight, 0.0)
            originX = frame.x + borderLeft + padLeft
            originY = frame.y + borderTop + padTop

        layout = self.widget.create_pango_layout(text)
        layout.set_font_description(_pangoDescription(style))
        if style.fontFeatureSettings:
            attributes = Pango.AttrList()
            attributes.insert(Pango.attr_font_features_new(str(style.fontFeatureSettings)))
            layout.set_attributes(attributes)
        align = _pangoAlignment(style)
        if width > 0 and _pangoWraps(style):
            # CSS allows `Acme Inc` at exactly its natural width. Pango wraps
            # at equality if we truncate to a smaller integer Pango unit.
            layout.set_width(math.ceil(width * Pango.SCALE))
            layout.set_alignment(align)
            if (style.textAlign or "").strip().lower() == "justify":
                layout.set_justify(True)
        elif width > 0:
            # No wrapping: center or right-align the single block ourselves,
            # splitting the leftover space like CSS does.
            natural = layout.get_pixel_size()[0]
            if align == Pango.Alignment.CENTER:
                originX += (width - natural) / 2
            elif align == Pango.Alignment.RIGHT:
                originX += width - natural
        layout.set_wrap(_pangoWrapMode(style))
        layout.set_auto_dir(False)
        layout.get_context().set_base_dir(
            Pango.Direction.RTL
            if (style.direction or "ltr").strip().lower() == "rtl"
            else Pango.Direction.LTR
        )
        # Half-leading: center the glyph box in the CSS line box, so text and
        # icons line up on the same vertical center.
        originY += _halfLeading(layout, style)

        x = self._snap(originX)
        y = self._snap(originY)
        return layout, x, y

    def _textIndexAt(self, node: Any, x: float, y: float) -> int:
        if node.frame is None:
            return 0
        from gi.repository import Pango

        style = self._style(node)
        text = _renderedText(node)
        layout, x0, y0 = self._textLayout(text, style, node.frame)
        # xy_to_index takes Pango units, not pixels.
        _inside, byteIndex, trailing = layout.xy_to_index(
            (x - x0) * Pango.SCALE, (y - y0) * Pango.SCALE
        )
        index = _byteToChar(text, int(byteIndex)) + int(trailing or 0)
        return max(0, min(index, len(text)))

    def _text(
        self, snapshot: Any, node: Any, style: Style, frame: Frame, plain: bool = False
    ) -> None:
        text = _renderedText(node)
        if not text:
            return
        from gi.repository import Graphene

        layout, x, y = self._textLayout(text, style, frame, plain)
        userSelect = (style.userSelect or "auto").strip().lower()
        if userSelect != "none":
            anchor = int(node.props.get("_selectionAnchor", 0))
            focus = int(node.props.get("_selectionFocus", anchor))
            if anchor != focus:
                lower = min(anchor, focus)
                upper = max(anchor, focus)
                selectionStyle = node.props.get("_selectionStyle")
                selectionColor = (
                    selectionStyle.backgroundColor
                    if isinstance(selectionStyle, Style) and selectionStyle.backgroundColor
                    else None
                )
                accent = _rgba(selectionColor or "#7C5CFF", 1.0 if selectionColor else 0.35)
                for rectX, rectY, rectW, rectH in _selectionRects(layout, text, lower, upper, x, y):
                    snapshot.append_color(accent, self._rect(rectX, rectY, rectW, rectH))
        snapshot.translate(Graphene.Point().init(x, y))
        default = _defaultTextColor(self.backgrounds[-1] if self.backgrounds else None)
        snapshot.append_layout(layout, _rgba(style.color or default))
        snapshot.translate(Graphene.Point().init(-x, -y))
        self._textDecorations(snapshot, style, layout, x, y, style.color or default)

    def _textDecorations(
        self,
        snapshot: Any,
        style: Style,
        layout: Any,
        x: float,
        y: float,
        defaultColor: str,
    ) -> None:
        """Paint underline / overline / line-through for every layout line."""
        line = style.textDecorationLine
        if not line:
            return
        from gi.repository import Pango

        tokens = str(line).lower().split()
        color = style.textDecorationColor or defaultColor
        size = _px(style.fontSize) or 14
        thickness = max(size / 14, 1.0)
        offset = _underlineOffset(style)
        decoration = str(style.textDecorationStyle or "solid").strip().lower()
        for index in range(layout.get_line_count()):
            _ink, logical = layout.get_line(index).get_extents()
            left = x + logical.x / Pango.SCALE
            top = y + logical.y / Pango.SCALE
            width = logical.width / Pango.SCALE
            height = logical.height / Pango.SCALE
            positions: list[float] = []
            if "underline" in tokens:
                positions.append(top + height * 0.8 + offset)
            if "overline" in tokens:
                positions.append(top)
            if "line-through" in tokens:
                positions.append(top + height * 0.55)
            for position in positions:
                self._appendDecoration(
                    snapshot, _rgba(color), left, position, width, thickness, decoration
                )

    def _appendDecoration(
        self,
        snapshot: Any,
        color: Any,
        x: float,
        y: float,
        width: float,
        thickness: float,
        decoration: str,
    ) -> None:
        """Append one decoration line, segmenting dashed/dotted/wavy styles."""
        if width <= 0:
            return
        if decoration == "double":
            for shift in (-thickness, thickness):
                snapshot.append_color(
                    color, self._rect(x, y + shift, width, max(thickness / 2, 1.0))
                )
            return
        if decoration in {"dashed", "dotted", "wavy"}:
            segment = thickness * (4 if decoration == "dashed" else 2)
            gap = thickness * 2
            cursor = 0.0
            index = 0
            while cursor < width:
                length = min(segment, width - cursor)
                shift = (thickness if index % 2 else -thickness) if decoration == "wavy" else 0.0
                snapshot.append_color(color, self._rect(x + cursor, y + shift, length, thickness))
                cursor += segment + gap
                index += 1
            return
        snapshot.append_color(color, self._rect(x, y, width, thickness))

    def _textInputLayout(
        self, node: Any, style: Style, frame: Frame
    ) -> tuple[Any, str, str, bool, float, float]:
        """(layout, display, value, multiline, x, y) of an input, scrolled to its caret.

        Single-line inputs shift left when the text (or the caret) no longer
        fits, so the end stays visible like in an HTML input.
        """
        from gi.repository import Pango

        value = str(node.props.get("value") or "")
        placeholder = str(node.props.get("placeholder") or "")
        display = _inputDisplayText(node, value)
        text = display or placeholder
        multiline = _inputMultiline(node)
        isPlaceholder = not value and bool(placeholder)
        placeholderStyle = node.props.get("_placeholderStyle")
        renderStyle = (
            mergeStyles(style, placeholderStyle)
            if isPlaceholder and isinstance(placeholderStyle, Style)
            else style
        )
        layout = self.widget.create_pango_layout(text)
        layout.set_font_description(_pangoDescription(renderStyle))
        innerWidth = max(frame.width - 4, 0.0)
        if multiline and innerWidth > 0:
            layout.set_width(math.ceil(innerWidth * Pango.SCALE))
            layout.set_wrap(Pango.WrapMode.WORD_CHAR)
            layout.set_alignment(_pangoAlignment(renderStyle))

        x = frame.x + 2
        height = layout.get_pixel_size()[1]
        y = frame.y + (frame.height - height) / 2 if not multiline else frame.y + 2
        if not multiline and innerWidth > 0 and text:
            focused = bool(node.props.get("_focused"))
            index = max(0, min(int(node.props.get("_caretIndex", len(display))), len(display)))
            pos = layout.index_to_pos(_charToByte(display, index))
            target = pos.x / Pango.SCALE if focused else layout.get_pixel_size()[0]
            x -= max(0.0, target + 2 - innerWidth)
        return layout, display, value, multiline, x, y

    def _textInput(self, snapshot: Any, node: Any, style: Style, frame: Frame) -> None:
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
            backend = getattr(self.widget, "backend", None)
            renderer = getattr(backend, "renderInputControlPng", None)
            if callable(renderer):
                png = renderer(style, frame, typeName, node.props)
                if png is not None:
                    from gi.repository import Gdk, GLib, Graphene

                    texture = Gdk.Texture.new_from_bytes(GLib.Bytes.new(png))
                    snapshot.append_texture(
                        texture,
                        self._rect(frame.x, frame.y, frame.width, frame.height),
                    )
                    if typeName in ("checkbox", "radio", "range", "color", "file"):
                        return
        focused = bool(node.props.get("_focused"))
        placeholder = str(node.props.get("placeholder") or "")
        if not placeholder and not str(node.props.get("value") or "") and not focused:
            return
        from gi.repository import Graphene, Pango

        layout, display, value, _multiline, originX, originY = self._textInputLayout(
            node, style, frame
        )
        preedit = str(node.props.get("_preedit") or "")
        if preedit:
            # Uncommitted IME text sits at the caret until it is committed.
            caret = max(0, min(int(node.props.get("_caretIndex", len(display))), len(display)))
            layout.set_text(display[:caret] + preedit + display[caret:], -1)
        x = self._snap(originX)
        y = self._snap(originY)
        isPlaceholder = not value and bool(placeholder)
        placeholderStyle = node.props.get("_placeholderStyle")
        renderStyle = (
            mergeStyles(style, placeholderStyle)
            if isPlaceholder and isinstance(placeholderStyle, Style)
            else style
        )
        color = renderStyle.color or ("#71717A" if not value else "#FAFAFA")
        clips = _textInputClips(style)
        if clips:
            snapshot.push_clip(self._rect(frame.x, frame.y, frame.width, frame.height))
        if display:
            anchor = int(node.props.get("_selectionAnchor", -1))
            caretIndex = int(node.props.get("_caretIndex", -1))
            if anchor >= 0 and caretIndex >= 0 and anchor != caretIndex:
                lower = max(0, min(anchor, caretIndex))
                upper = min(max(anchor, caretIndex), len(display))
                for lineIndex in range(layout.get_line_count()):
                    line = layout.get_line(lineIndex)
                    lineStart = _byteToChar(display, line.get_start_index())
                    lineEnd = _byteToChar(display, line.get_start_index() + line.get_length())
                    start = max(lower, lineStart)
                    end = min(upper, lineEnd)
                    if start >= end:
                        continue
                    x1 = layout.index_to_pos(_charToByte(display, start)).x / Pango.SCALE
                    x2 = layout.index_to_pos(_charToByte(display, end)).x / Pango.SCALE
                    # Line extents are baseline-relative: take the line top
                    # from the layout position instead.
                    lineTop = layout.index_to_pos(line.get_start_index()).y / Pango.SCALE
                    _ink, logical = line.get_pixel_extents()
                    snapshot.append_color(
                        _rgba("#7C5CFF", 0.35),
                        self._rect(x + x1, y + lineTop, max(x2 - x1, 1.0), logical.height),
                    )
        snapshot.translate(Graphene.Point().init(x, y))
        snapshot.append_layout(layout, _rgba(color))
        snapshot.translate(Graphene.Point().init(-x, -y))
        if focused and bool(node.props.get("_caret", True)):
            if display:
                index = max(0, min(int(node.props.get("_caretIndex", len(display))), len(display)))
                pos = layout.index_to_pos(_charToByte(display, index))
                caretX = self._snap(x + pos.x / Pango.SCALE)
                lineHeight = pos.height / Pango.SCALE if pos.height else layout.get_pixel_size()[1]
                # The caret is the text line height plus 2px, centered on it.
                caretY = y + pos.y / Pango.SCALE - 1
            else:
                caretX = self._snap(x + 1)
                lineHeight = layout.get_pixel_size()[1]
                caretY = y - 1
            snapshot.append_color(
                _rgba(style.color or "#FAFAFA"),
                self._rect(caretX, caretY, 1, lineHeight + 2),
            )
        if clips:
            snapshot.pop()

    def _textInputIndexAt(self, node: Any, style: Style, frame: Frame, x: float, y: float) -> int:
        """Character index of *value* under the point, for click-to-place carets."""
        from gi.repository import Pango

        layout, display, value, _multiline, originX, originY = self._textInputLayout(
            node, style, frame
        )
        if not display:
            return 0
        _inside, byteIndex, trailing = layout.xy_to_index(
            (x - originX) * Pango.SCALE, (y - originY) * Pango.SCALE
        )
        index = _byteToChar(display, int(byteIndex)) + int(trailing or 0)
        return max(0, min(index, len(value)))

    def _image(self, snapshot: Any, node: Any, frame: Frame) -> None:
        src = node.props.get("src")
        if not src:
            return
        style = self._style(node)
        text = str(src)
        if _isSvgSource(text):
            markup = _readSourceText(text)
            if markup is None:
                return
            intrinsic = _svgIntrinsicSize(markup)
            target = (
                frame
                if intrinsic is None
                else _objectFitRect(
                    frame,
                    intrinsic.width,
                    intrinsic.height,
                    style.objectFit,
                    _objectPosition(style.objectPosition),
                )
            )
            texture = self._texture(text, target)
            if texture is not None:
                snapshot.append_texture(
                    texture, self._rect(target.x, target.y, target.width, target.height)
                )
            return
        from gi.repository import Gdk

        try:
            path = Path(text)
            if path.is_file():
                texture = Gdk.Texture.new_from_filename(text)
            else:
                payload = readSourceBytes(text)
                if payload is None:
                    return
                from gi.repository import GLib

                texture = Gdk.Texture.new_from_bytes(GLib.Bytes.new(payload))
        except Exception:
            return
        intrinsic = Size(float(texture.get_width()), float(texture.get_height()))
        target = _objectFitRect(
            frame,
            intrinsic.width,
            intrinsic.height,
            style.objectFit,
            _objectPosition(style.objectPosition),
        )
        snapshot.append_texture(
            texture, self._rect(target.x, target.y, target.width, target.height)
        )

    def _texture(self, src: str, frame: Frame) -> Any:
        from gi.repository import Gdk

        # Textures are cached on the long-lived view: rasterizing an SVG on
        # every frame churns memory for nothing.
        width = max(round(frame.width * self.scale), 1)
        height = max(round(frame.height * self.scale), 1)
        cache = getattr(self.widget, "_textureCache", None)
        if cache is None:
            cache = {}
            self.widget._textureCache = cache
        key = (src, width, height)
        cached = cache.get(key)
        if cached is not None:
            return cached
        try:
            if src.lstrip().startswith("<svg") or (
                Path(src).is_file() and Path(src).suffix.lower() == ".svg"
            ):
                markup = src if src.lstrip().startswith("<svg") else Path(src).read_text()
                import cairo
                import gi

                gi.require_version("Rsvg", "2.0")
                from gi.repository import Rsvg

                handle = Rsvg.Handle.new_from_data(markup.encode("utf-8"))
                surface = cairo.ImageSurface(cairo.FORMAT_ARGB32, width, height)
                ctx = cairo.Context(surface)
                viewport = Rsvg.Rectangle()
                viewport.x = 0
                viewport.y = 0
                viewport.width = width
                viewport.height = height
                handle.render_document(ctx, viewport)
                surface.flush()
                pixbuf = Gdk.pixbuf_get_from_surface(surface, 0, 0, width, height)
                texture = Gdk.Texture.new_for_pixbuf(pixbuf)
            else:
                path = Path(src)
                if not path.is_file():
                    return None
                texture = Gdk.Texture.new_from_filename(str(path))
        except Exception:
            return None
        if len(cache) >= 256:
            cache.clear()
        cache[key] = texture
        return texture


def _ensureDesktopEntry(appId: str, icon: str | Path, title: str) -> Path:
    """Register a .desktop entry so the window gets its icon while developing.

    Wayland and X11 take an application's icon from the desktop entry matching
    its application id; an app run from sources has none, so it shows a generic
    icon. Writing the entry (idempotently) fixes that for development runs.
    """
    dataHome = Path(os.environ.get("XDG_DATA_HOME") or Path.home() / ".local" / "share")
    path = dataHome / "applications" / f"{appId}.desktop"
    iconPath = Path(icon).expanduser().resolve()
    content = (
        f"[Desktop Entry]\nType=Application\nName={title}\nExec={sys.executable}\nIcon={iconPath}\n"
    )
    if path.is_file() and path.read_text(encoding="utf-8") == content:
        return path
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(content, encoding="utf-8")
    return path


_VIEW_CLASS: Any = None


def _make_view_class() -> Any:
    global _VIEW_CLASS
    if _VIEW_CLASS is not None:
        return _VIEW_CLASS
    import gi

    gi.require_version("Gtk", "4.0")
    from gi.repository import Gtk

    class RuoGskView(Gtk.Widget):  # type: ignore[misc]
        __gtype_name__ = "RuoGskView"

        def __init__(self) -> None:
            super().__init__()
            self.node: Any = None
            self.scrollX: float = 0.0
            self.scrollY: float = 0.0
            self.documentWidth: float = 0.0
            self.documentHeight: float = 0.0

        onResize: Any = None

        def do_get_first_accessible_child(self) -> Any:
            # A hidden box mirroring the semantic tree: real GTK widgets are
            # the only accessible children AT-SPI can traverse from Python.
            node = getattr(self, "node", None)
            if node is None:
                return None
            mirror = getattr(self, "_ruoAccessibleMirror", None)
            if mirror is None or getattr(self, "_ruoAccessibleSource", None) is not node:
                mirror = _accessibleMirror(node)
                self._ruoAccessibleMirror = mirror
                self._ruoAccessibleSource = node
            return mirror

        def do_size_allocate(self, width: int, height: int, baseline: int) -> None:
            Gtk.Widget.do_size_allocate(self, width, height, baseline)
            if self.onResize is not None:
                self.onResize(width, height)

        def do_snapshot(self, snapshot: Any) -> None:
            if self.node is None:
                return
            from gi.repository import Gdk, Graphene

            snapshot.save()
            # Opaque base: the window shows the theme background, never the
            # desktop through unpainted areas.
            context = self.get_style_context()
            found, base = context.lookup_color("theme_bg_color")
            if not found:
                base = Gdk.RGBA()
                base.parse("#FAFAFA")
            snapshot.append_color(
                base,
                Graphene.Rect().init(0, 0, self.get_width(), self.get_height()),
            )
            if self.scrollX or self.scrollY:
                snapshot.translate(Graphene.Point().init(-self.scrollX, -self.scrollY))
            painter = Painter(self, self.scrollY, self.scrollX, background=base.to_string())
            painter.paint(snapshot, self.node)
            snapshot.restore()
            backend = getattr(self, "backend", None)
            if backend is not None and backend._drawViewTransitionGsk(
                snapshot, self.get_width(), self.get_height()
            ):
                self.queue_draw()
            rootStyle = painter._style(self.node)
            thickness = _scrollbarThickness(rootStyle)
            if thickness <= 0:
                return
            # overflow: hidden means no scrollbar, like CSS.
            overflowX = (
                rootStyle.overflowX
                if rootStyle.overflowX is not None
                else (rootStyle.overflow or "auto")
            )
            overflowY = (
                rootStyle.overflowY
                if rootStyle.overflowY is not None
                else (rootStyle.overflow or "auto")
            )
            if overflowY in {"auto", "scroll"} and self.documentHeight > self.get_height():
                bar = _scrollbar(
                    Frame(
                        self.get_width() - thickness - 2,
                        2,
                        thickness,
                        self.get_height() - 4,
                    ),
                    self.documentHeight,
                    self.get_height(),
                    self.scrollY,
                )
                if bar is not None:
                    painter._bar(snapshot, bar, rootStyle)
            if overflowX in {"auto", "scroll"} and self.documentWidth > self.get_width():
                bar = _scrollbar(
                    Frame(2, self.get_height() - thickness - 2, self.get_width() - 4, thickness),
                    self.documentWidth,
                    self.get_width(),
                    self.scrollX,
                    "x",
                )
                if bar is not None:
                    painter._bar(snapshot, bar, rootStyle)

    _VIEW_CLASS = RuoGskView
    return _VIEW_CLASS


def _renderedText(node: Any) -> str:
    if getattr(node, "kind", "") == "#text":
        return str(getattr(node, "text", "") or "")
    return "".join(child.text for child in node.children if getattr(child, "kind", "") == "#text")


_INPUT_TYPES = {
    "text",
    "search",
    "password",
    "multiline",
    "textarea",
    "email",
    "number",
    "tel",
    "url",
}


def _inputType(node: Any) -> str:
    """The normalized ``type`` of a Input (``text`` by default)."""
    value = node.props.get("type")
    name = str(value).strip().lower() if value is not None else "text"
    return name if name in _INPUT_TYPES else "text"


def _inputMultiline(node: Any) -> bool:
    return _inputType(node) in ("multiline", "textarea")


def _inputDisplayText(node: Any, value: str) -> str:
    """The text painted for an input value: masked for passwords."""
    if _inputType(node) == "password":
        return "\u2022" * len(value)
    return value


def _tabIndex(node: Any) -> int | None:
    """The explicit ``tabIndex`` prop as an int, or ``None`` when absent."""
    value = node.props.get("tabIndex")
    if isinstance(value, bool):
        return None
    if isinstance(value, (int, float)):
        return int(value)
    if isinstance(value, str):
        try:
            return int(value.strip())
        except ValueError:
            return None
    return None


def _focusable(node: Any) -> bool:
    """Whether the node can take keyboard focus, like an HTML control."""
    if node.props.get("disabled"):
        return False
    index = _tabIndex(node)
    if index is not None:
        return index >= 0
    if node.kind == "Input":
        return True
    if callable(node.props.get("onPress")):
        return True
    return node.kind == "Link" and bool(node.props.get("href"))


def _focusOrder(node: Any) -> list[Any]:
    """Focusable nodes in tab order: positive tabIndex first, then document order."""
    found: list[Any] = []

    def walk(item: Any) -> None:
        style = item.props.get("style")
        if isinstance(style, Style) and (style.display == "none" or style.visibility == "hidden"):
            return
        if _focusable(item):
            found.append(item)
        children = [child for child in item.children if hasattr(child, "kind")]
        children.sort(key=_zIndex)
        for child in children:
            walk(child)

    walk(node)
    positive = sorted(
        (item for item in found if (_tabIndex(item) or 0) > 0),
        key=lambda item: _tabIndex(item) or 0,
    )
    return [*positive, *(item for item in found if (_tabIndex(item) or 0) <= 0)]


# X11/GDK keysyms the input editor understands (stable values, no gi needed).
_KEY_LEFT = 0xFF51
_KEY_RIGHT = 0xFF53
_KEY_HOME = 0xFF50
_KEY_END = 0xFF57
_KEY_BACKSPACE = 0xFF08
_KEY_DELETE = 0xFFFF
_KEY_RETURN = 0xFF0D
_KEY_KP_ENTER = 0xFF8D
_KEY_ESCAPE = 0xFF1B


def _readClipboardText(clipboard: Any, callback: Callable[[str], None]) -> None:
    """Read the clipboard text asynchronously into *callback*.

    GTK delivers the text later on the main loop; a clipboard without the
    async reader (or a failing read) leaves the callback uncalled.
    """

    def done(source: Any, result: Any) -> None:
        with contextlib.suppress(Exception):
            callback(source.read_text_finish(result))

    reader = getattr(clipboard, "read_text_async", None)
    if reader is not None:
        reader(None, done)


def _clipboardText(clipboard: Any) -> Callable[[str], None] | None:
    """A function putting text on *clipboard*, across GTK 4 versions."""
    if clipboard is None:
        return None
    setter = getattr(clipboard, "set_text", None)
    if setter is not None:
        return cast(Callable[[str], None], setter)

    def setContent(text: str) -> None:
        from gi.repository import Gdk, GLib

        # GTK 4.16 removed GdkClipboard.set_text in favor of content providers.
        provider = Gdk.ContentProvider.new_for_bytes(
            "text/plain;charset=utf-8", GLib.Bytes.new(text.encode("utf-8"))
        )
        clipboard.set_content(provider)

    return setContent


def _editInput(
    node: Any,
    keyval: int,
    shift: bool = False,
    shortcut: bool = False,
    text: str = "",
    setClipboard: Callable[[str], None] | None = None,
    readClipboard: Callable[[Callable[[str], None]], None] | None = None,
) -> bool:
    """Apply a key event to a Input node like an HTML input.

    *text* is the character produced by the key. Mutates the node's internal
    props (caret, selection) and calls its ``onChange``/``onSubmit`` handlers.
    Returns whether the key was consumed.
    """
    handler = node.props.get("onChange")
    value = str(node.props.get("value", ""))
    length = len(value)
    caret = max(0, min(int(node.props.get("_caretIndex", length)), length))
    anchor = max(0, min(int(node.props.get("_selectionAnchor", caret)), length))
    lower, upper = min(anchor, caret), max(anchor, caret)
    multiline = _inputMultiline(node)
    node.props["_caret"] = True

    def apply(newValue: str, newCaret: int) -> None:
        node.props["_caretIndex"] = newCaret
        node.props["_selectionAnchor"] = newCaret
        node.props["_caret"] = True
        if newValue != value and callable(handler):
            handler(newValue)

    if shortcut and keyval in (ord("a"), ord("A")):
        node.props["_selectionAnchor"] = 0
        node.props["_caretIndex"] = length
        return True
    if shortcut and keyval in (ord("c"), ord("C"), ord("x"), ord("X")):
        selected = value[lower:upper]
        if selected and setClipboard is not None:
            setClipboard(selected)
        if keyval in (ord("x"), ord("X")) and selected:
            apply(value[:lower] + value[upper:], lower)
        return True
    if shortcut and keyval in (ord("v"), ord("V")):
        if readClipboard is None:
            return True

        def pasted(pastedText: str) -> None:
            if not pastedText:
                return
            if not multiline:
                pastedText = " ".join(pastedText.splitlines())
            current = str(node.props.get("value", ""))
            caretNow = max(0, min(int(node.props.get("_caretIndex", len(current))), len(current)))
            anchorNow = max(0, min(int(node.props.get("_selectionAnchor", caretNow)), len(current)))
            start, end = min(anchorNow, caretNow), max(anchorNow, caretNow)
            newValue = current[:start] + pastedText + current[end:]
            node.props["_caretIndex"] = start + len(pastedText)
            node.props["_selectionAnchor"] = start + len(pastedText)
            node.props["_caret"] = True
            if callable(handler):
                handler(newValue)

        readClipboard(pasted)
        return True
    if keyval in (_KEY_LEFT, _KEY_RIGHT, _KEY_HOME, _KEY_END):
        if keyval == _KEY_LEFT:
            target = lower if (lower != upper and not shift) else max(caret - 1, 0)
        elif keyval == _KEY_RIGHT:
            target = upper if (lower != upper and not shift) else min(caret + 1, length)
        elif keyval == _KEY_HOME:
            target = 0
        else:
            target = length
        node.props["_caretIndex"] = target
        if not shift:
            node.props["_selectionAnchor"] = target
        return True
    if keyval in (_KEY_RETURN, _KEY_KP_ENTER):
        if not multiline:
            submit = node.props.get("onSubmit")
            if callable(submit):
                submit()
                return True
            return False
        if callable(handler):
            apply(value[:lower] + "\n" + value[upper:], lower + 1)
        return True
    if keyval == _KEY_ESCAPE:
        return False
    if not callable(handler):
        return False
    if keyval == _KEY_BACKSPACE:
        if lower != upper:
            apply(value[:lower] + value[upper:], lower)
        elif caret > 0:
            apply(value[: caret - 1] + value[caret:], caret - 1)
        return True
    if keyval == _KEY_DELETE:
        if lower != upper:
            apply(value[:lower] + value[upper:], lower)
        elif caret < length:
            apply(value[:caret] + value[caret + 1 :], caret)
        return True
    if shortcut or not text or ord(text[0]) < 32:
        return False
    apply(value[:lower] + text + value[upper:], lower + len(text))
    return True


def _selectableTexts(node: Any) -> list[Any]:
    """Selectable Text nodes in document order."""
    found: list[Any] = []

    def walk(item: Any) -> None:
        style = item.props.get("style")
        if isinstance(style, Style) and (style.display == "none" or style.visibility == "hidden"):
            return
        if _textSelectable(item):
            found.append(item)
        children = [child for child in item.children if hasattr(child, "kind")]
        children.sort(key=_zIndex)
        for child in children:
            walk(child)

    walk(node)
    return found


def _selectionRanges(
    nodes: list[Any],
    start: tuple[Any, int],
    end: tuple[Any, int],
) -> list[tuple[Any, int, int]]:
    """(node, lower, upper) text spans between two (node, index) points.

    The points may come in either order, like a browser selection dragged
    backwards; every node between them is selected in full.
    """
    order = {id(item): position for position, item in enumerate(nodes)}
    if id(start[0]) not in order or id(end[0]) not in order:
        return []
    first, last = start, end
    if (order[id(first[0])], first[1]) > (order[id(last[0])], last[1]):
        first, last = last, first
    spans: list[tuple[Any, int, int]] = []
    for item in nodes:
        position = order[id(item)]
        length = len(_renderedText(item))
        if item is first[0] and item is last[0]:
            lower, upper = first[1], last[1]
        elif item is first[0]:
            lower, upper = first[1], length
        elif item is last[0]:
            lower, upper = 0, last[1]
        elif order[id(first[0])] < position < order[id(last[0])]:
            lower, upper = 0, length
        else:
            continue
        lower = max(0, min(lower, length))
        upper = max(0, min(upper, length))
        if lower < upper:
            spans.append((item, lower, upper))
    return spans


def _link(url: str) -> str:
    """Underline a URL in a color when the terminal supports it."""
    if not sys.stderr.isatty() or os.environ.get("TERM", "") in ("", "dumb"):
        return url
    if "NO_COLOR" in os.environ:
        return url
    return f"\x1b[4;36m{url}\x1b[0m"


def _imeEvents(kind: str, text: str, composing: bool) -> tuple[bool, tuple[tuple[str, str], ...]]:
    """DOM events for an IMContext signal, and the composition state after.

    ``preedit`` opens the composition on its first text, updates it while it
    lasts, and ends it when GTK clears it (a cancelled composition).
    ``commit`` ends an open composition with the committed text, then inputs
    that text. Pure, so the mapping is testable without a display.
    """
    if kind == "preedit":
        if not text:
            return False, (("compositionend", ""),) if composing else ()
        events: list[tuple[str, str]] = []
        if not composing:
            events.append(("compositionstart", ""))
        events.append(("compositionupdate", text))
        return True, tuple(events)
    if kind == "commit":
        events = [("input", text)]
        if composing:
            events.insert(0, ("compositionend", text))
        return False, tuple(events)
    return composing, ()


class _Ime:
    """GTK input-method context wired to the focused input."""

    def __init__(
        self,
        view: Any,
        onCommit: Any,
        onPreedit: Any,
    ) -> None:
        from gi.repository import Gtk

        self.context = Gtk.IMContextSimple()
        self.onPreedit = onPreedit
        with contextlib.suppress(Exception):
            self.context.set_client_widget(view)
        self.context.connect("commit", lambda _context, text: onCommit(text))
        # preedit-changed carries no text: it is read from the context.
        self.context.connect("preedit-changed", self._preeditChanged)

    def _preeditChanged(self, _context: Any) -> None:
        text, _attributes, _cursor = self.context.get_preedit_string()
        self.onPreedit(text)

    def filter(self, event: Any) -> bool:
        """Whether the input method consumed *event* (composing it)."""
        return bool(self.context.filter_keypress(event))

    def commit(self, text: str) -> None:
        """Deliver composed text, as the input method does."""
        self.context.emit("commit", text)

    def preedit(self, text: str) -> None:
        """Deliver the composition in progress (the signal carries no text)."""
        self.onPreedit(text)


def _accessibleMirror(node: Any) -> Any:
    """A hidden GTK box with one role-mirroring widget per semantic node."""
    from gi.repository import Gtk

    from ruo.a11y import semanticsOf

    box = Gtk.Box(orientation=Gtk.Orientation.VERTICAL)

    def walk(item: Any) -> None:
        semantics = semanticsOf(item.kind, item.props, getattr(item, "children", ()))
        if semantics is not None:
            text = semantics.label or semantics.value or ""
            box.append(_accessibleWidget(semantics.role, text))
        for child in getattr(item, "children", ()) or ():
            if hasattr(child, "kind"):
                walk(child)

    walk(node)
    return box


def _accessibleWidget(role: str, text: str) -> Any:
    """A GTK widget mirroring a semantic role (AT-SPI only sees widgets)."""
    from gi.repository import Gtk

    kinds: dict[str, Any] = {"button": Gtk.Button, "link": Gtk.Button, "textbox": Gtk.Entry}
    widgetClass = kinds.get(role, Gtk.Label)
    try:
        widget = widgetClass()
    except TypeError:  # a role this GTK build lacks
        return Gtk.Label(label=text)
    if isinstance(widget, Gtk.Label):
        widget.set_text(text)
    elif isinstance(widget, Gtk.Button):
        widget.set_label(text)
    else:
        widget.set_text(text)
    return widget


def _printQr(url: str) -> None:
    """Print *url* as a QR code drawn with UTF-8 half blocks."""
    print(terminalQr(url), file=sys.stderr, flush=True)


def _streamChunks(element: Element, maxChunks: int = 8) -> Iterator[Element]:
    """Successive trees that mount *element*'s children a few at a time.

    Every yielded tree is a superset of the previous one, so reconciliation
    reuses the mounted instances and the app can paint between chunks.
    """
    if not isinstance(element.type, str) or len(element.children) < 2:
        yield element
        return
    children = element.children
    step = max(1, -(-len(children) // maxChunks))
    for count in range(step, len(children), step):
        yield Element(element.type, element.props, children[:count])
    yield element


def _colorSchemeOf(node: Any) -> str | None:
    """The first declared color-scheme in the tree, for the window chrome."""
    style = node.props.get("style")
    if isinstance(style, Style) and style.colorScheme:
        return str(style.colorScheme).strip().lower()
    for child in getattr(node, "children", ()) or ():
        if hasattr(child, "kind"):
            found = _colorSchemeOf(child)
            if found is not None:
                return found
    return None


def _firstBackground(node: Any) -> str | None:
    """The first painted background color in the tree."""
    style = node.props.get("style")
    if isinstance(style, Style) and style.backgroundColor:
        return str(style.backgroundColor)
    for child in getattr(node, "children", ()) or ():
        if hasattr(child, "kind"):
            found = _firstBackground(child)
            if found is not None:
                return found
    return None


def _styleTitleBar(window: Any, node: Any) -> None:
    """Give the title bar's text a contrasting color (its background stays)."""
    from gi.repository import Gtk

    scheme = _titleBarScheme(node)
    if scheme is not None:
        words = scheme.split()
        settings = Gtk.Settings.get_default()
        if settings is not None and ("dark" in words) != ("light" in words):
            settings.set_property("gtk-application-prefer-dark-theme", "dark" in words)
    display = window.get_display() if window is not None else None
    if display is None:
        return
    # Contrast against the header bar's own background, not the app's.
    titlebar = window.get_titlebar()
    context = titlebar.get_style_context() if titlebar is not None else window.get_style_context()
    background = None
    for name in ("headerbar_bg_color", "theme_bg_color"):
        found, rgba = context.lookup_color(name)
        if found:
            background = rgba.to_string()
            break
    # A softer gray reads better than pure black in the title bar; on a dark
    # header bar the text stays light.
    color = "#FAFAFA" if background is not None and not _isLight(background) else "#777777"
    css = f"headerbar, headerbar .title, headerbar .subtitle {{ color: {color}; }}"
    provider = Gtk.CssProvider()
    provider.load_from_data(css.encode("utf-8"))
    Gtk.StyleContext.add_provider_for_display(
        display, provider, Gtk.STYLE_PROVIDER_PRIORITY_APPLICATION
    )


def _titleBarScheme(node: Any) -> str | None:
    """Light or dark for the window decorations, from the app's own colors."""
    scheme = _colorSchemeOf(node)
    if scheme is not None:
        return scheme
    background = _firstBackground(node)
    if background is None:
        return None
    return "light" if _isLight(background) else "dark"


def _shellElement(element: Element) -> Element | None:
    """The app's frame alone: its root host element without children.

    Painting it first gives an instant first image (background, border) that
    the real tree then hydrates in place, without the developer providing
    anything.
    """
    if not isinstance(element.type, str):
        return None
    return Element(element.type, element.props, ())


def _wordRange(text: str, index: int) -> tuple[int, int]:
    if not text:
        return 0, 0
    position = max(0, min(index, len(text) - 1))
    if not (text[position].isalnum() or text[position] == "_"):
        return position, min(position + 1, len(text))
    start = position
    end = position + 1
    while start > 0 and (text[start - 1].isalnum() or text[start - 1] == "_"):
        start -= 1
    while end < len(text) and (text[end].isalnum() or text[end] == "_"):
        end += 1
    return start, end


def _charToByte(text: str, index: int) -> int:
    return len(text[: max(0, min(index, len(text)))].encode("utf-8"))


def _byteToChar(text: str, byteIndex: int) -> int:
    data = text.encode("utf-8")
    byteIndex = max(0, min(byteIndex, len(data)))
    return len(data[:byteIndex].decode("utf-8", errors="ignore"))


def _selectionRects(
    layout: Any, text: str, start: int, end: int, x: float, y: float
) -> list[tuple[float, float, float, float]]:
    """Selection rectangles in document coordinates for a Pango layout."""
    from gi.repository import Pango

    rects: list[tuple[float, float, float, float]] = []
    lower = max(0, min(start, end, len(text)))
    upper = max(lower, min(max(start, end), len(text)))
    for index in range(lower, upper):
        strong, _weak = layout.get_cursor_pos(_charToByte(text, index))
        nextStrong, _nextWeak = layout.get_cursor_pos(_charToByte(text, index + 1))
        left = x + strong.x / Pango.SCALE
        top = y + strong.y / Pango.SCALE
        height = max(strong.height / Pango.SCALE, 1.0)
        if strong.y == nextStrong.y:
            right = x + nextStrong.x / Pango.SCALE
            width = max(right - left, 1.0)
        else:
            width = max(height * 0.35, 1.0)
        rects.append((left, top, width, height))
    return rects


def _texts(node: Any) -> str:
    if node.kind == "#text":
        return str(node.text)
    return "".join(_texts(c) for c in node.children if hasattr(c, "kind"))


#: Pointer phase -> legacy touch event type.
_TOUCH_EVENTS = {
    "pointerdown": "touchstart",
    "pointermove": "touchmove",
    "pointerup": "touchend",
    "pointercancel": "touchcancel",
}


_TOUCH_AXIS_FIELDS = {
    "force": "force",
    "pressure": "force",
    "rotation": "rotation",
    "radius": "radius",
    "radiusx": "radiusX",
    "radiusy": "radiusY",
}


def _axisName(axis: Any) -> str:
    """Lowercase bare name of an axis identifier (``Gdk.AxisUse`` or string)."""
    name = getattr(axis, "name", None)
    if not isinstance(name, str):
        name = str(axis)
    return name.rsplit(".", 1)[-1].strip().lower()


def _touchAxes(values: Mapping[Any, float]) -> dict[str, float]:
    """TouchPoint fields for raw axis values, keyed by axis identifier.

    Pressure maps to ``force`` and rotation to ``rotation``; a single
    ``radius`` fills both ``radiusX`` and ``radiusY``. Absent axes are left
    out so ``TouchPoint`` keeps its own defaults (zero, and 0.5 for force).
    """
    axes: dict[str, float] = {}
    for axis, value in values.items():
        field = _TOUCH_AXIS_FIELDS.get(_axisName(axis))
        if field is not None:
            axes[field] = float(value)
    radius = axes.pop("radius", None)
    if radius is not None:
        axes.setdefault("radiusX", radius)
        axes.setdefault("radiusY", radius)
    return axes


def _eventAxes(event: Any) -> dict[str, float]:
    """TouchPoint fields from the Gdk axes *event* actually carries.

    Every axis ``Gdk.AxisUse`` exposes at runtime is queried, so a future
    contact-radius axis is mapped as soon as GDK defines it.
    """
    if event is None:
        return {}
    from gi.repository import Gdk

    values: dict[str, float] = {}
    for axis in Gdk.AxisUse:
        with contextlib.suppress(Exception):
            found, value = event.get_axis(axis)
            if found:
                values[_axisName(axis)] = float(value)
    return _touchAxes(values)


def _touchEvent(
    pointerKind: str,
    pointerId: int,
    x: float,
    y: float,
    active: dict[int, TouchPoint],
    targets: dict[int, str],
    target: str,
    *,
    force: float = 0.5,
    rotation: float = 0.0,
    radiusX: float = 0.0,
    radiusY: float = 0.0,
) -> TouchEvent | None:
    """Legacy touch counterpart of a touch pointer event.

    GTK normalizes touch input into pointer events; this maps them back so
    ``onTouchStart``/``Move``/``End``/``Cancel`` still receive ``TouchPoint``
    payloads. *active* holds the fingers currently down and *targets* the node
    id each one started on. *force*, *rotation* and *radiusX*/*radiusY* come
    from the Gdk axes the event carries (see :func:`_eventAxes`).
    """
    kind = _TOUCH_EVENTS.get(pointerKind)
    if kind is None:
        return None
    point = TouchPoint(
        identifier=pointerId,
        x=float(x),
        y=float(y),
        radius_x=radiusX,
        radius_y=radiusY,
        force=force,
        rotation_angle=rotation,
    )
    if kind == "touchstart":
        active[pointerId] = point
        targets[pointerId] = target
    elif kind == "touchmove":
        if pointerId not in active:
            return None
        active[pointerId] = point
    if kind in ("touchend", "touchcancel"):
        active.pop(pointerId, None)
        targets.pop(pointerId, None)
    return TouchEvent(
        kind,
        touches=tuple(active.values()),
        changed_touches=(point,),
        target_touches=tuple(
            item for identifier, item in active.items() if targets.get(identifier) == target
        ),
    )


def run(
    app: Element | Callable[[], Element],
    *,
    title: str = "Ruo",
    size: tuple[int, int] = (800, 600),
    watch: Path | None = None,
    styles: StyleSheet | Callable[[], StyleSheet] | None = None,
    initial: Element | Callable[[], Element] | None = None,
    decorated: bool = True,
    titlebar: Any | None = None,
    icon: str | Path | None = None,
    appId: str = "dev.ruo.gsk",
    reloadConfig: Callable[[], Any] | None = None,
    go: bool = True,
) -> None:
    """Render a Ruo tree as GPU-composited Gsk render nodes in a GTK window.

    *appId* names the GApplication instance: one running app per id. Dev
    launches give each project its own id so they can run side by side.
    """
    import gi

    from ruo_skia import SkiaBackend

    gi.require_version("Gtk", "4.0")
    gi.require_version("Gdk", "4.0")
    from gi.repository import Gdk, GLib, Gtk

    if icon is not None:
        _ensureDesktopEntry(appId, icon, title)
    ViewClass = _make_view_class()
    backend = SkiaBackend()
    # Layout must measure with the same engine that paints below (Pango), or
    # boxes sized for Skia metrics wrap differently once Pango draws them.
    Gtk.init()
    backend.textMeasurer = _pangoMeasurer(Gtk.Label())
    width, height = size
    state: dict[str, Any] = {
        "node": None,
        "root": None,
        "focused": None,
        "hovered": None,
        "selectionNode": None,
        "scrollX": 0.0,
        "scrollY": 0.0,
        "pointer": None,
        "dragging": None,
        "dragAnchor": None,
        "dragStart": None,
        "dragOver": None,
        "focusValue": None,
        "selectionStart": None,
        "selectionEnd": None,
        "devtools": False,
        "overlay": None,
        "errorMode": False,
        "webUrl": None,
        "go": go,
        "pairing": None,
        "capture": PointerCapture(),
        "captureNode": None,
        "captureOrigin": (0.0, 0.0),
        "buttons": 0,
        "pointerId": 1,
        "pointerType": "mouse",
        # Touch input arrives as pointer events; these keep the fingers down.
        "touches": {},
        "touchTargets": {},
        "touchIds": {},
        "touchSequence": 0,
        # Multi-touch is tracked from raw Gdk touch sequences: the click
        # gesture only ever normalizes one contact into a pointer.
        "multiTouches": {},
        "multiTouch": False,
        # High-level gestures recognized from the pointer/touch streams.
        "gestures": GestureDetector(),
        "gesturePath": None,
    }

    def currentStyles() -> StyleSheet:
        active = state.get("styles", styles)
        if active is None:
            return StyleSheet(classes={})
        return cast(StyleSheet, active() if callable(active) else active)

    def refreshConfig() -> None:
        """Re-read ruoconfig.py: styles and window title follow the file."""
        if reloadConfig is None:
            return
        try:
            config = reloadConfig()
        except Exception:
            import traceback

            traceback.print_exc()
            return
        previous = state.get("config")
        state["config"] = config
        state["styles"] = config.styles
        window = state.get("window")
        if window is not None:
            window.set_title(config.title)
            window.set_default_size(*config.size)
        if previous is None or (previous.title, previous.size) != (config.title, config.size):
            log("config reloaded")

    def mount(first: Element | None = None, reuse: bool = False) -> None:
        if not reuse:
            # A fresh tree replaces the old one: drop references to its nodes
            # (focus, selection, drag) so it can be freed.
            for name in (
                "focused",
                "hovered",
                "selectionNode",
                "selectionStart",
                "selectionEnd",
                "dragging",
                "dragAnchor",
                "dragStart",
            ):
                state[name] = None
            state["devtools"] = False
            state["overlay"] = None
            state["errorMode"] = False
            state["touches"].clear()
            state["touchTargets"].clear()
            state["touchIds"].clear()
            state["multiTouches"].clear()
            state["multiTouch"] = False
            state["gestures"].reset()
            state["gesturePath"] = None
            state["pointerType"] = "mouse"
            state["composing"] = False
        previousRoot = state.get("root")
        currentSize = previousRoot.size if isinstance(previousRoot, Root) else Size(width, height)
        if reuse and isinstance(previousRoot, Root) and state.get("node") is not None:
            # Hydration: render into the existing tree so host nodes are
            # matched and reused instead of recreated.
            root = previousRoot
            node = state["node"]
        else:
            node = backend.createInstance(
                "View", {"style": Style(width=currentSize.width, height=currentSize.height)}
            )
            root = Root(
                backend,
                node,
                size=currentSize,
                styles=currentStyles(),
            )
            # Async components resolve off-thread; idle callbacks are the
            # thread-safe way back into the GTK main loop.
            root.post = lambda callback: GLib.idle_add(callback)
        if state.get("errorMode") or state.get("busy"):
            # Only the error/loading overlay stays mounted until it is done.
            element = state["overlay"]
        else:
            element = first if first is not None else (app() if callable(app) else app)
            if state.get("overlay") is not None:
                element = View(children=[element, state["overlay"]])
        root.render(element)
        _styleTitleBar(state.get("window"), node)
        state["node"] = node
        state["root"] = root

    def safeMount(first: Element | None = None, reuse: bool = False) -> None:
        """Mount, or show the error overlay when rendering fails."""
        try:
            mount(first, reuse)
        except Exception:
            import traceback

            details = traceback.format_exc()
            message = details.strip().splitlines()[-1]
            state["overlay"] = ErrorOverlay(message, details, compact=width < 680)
            printError(message, details)
            state["errorMode"] = True
            state["devtools"] = False
            mount(None, reuse=False)

    def log(message: str) -> None:
        print(f"[ruo] {message}", file=sys.stderr, flush=True)

    def menu() -> None:
        """Expo-style command menu: key hints, printed once and on demand."""
        rows = [
            ("w", "open web"),
            ("a", "open Android (emulator or device)"),
            ("i", "open iOS (simulator or iPhone)"),
            ("d", "desktop window" + ("" if state.get("window") is None else " (focus)")),
            ("r", "reload"),
            ("s", "select element" + (" (on)" if state.get("selectMode") else "")),
            ("t", "devtools"),
            ("h", "show all commands"),
            ("q", "quit"),
        ]

        colors = sys.stderr.isatty() and os.environ.get("TERM", "") not in ("", "dumb")

        def keycap(key: str) -> str:
            return f"\x1b[1;36m{key}\x1b[0m" if colors else key

        lines = [""]
        for key, label in rows:
            lines.append(f"  \u203a Press {keycap(key)} \u2502 {label}")
        lines.append("")
        print("\n".join(lines), file=sys.stderr, flush=True)

    def urlLine(label: str, url: str) -> None:
        print(f"  {label:<8} {_link(url)}", file=sys.stderr, flush=True)

    def pairingUrl() -> str:
        """The one-time pairing URL of the running web server, or empty."""
        port = webPort()
        if not port:
            return ""
        address = f"ruo://{_lanAddress()}:{port}/go"
        pairing = state.get("pairing")
        return pairing.address(address) if pairing is not None else address

    def banner() -> None:
        """QR code, the URL of the last chosen target, and the command menu.

        The ``ruo://<machine>:<port>`` URL addresses the app itself (Ruo Go,
        Android, iOS); w switches the display to the web URL.
        """
        port = webPort()
        appUrl = f"ruo://{_lanAddress()}:{port}" if port else "ruo://app"
        if not state.get("go", True):
            state["target"] = "web"
        target = state.get("target") or "go"
        if target == "web" and state.get("webUrl"):
            shown, url = "web", str(state["webUrl"])
        elif target == "android":
            shown, url = "Android", appUrl
        elif target == "ios":
            shown, url = "iOS", appUrl
        else:
            shown, url = "Ruo Go", appUrl
        # The pairing QR opens /go: the token is redeemed once, then the app.
        qrUrl = url if target == "web" else (pairingUrl() or url)
        _printQr(qrUrl)
        urlLine(shown, url)
        menu()

    def webPort() -> str:
        """The port of the running web server, or empty."""
        url = str(state.get("webUrl") or "")
        return url.rsplit(":", 1)[-1].rstrip("/") if url else ""

    pendingDevices: list[tuple[str, list[Device]]] = []

    def openTarget(target: str, devices: list[Device], index: int | None = None) -> None:
        """Open the project URL on the chosen device, or the platform default."""
        device = devices[index] if index is not None else (devices[0] if devices else None)
        url = str(state.get("webUrl") or "")
        if not url:
            log("the web server is not running")
            return
        problem = launchTarget(target, url, device)
        if problem is None:
            log(f"opened {target} at {url}")
        else:
            # The tool's own error, then the next step. The QR stays one key
            # away (h) instead of flooding the terminal.
            log(f"{target}: {problem}")
            log(launchHint(target, devices))

    def command(key: str) -> None:
        """Expo-style development command, from the terminal or the dev bar."""
        key = key.lower()
        if pendingDevices:
            target, devices = pendingDevices.pop()
            if key.isdigit() and 1 <= int(key) <= len(devices):
                openTarget(target, devices, int(key) - 1)
                return
        if key == "r":
            reloadApp()
        elif key == "d":
            window = state.get("window")
            if window is not None:
                window.present()
        elif key == "t":
            toggleDevtools()
        elif key == "s":
            state["selectMode"] = not state.get("selectMode", False)
            log(f"select mode {'on' if state['selectMode'] else 'off'}")
            if state.get("devtools"):
                # Refresh the bar's label without closing the panel.
                overlay = state.get("overlay")
                state["overlay"] = None
                toggleDevtools()
                if overlay is not None and not state.get("devtools"):
                    toggleDevtools()
        elif key == "w":
            openWeb()
            state["target"] = "web"
            url = str(state.get("webUrl") or "")
            if url:
                urlLine("web", url)
            return
        elif key in ("a", "i"):
            target = "android" if key == "a" else "ios"
            state["target"] = target
            devices = androidDevices() if target == "android" else iosDevices()
            names = ", ".join(device.name for device in devices) or "none found"
            log(f"{target}: {names}")
            if len(devices) > 1:
                for number, device in enumerate(devices, 1):
                    log(f"{number}) {device.name}")
                log("press a number to choose the device")
                pendingDevices.append((target, devices))
            else:
                openTarget(target, devices)
            return
        elif key == "q":
            state["quit"] = True
            app = state.get("app")
            if app is not None:
                app.quit()
            return
        elif key in ("h", "?"):
            banner()
            return

    def openWeb(host: str = "0.0.0.0", stateKey: str = "webUrl") -> None:
        """Serve the same app over HTTP, in-process (press the key again for the URL)."""
        if state.get(stateKey):
            return
        pairing = None
        if state.get("go", True):
            pairing = PairingStore()
            state["pairing"] = pairing
        if pairing is None and host == "0.0.0.0":
            # No Ruo Go: the browser runs on this machine, keep it on loopback.
            host = "127.0.0.1"
        try:
            from ruo_web.server import serve
        except ImportError:
            log("web: install ruo-web to open the app in a browser")
            return
        import threading

        ready = threading.Event()

        def announce(url: str) -> None:
            state[stateKey] = url.replace("0.0.0.0", _lanAddress())
            ready.set()

        def work() -> None:
            try:
                serve(
                    app,
                    styles=styles,
                    port=0,
                    size=(width, height),
                    watch=watch,
                    host=host,
                    commands=False,
                    pairing=pairing,
                    onReady=announce,
                )
            except Exception as error:  # a busy port or a broken app must not kill the window
                log(f"web error: {error}")
                ready.set()

        threading.Thread(target=work, name="ruo-web", daemon=True).start()
        # Bind synchronously enough that the banner can show the real port.
        ready.wait(2.0)

    def hotReload() -> None:
        """HMR: apply the new code to the mounted tree, keeping its state.

        Unlike ``r`` (a full reload), the open screens, sheets and inputs keep
        their state: the new element tree renders into the live root, so
        matching instances and their hooks are reused. If the new code cannot
        render at all the error overlay shows, and if it cannot reuse the old
        state it falls back to a clean mount of the same code.
        """
        import traceback

        started = time.perf_counter()
        root = state.get("root")
        try:
            element = app() if callable(app) else app
        except Exception:
            details = traceback.format_exc()
            _showError(details)
            return
        if root is None:
            mount()
            return
        try:
            root.render(element)
        except Exception:
            # Valid code that cannot reuse the mounted state (hook order
            # changed, ...): remount it rather than leave a half tree.
            details = traceback.format_exc()
            print(details, file=sys.stderr, flush=True)
            refreshConfig()
            try:
                mount()
            except Exception:
                _showError(traceback.format_exc())
                return
            log("state reset (hooks changed)")
        current = state.get("view")
        if current is not None:
            current.node = state["node"]
            current.queue_draw()
        log(f"hot reloaded in {(time.perf_counter() - started) * 1000:.0f} ms")

    def _showError(details: str) -> None:
        """Show the error overlay (and the terminal block) for a failed render."""
        message = details.strip().splitlines()[-1]
        printError(message, details)
        state["overlay"] = ErrorOverlay(message, details, compact=width < 680)
        state["errorMode"] = True
        try:
            mount(None, reuse=False)
        except Exception:
            import traceback

            traceback.print_exc()
        current = state.get("view")
        if current is not None:
            current.node = state["node"]
            current.queue_draw()

    def reloadApp() -> None:
        """Reload with a loading state, like Expo's splash during a rebundle."""
        started = time.perf_counter()
        state["overlay"] = Reloading()
        state["busy"] = True
        # Paint the loading state first, then do the real mount on idle so
        # the frame actually reaches the screen.
        mount(reuse=True)
        current = state.get("view")
        if current is not None:
            current.node = state["node"]
            current.queue_draw()

        def finish() -> bool:
            state["busy"] = False
            state["overlay"] = None
            refreshConfig()
            try:
                mount()
            except Exception:
                import traceback

                details = traceback.format_exc()
                message = details.strip().splitlines()[-1]
                state["overlay"] = ErrorOverlay(message, details, compact=width < 680)
                printError(message, details)
                state["errorMode"] = True
                try:
                    mount(None, reuse=False)
                except Exception:
                    # The overlay itself failed: keep the terminal traceback.
                    traceback.print_exc()
            else:
                log(f"reloaded in {(time.perf_counter() - started) * 1000:.0f} ms")
            current = state.get("view")
            if current is not None:
                current.node = state["node"]
                current.queue_draw()
            return False

        GLib.idle_add(finish)

    def devBar() -> Element:
        return DevBar(
            onReload=lambda: command("r"),
            onSelect=lambda: command("s"),
            onInspector=lambda: command("d"),
            onQuit=lambda: command("q"),
            selecting=bool(state.get("selectMode")),
        )

    def toggleDevtools() -> None:
        if state.get("errorMode"):
            state["errorMode"] = False
            state["overlay"] = None
        elif state.get("devtools"):
            state["devtools"] = False
            state["overlay"] = None
        else:
            state["devtools"] = True
            state["overlay"] = (
                View(children=[DevTools(state["node"]), devBar()])
                if state.get("node") is not None
                else None
            )
        safeMount(reuse=True)
        if state.get("root") is not None:
            state["root"].scheduleUpdate()

    appElement: Element | None = None
    if initial is not None:
        initialElement: Element | None = initial() if callable(initial) else initial
    else:
        # Ruo paints the app's own frame first; nothing to declare in the app.
        appElement = app() if callable(app) else app
        initialElement = _shellElement(appElement)
    safeMount(initialElement)
    commands: queue.Queue[str] = queue.Queue()

    def onActivate(application: Gtk.Application) -> None:
        window = Gtk.ApplicationWindow(application=application, title=title)
        window.set_default_size(width, height)
        state["window"] = window
        # Default surface color is the GTK theme's, so unpainted areas are not
        # transparent on Wayland.
        window.add_css_class("background")
        if titlebar is not None:
            window.set_titlebar(titlebar)
        if not decorated:
            window.set_decorated(False)
        view = ViewClass()
        view.backend = backend
        state["view"] = view
        view.node = state["node"]
        view.set_hexpand(True)
        view.set_vexpand(True)

        def blinkCaret() -> bool:
            current = state.get("focused")
            if current is not None and current.kind == "Input":
                current.props["_caret"] = not bool(current.props.get("_caret", True))
                view.queue_draw()
            return True

        state["caretTimer"] = GLib.timeout_add(530, blinkCaret)

        def clearRenderedSelection() -> None:
            applyTextSelection(None, None)

        def textPointAt(x: float, y: float) -> tuple[Any, int] | None:
            """The selectable text under the pointer and the index inside it."""
            node = state.get("node")
            if node is None:
                return None
            painter = Painter(view, state["scrollY"], state["scrollX"])
            for item in reversed(_hit(node, x + state["scrollX"], y + state["scrollY"])):
                if _textSelectable(item):
                    return item, painter._textIndexAt(
                        item, x + state["scrollX"], y + state["scrollY"]
                    )
            return None

        def nearestTextPoint(x: float, y: float) -> tuple[Any, int] | None:
            """The text point under the pointer, or the document edge it passed."""
            point = textPointAt(x, y)
            if point is not None:
                return point
            node = state.get("node")
            nodes = _selectableTexts(node) if node is not None else []
            if not nodes:
                return None
            docY = y + state["scrollY"]
            firstFrame = getattr(nodes[0], "frame", None)
            last = nodes[-1]
            lastFrame = getattr(last, "frame", None)
            if firstFrame is not None and docY < firstFrame.y:
                return (nodes[0], 0)
            if lastFrame is not None and docY > lastFrame.y + lastFrame.height:
                return (last, len(_renderedText(last)))
            return None

        def applyTextSelection(start: tuple[Any, int] | None, end: tuple[Any, int] | None) -> None:
            """Select the text between two points, across every Text between them."""
            node = state.get("node")
            nodes = _selectableTexts(node) if node is not None else []
            spans = (
                _selectionRanges(nodes, start, end) if start is not None and end is not None else []
            )
            if (
                start is not None
                and end is not None
                and not spans
                and (start[0] is not end[0] or start[1] != end[1])
            ):
                # An endpoint vanished in a re-render: keep the last good
                # selection rather than dropping it.
                return
            for item in nodes:
                item.props["_selectionAnchor"] = 0
                item.props["_selectionFocus"] = 0
            state["selectionNode"] = None
            state["selectionStart"] = start
            state["selectionEnd"] = end
            if start is None or end is None:
                return
            for item, lower, upper in spans:
                item.props["_selectionAnchor"] = lower
                item.props["_selectionFocus"] = upper
            if spans:
                state["selectionNode"] = end[0]

        def selectedText() -> str:
            node = state.get("node")
            nodes = _selectableTexts(node) if node is not None else []
            parts: list[str] = []
            for item in nodes:
                text = _renderedText(item)
                lower = max(0, min(int(item.props.get("_selectionAnchor", 0)), len(text)))
                upper = max(0, min(int(item.props.get("_selectionFocus", lower)), len(text)))
                if lower < upper:
                    parts.append(text[lower:upper])
            return "\n".join(parts)

        def setFocus(target: Any, *, visible: bool) -> None:
            """Move focus, updating the internal props the painters read."""
            previous = state.get("focused")
            if previous is target and target is not None:
                if visible:
                    target.props["_focusVisible"] = True
                view.queue_draw()
                return
            previousId = str(id(previous)) if previous is not None else None
            targetId = str(id(target)) if target is not None else None
            if previous is not None:
                if previous.kind == "Input":
                    value = str(previous.props.get("value", ""))
                    if value != state.get("focusValue"):
                        dispatchEvent(InputEvent("change", data=value), nodePath(previous))
                previous.props["_focused"] = False
                previous.props["_focusVisible"] = False
                previous.props["_caret"] = True
                handler = previous.props.get("onFocus")
                if callable(handler):
                    handler(False)
                for kind in ("blur", "focusout"):
                    dispatchEvent(
                        FocusEvent(kind, related_target=targetId),
                        nodePath(previous),
                    )
            state["focused"] = target
            view._ruoFocusedNode = target
            if target is not None:
                target.props["_focused"] = True
                target.props["_focusVisible"] = visible
                target.props["_caret"] = True
                state["focusValue"] = (
                    str(target.props.get("value", "")) if target.kind == "Input" else None
                )
                handler = target.props.get("onFocus")
                if callable(handler):
                    handler(True)
                for kind in ("focus", "focusin"):
                    dispatchEvent(
                        FocusEvent(kind, related_target=previousId),
                        nodePath(target),
                    )
            announce(target)
            view.queue_draw()

        def announce(target: Any) -> None:
            """Expose the focused node to ATK (screen readers read it).

            The view's own accessible label summarizes the node; the full
            semantic tree is mirrored by the accessible children.
            """
            from ruo.a11y import semanticsOf

            if target is None:
                view.update_property([Gtk.AccessibleProperty.LABEL], [title])
                return
            semantics = semanticsOf(target.kind, target.props, getattr(target, "children", ()))
            label = semantics.label if semantics is not None else None
            parts = [label or str(target.kind)]
            if semantics is not None:
                parts[0] = f"{label or target.kind} ({semantics.role})"
                if semantics.value:
                    parts.append(semantics.value)
            view.update_property(
                [Gtk.AccessibleProperty.LABEL],
                [" : ".join(parts)],
            )

        def nodePath(item: Any) -> list[str]:
            """Target-first path of a node, as the runtime dispatch expects."""
            path: list[str] = []
            current = item
            while current is not None:
                path.append(str(id(current)))
                current = current.parent
            return path

        def dispatchEvent(event: Any, path: list[str]) -> Any:
            root = state.get("root")
            if root is None or not path:
                return None
            return root.dispatch(event, path)

        def pointerTypeOf(gesture: Any) -> str:
            """DOM pointerType: touch screens are normalized to pointers by GTK."""
            with contextlib.suppress(Exception):
                device = gesture.get_device()
                if device is not None and device.get_source() == Gdk.InputSource.TOUCHSCREEN:
                    return "touch"
            return "mouse"

        def sequenceId(sequence: Any) -> int:
            """Stable touch identifier for one Gdk event sequence."""
            ids: dict[int, int] = state["touchIds"]
            key = id(sequence)
            if key not in ids:
                state["touchSequence"] += 1
                ids[key] = state["touchSequence"]
            return ids[key]

        def touchPointerId(gesture: Any) -> int:
            """Stable touch identifier for one GTK event sequence."""
            sequence = None
            with contextlib.suppress(Exception):
                sequence = gesture.get_current_sequence()
            if sequence is None:
                return 1
            return sequenceId(sequence)

        def releaseTouchId(gesture: Any) -> None:
            with contextlib.suppress(Exception):
                sequence = gesture.get_current_sequence()
                if sequence is not None:
                    state["touchIds"].pop(id(sequence), None)

        def feedGestures(event: Any, item: Any) -> None:
            """Recognize gestures in *event* and dispatch them where they began."""
            if state.get("gesturePath") is None:
                state["gesturePath"] = nodePath(item)
            path = state.get("gesturePath") or nodePath(item)
            for gesture in state["gestures"].feed(event):
                dispatchEvent(gesture, path)
            if not state["gestures"].active:
                state["gesturePath"] = None

        def sendTouch(
            pointerKind: str,
            item: Any,
            x: float,
            y: float,
            source: Any = None,
        ) -> None:
            """Dispatch the legacy touch event matching a touch pointer event."""
            if state.get("multiTouch"):
                # Raw touch sequences own the fingers during a multi-touch
                # gesture; the click gesture only tracks one of them.
                return
            axes: dict[str, float] = {}
            with contextlib.suppress(Exception):
                getter = getattr(source, "get_last_event", None) or getattr(
                    source, "get_current_event", None
                )
                event = getter() if getter is not None else None
                if event is not None:
                    axes = _eventAxes(event)
            event = _touchEvent(
                pointerKind,
                state["pointerId"],
                x,
                y,
                state["touches"],
                state["touchTargets"],
                str(id(item)),
                force=axes.get("force", 0.5),
                rotation=axes.get("rotation", 0.0),
                radiusX=axes.get("radiusX", 0.0),
                radiusY=axes.get("radiusY", 0.0),
            )
            if event is not None:
                dispatchEvent(event, nodePath(item))
                feedGestures(event, item)

        def sendPointer(
            kind: str,
            item: Any,
            x: float,
            y: float,
            button: int,
            buttons: int,
            detail: int = 0,
            pointerType: str = "mouse",
            source: Any = None,
        ) -> None:
            """Dispatch a pointer event and its DOM mouse/touch counterpart."""
            path = nodePath(item)
            pointerId = state["pointerId"]
            pointer = PointerEvent(
                kind,
                x=x,
                y=y,
                button=button,
                buttons=buttons,
                pointer_id=pointerId,
                pointer_type=pointerType,
            )
            if pointerType != "touch" and kind in ("pointermove", "pointerdown", "pointerup"):
                # Boundary events (over/out/enter/leave) precede the move itself.
                previous = state.get("hoverPath") or []
                state["hoverPath"] = path
                for hover, hoverPath in hoverEvents(pointer, previous, path):
                    dispatchEvent(hover, hoverPath)
            dispatchEvent(pointer, path)
            if pointerType == "touch":
                sendTouch(kind, item, x, y, source)
                return
            feedGestures(pointer, item)
            mouse = {
                "pointerdown": "mousedown",
                "pointermove": "mousemove",
                "pointerup": "mouseup",
            }.get(kind)
            if mouse is not None:
                dispatchEvent(
                    MouseEvent(
                        mouse,
                        x=x,
                        y=y,
                        button=button,
                        buttons=buttons,
                        pointer_id=pointerId,
                        pointer_type=pointerType,
                        detail=detail,
                    ),
                    path,
                )

        def sendKey(kind: str, keyval: int, mods: int) -> Any:
            """Dispatch a DOM keyboard event; key/code come from GDK's keyval."""
            name = Gdk.keyval_name(keyval) or ""
            key = name
            if len(name) == 1 and name.isalpha():
                key = name.upper() if mods & Gdk.ModifierType.SHIFT_MASK else name.lower()
            code = f"Key{name.upper()}" if len(name) == 1 and name.isalpha() else name
            modifiers: set[str] = set()
            if mods & Gdk.ModifierType.CONTROL_MASK:
                modifiers.add("Control")
            if mods & Gdk.ModifierType.SHIFT_MASK:
                modifiers.add("Shift")
            if mods & Gdk.ModifierType.ALT_MASK:
                modifiers.add("Alt")
            if mods & (Gdk.ModifierType.META_MASK | Gdk.ModifierType.SUPER_MASK):
                modifiers.add("Meta")
            focused = state.get("focused")
            item = focused if focused is not None else state.get("node")
            path = nodePath(item) if item is not None else []
            return dispatchEvent(
                KeyboardEvent(
                    kind,
                    key=key,
                    code=code,
                    modifiers=frozenset(modifiers),
                ),
                path,
            )

        def onClick(gesture: Any, pressCount: int, x: float, y: float) -> None:
            node = state["node"]
            if node is None:
                return
            docX = x + state["scrollX"]
            docY = y + state["scrollY"]
            points = _hitPoints(node, docX, docY)
            hits = [item for item, _, _ in points]
            # A press focuses the control under the pointer; the ring only
            # shows for keyboard focus, but a text input still gets its caret.
            target = next((h for h in reversed(hits) if _focusable(h)), None)
            setFocus(target, visible=False)
            inputNode = next((h for h in reversed(hits) if h.kind == "Input"), None)
            if inputNode is not None:
                painter = Painter(view, state["scrollY"], state["scrollX"])
                inputStyle = painter._style(inputNode)
                if inputNode.frame is not None:
                    index = painter._textInputIndexAt(
                        inputNode,
                        inputStyle,
                        inputNode.frame,
                        x + state["scrollX"],
                        y + state["scrollY"],
                    )
                    inputNode.props["_caretIndex"] = index
                    inputNode.props["_selectionAnchor"] = index
                state["dragging"] = inputNode
            rendered = next((item for item in reversed(hits) if _textSelectable(item)), None)
            shift = False
            with contextlib.suppress(Exception):
                shift = bool(gesture.get_current_event_state() & Gdk.ModifierType.SHIFT_MASK)
            point = None
            if rendered is not None:
                point = (
                    rendered,
                    Painter(view, state["scrollY"], state["scrollX"])._textIndexAt(
                        rendered, x + state["scrollX"], y + state["scrollY"]
                    ),
                )
            if rendered is not None and point is not None:
                style = rendered.props.get("style")
                userSelect = (
                    style.userSelect if isinstance(style, Style) and style.userSelect else "auto"
                ).lower()
                anchor = state.get("selectionStart") if shift else None
                if userSelect == "all":
                    applyTextSelection((rendered, 0), (rendered, len(_renderedText(rendered))))
                elif pressCount == 2:
                    lower, upper = _wordRange(_renderedText(rendered), point[1])
                    applyTextSelection((rendered, lower), (rendered, upper))
                elif anchor is not None:
                    applyTextSelection(anchor, point)
                else:
                    applyTextSelection(point, point)
            else:
                applyTextSelection(None, None)
            state["dragging"] = rendered if rendered is not None else inputNode
            state["dragAnchor"] = state.get("selectionStart")
            gtkButton = 1
            with contextlib.suppress(Exception):
                gtkButton = int(gesture.get_current_button())
            button = {1: 0, 2: 1, 3: 2}.get(gtkButton, max(gtkButton - 1, 0))
            mask = {0: 1, 1: 4, 2: 2}.get(button, 0)
            if points:
                item, localX, localY = points[-1]
                state["buttons"] = mask
                pointerType = pointerTypeOf(gesture)
                state["pointerType"] = pointerType
                state["pointerId"] = touchPointerId(gesture) if pointerType == "touch" else 1
                pointerId = state["pointerId"]
                state["capture"].press(pointerId, nodePath(item))
                state["captureNode"] = item
                state["captureOrigin"] = (docX - localX, docY - localY)
                sendPointer(
                    "pointerdown",
                    item,
                    localX,
                    localY,
                    button,
                    mask,
                    pointerType=pointerType,
                    source=gesture,
                )
                if button == 2:
                    dispatchEvent(
                        MouseEvent(
                            "contextmenu",
                            x=localX,
                            y=localY,
                            button=button,
                            buttons=mask,
                        ),
                        nodePath(item),
                    )
                if pressCount == 2:
                    dispatchEvent(
                        MouseEvent(
                            "dblclick",
                            x=localX,
                            y=localY,
                            button=button,
                            buttons=mask,
                            detail=pressCount,
                        ),
                        nodePath(item),
                    )
            for item in reversed(hits):
                # The secondary button opens the context menu instead of pressing.
                if button == 2:
                    break
                handler = item.props.get("onPress")
                if callable(handler):
                    view._ruoPressedNode = item
                    try:
                        handler()
                    finally:
                        view._ruoPressedNode = None
                    break
                if item.kind == "Link" and item.props.get("href"):
                    href = str(item.props["href"])
                    if href:
                        try:
                            from gi.repository import Gio

                            Gio.AppInfo.launch_default_for_uri(href, None)
                        except Exception:
                            # A renderer press handler remains available even if
                            # no desktop URI handler is installed.
                            pass
                    break
            view.queue_draw()

        def applyIme(kind: str, text: str) -> None:
            """Route an IMContext signal as composition events then input."""
            focused = state.get("focused")
            composing, events = _imeEvents(kind, text, bool(state.get("composing")))
            state["composing"] = composing
            editable = focused if focused is not None and focused.kind == "Input" else None
            if kind == "commit" and editable is not None:
                # The committed text is in the value before compositionend
                # listeners run, like in the DOM.
                editable.props["_preedit"] = ""
                if text:
                    _editInput(editable, 0, text=text)
            path = nodePath(focused) if focused is not None else None
            for eventType, data in events:
                if editable is not None and eventType == "compositionupdate":
                    editable.props["_preedit"] = data
                elif editable is not None and eventType != "input":
                    editable.props["_preedit"] = ""
                if path is None:
                    continue
                if eventType == "input":
                    dispatchEvent(
                        InputEvent("input", data=data, input_type="insertCompositionText"),
                        path,
                    )
                else:
                    dispatchEvent(CompositionEvent(eventType, data=data), path)
            view.queue_draw()

        def applyImeCommit(text: str) -> None:
            """Composed text (é, CJK...) replaces the preedit."""
            applyIme("commit", text)

        def applyImePreedit(text: str) -> None:
            """The composition in progress is shown, not inserted yet."""
            applyIme("preedit", text)

        state["ime"] = _Ime(view, applyImeCommit, applyImePreedit)

        def onKey(_controller: Any, keyval: int, _keycode: int, mods: int) -> bool:
            pressed = sendKey("keydown", keyval, mods)
            if pressed is not None and pressed.default_prevented:
                return True
            focused = state.get("focused")
            keyName = _keyName(keyval)
            if (
                keyName is not None
                and focused is not None
                and getattr(focused, "kind", "") != "Input"
                and _dispatchKey(focused, keyName)
            ):
                return True
            if keyval in (Gdk.KEY_Tab, Gdk.KEY_ISO_Left_Tab):
                node = state.get("node")
                order = _focusOrder(node) if node is not None else []
                if not order:
                    return False
                shift = bool(mods & Gdk.ModifierType.SHIFT_MASK) or keyval == Gdk.KEY_ISO_Left_Tab
                current = state.get("focused")
                if current in order:
                    index = order.index(current)
                    target = order[(index + (-1 if shift else 1)) % len(order)]
                else:
                    target = order[-1] if shift else order[0]
                setFocus(target, visible=True)
                return True
            ime = state.get("ime")
            if ime is not None:
                event = None
                with contextlib.suppress(Exception):
                    event = _controller.get_current_event()
                # The input method composes dead keys and CJK before we see
                # the text; it consumes the event while composing.
                if event is not None and ime.filter(event):
                    return True
            focused = state.get("focused")
            if (
                focused is not None
                and focused.kind != "Input"
                and keyval in (Gdk.KEY_Return, Gdk.KEY_KP_Enter, Gdk.KEY_space)
            ):
                handler = focused.props.get("onPress")
                if callable(handler):
                    handler()
                    return True
            selectionNode = state.get("selectionNode")
            shortcutMods = bool(mods & (Gdk.ModifierType.CONTROL_MASK | Gdk.ModifierType.META_MASK))
            display = Gdk.Display.get_default()
            clipboard = display.get_clipboard() if display is not None else None

            def readClipboard(callback: Callable[[str], None]) -> None:
                _readClipboardText(clipboard, callback)

            clipboardKind = {
                Gdk.KEY_c: "copy",
                Gdk.KEY_C: "copy",
                Gdk.KEY_x: "cut",
                Gdk.KEY_X: "cut",
                Gdk.KEY_v: "paste",
                Gdk.KEY_V: "paste",
            }.get(keyval)
            if shortcutMods and clipboardKind is not None:
                target = focused if focused is not None else selectionNode
                if target is not None:
                    if (
                        clipboardKind == "paste"
                        and not (focused is not None and focused.kind == "Input")
                        and callable(target.props.get("onPaste"))
                    ):
                        # The system text arrives asynchronously: read it, then
                        # dispatch one paste carrying it (the app falls back to
                        # its own clipboard when the text is empty).
                        def pasted(text: str, target: Any = target) -> None:
                            dispatchEvent(ClipboardEvent("paste", data=text), nodePath(target))
                            view.queue_draw()

                        readClipboard(pasted)
                        return True
                    result = dispatchEvent(
                        ClipboardEvent(
                            clipboardKind,
                            data="" if clipboardKind == "paste" else selectedText(),
                        ),
                        nodePath(target),
                    )
                    if result is not None and result.default_prevented:
                        return True
                    if (
                        result is not None
                        and result.calls
                        and clipboardKind in ("copy", "cut")
                        and not (focused is not None and focused.kind == "Input")
                    ):
                        # The app handled copy/cut: put its selection on the
                        # system clipboard, the DOM's own copy would be empty.
                        copied = selectedText()
                        display = Gdk.Display.get_default()
                        if copied and display is not None:
                            setter = _clipboardText(display.get_clipboard())
                            if setter is not None:
                                setter(copied)
            if (
                bool(mods & (Gdk.ModifierType.CONTROL_MASK | Gdk.ModifierType.META_MASK))
                and keyval in (Gdk.KEY_a, Gdk.KEY_A)
                and not (focused is not None and focused.kind == "Input")
                and not _textSelectable(selectionNode)
            ):
                # Select-all works without a previous selection, like a browser.
                node = state.get("node")
                every = _selectableTexts(node) if node is not None else []
                if every:
                    lastText = _renderedText(every[-1])
                    applyTextSelection((every[0], 0), (every[-1], len(lastText)))
                    view.queue_draw()
                    return True
            if _textSelectable(selectionNode):
                text = _renderedText(selectionNode)
                length = len(text)
                anchor = int(selectionNode.props.get("_selectionAnchor", 0))
                focus = int(selectionNode.props.get("_selectionFocus", anchor))
                anchor = max(0, min(anchor, length))
                focus = max(0, min(focus, length))
                shift = bool(mods & Gdk.ModifierType.SHIFT_MASK)
                shortcut = bool(mods & (Gdk.ModifierType.CONTROL_MASK | Gdk.ModifierType.META_MASK))
                if shortcut and keyval in (Gdk.KEY_a, Gdk.KEY_A):
                    node = state.get("node")
                    every = _selectableTexts(node) if node is not None else []
                    if every:
                        lastText = _renderedText(every[-1])
                        applyTextSelection((every[0], 0), (every[-1], len(lastText)))
                    view.queue_draw()
                    return True
                if shortcut and keyval in (Gdk.KEY_c, Gdk.KEY_C):
                    selected = selectedText()
                    if selected:
                        display = Gdk.Display.get_default()
                        if display is not None:
                            setter = _clipboardText(display.get_clipboard())
                            if setter is not None:
                                setter(selected)
                    return True
                if keyval == Gdk.KEY_Left:
                    focus = max(focus - 1, 0)
                    if not shift:
                        anchor = focus
                    selectionNode.props["_selectionAnchor"] = anchor
                    selectionNode.props["_selectionFocus"] = focus
                    view.queue_draw()
                    return True
                if keyval == Gdk.KEY_Right:
                    focus = min(focus + 1, length)
                    if not shift:
                        anchor = focus
                    selectionNode.props["_selectionAnchor"] = anchor
                    selectionNode.props["_selectionFocus"] = focus
                    view.queue_draw()
                    return True
                if keyval == Gdk.KEY_Home:
                    focus = 0
                    if not shift:
                        anchor = focus
                    selectionNode.props["_selectionAnchor"] = anchor
                    selectionNode.props["_selectionFocus"] = focus
                    view.queue_draw()
                    return True
                if keyval == Gdk.KEY_End:
                    focus = length
                    if not shift:
                        anchor = focus
                    selectionNode.props["_selectionAnchor"] = anchor
                    selectionNode.props["_selectionFocus"] = focus
                    view.queue_draw()
                    return True
                if keyval == Gdk.KEY_Escape:
                    clearRenderedSelection()
                    view.queue_draw()
                    return True
            focused = state.get("focused")
            if focused is None or focused.kind != "Input":
                return False
            uni = Gdk.keyval_to_unicode(keyval)
            handled = _editInput(
                focused,
                keyval,
                shift=bool(mods & Gdk.ModifierType.SHIFT_MASK),
                shortcut=bool(mods & (Gdk.ModifierType.CONTROL_MASK | Gdk.ModifierType.META_MASK)),
                text=chr(uni) if uni else "",
                setClipboard=_clipboardText(clipboard),
                readClipboard=readClipboard,
            )
            if handled:
                dispatchEvent(
                    InputEvent(
                        "input",
                        data=str(focused.props.get("value", "")),
                        input_type="insertText",
                    ),
                    nodePath(focused),
                )
                view.queue_draw()
            return handled

        def onMotion(_controller: Any, x: float, y: float) -> None:
            node = state["node"]
            if node is None:
                return
            state["pointer"] = (x, y)
            docX = x + state["scrollX"]
            docY = y + state["scrollY"]
            captured = state.get("captureNode")
            if captured is not None:
                # Captured moves may leave the node: the origin recorded at
                # press keeps local coordinates meaningful.
                origin = state.get("captureOrigin") or (0.0, 0.0)
                sendPointer(
                    "pointermove",
                    captured,
                    docX - origin[0],
                    docY - origin[1],
                    0,
                    state["buttons"],
                    pointerType=state.get("pointerType", "mouse"),
                    source=_controller,
                )
            else:
                movePoints = _hitPoints(node, docX, docY)
                if movePoints:
                    item, localX, localY = movePoints[-1]
                    sendPointer(
                        "pointermove",
                        item,
                        localX,
                        localY,
                        0,
                        state["buttons"],
                        pointerType=state.get("pointerType", "mouse"),
                        source=_controller,
                    )
            painter = Painter(view, state["scrollY"], state["scrollX"])
            dragging = state.get("dragging")
            if dragging is not None:
                # dragging is only set between press and release, so no
                # button-state query is needed (some backends report none).
                if dragging.kind == "Input" and dragging.frame is not None:
                    dragging.props["_caretIndex"] = painter._textInputIndexAt(
                        dragging,
                        painter._style(dragging),
                        dragging.frame,
                        x + state["scrollX"],
                        y + state["scrollY"],
                    )
                elif _textSelectable(dragging):
                    anchor = state.get("dragAnchor")
                    point = nearestTextPoint(x, y)
                    if anchor is not None and point is not None:
                        applyTextSelection(anchor, point)
                view.queue_draw()
                return
            target = None
            cursor = "default"
            for item in reversed(_hit(node, x + state["scrollX"], y + state["scrollY"])):
                # An explicit (or inherited) cursor wins, like CSS.
                itemStyle = item.props.get("style")
                declared = itemStyle.cursor if isinstance(itemStyle, Style) else None
                if declared:
                    target, cursor = item, str(declared)
                    break
                if item.kind == "Input" or _textSelectable(item):
                    # Like the web: the I-beam over text, even inside a
                    # pressable container.
                    target, cursor = item, "text"
                    break
                if callable(item.props.get("onPress")) or callable(item.props.get("onHover")):
                    target, cursor = item, "pointer"
                    break
                if item.kind == "Link" and item.props.get("href"):
                    target, cursor = item, "pointer"
                    break
            if target is not None:
                cursor = _cursorFor(painter._style(target), cursor)
            with contextlib.suppress(Exception):
                view.set_cursor_from_name(cursor)
            if target is state.get("hovered"):
                return
            previous = state.get("hovered")
            if previous is not None and callable(previous.props.get("onHover")):
                previous.props["onHover"](False)
            state["hovered"] = target
            view._ruoHoveredNode = target
            if target is not None and callable(target.props.get("onHover")):
                target.props["onHover"](True)
            view.queue_draw()

        def onReleased(gesture: Any, _pressCount: int, x: float, y: float) -> None:
            state["dragging"] = None
            item = state.get("captureNode")
            if item is None:
                return
            origin = state.get("captureOrigin") or (0.0, 0.0)
            localX = x + state["scrollX"] - origin[0]
            localY = y + state["scrollY"] - origin[1]
            pointerId = state["pointerId"]
            pointerType = state.get("pointerType", "mouse")
            path = state["capture"].route(pointerId, nodePath(item))
            pointer = PointerEvent(
                "pointerup",
                x=localX,
                y=localY,
                button=0,
                buttons=0,
                pointer_id=pointerId,
                pointer_type=pointerType,
            )
            dispatchEvent(pointer, path)
            if pointerType == "touch":
                sendTouch("pointerup", item, localX, localY, gesture)
                releaseTouchId(gesture)
            else:
                feedGestures(pointer, item)
                dispatchEvent(
                    MouseEvent(
                        "mouseup",
                        x=localX,
                        y=localY,
                        button=0,
                        buttons=0,
                        pointer_id=pointerId,
                        pointer_type=pointerType,
                    ),
                    path,
                )
            state["capture"].release(pointerId)
            state["captureNode"] = None
            state["buttons"] = 0
            state["pointerType"] = "mouse"

        def onCancel(gesture: Any, _sequence: Any = None) -> None:
            item = state.get("captureNode")
            if item is None:
                return
            pointerId = state["pointerId"]
            pointerType = state.get("pointerType", "mouse")
            pointer = PointerEvent("pointercancel", pointer_id=pointerId, pointer_type=pointerType)
            dispatchEvent(pointer, nodePath(item))
            if pointerType == "touch":
                sendTouch("pointercancel", item, 0.0, 0.0, gesture)
                releaseTouchId(gesture)
            else:
                feedGestures(pointer, item)
            state["capture"].release(pointerId)
            state["captureNode"] = None
            state["buttons"] = 0
            state["pointerType"] = "mouse"

        click = Gtk.GestureClick()
        click.connect("pressed", onClick)
        click.connect("released", onReleased)
        with contextlib.suppress(Exception):
            click.connect("cancel", onCancel)
        view.add_controller(click)

        # A drag gesture drives the selection too: motion events are not
        # guaranteed once the click gesture holds the pointer sequence.
        drag = Gtk.GestureDrag()

        def onDragBegin(_gesture: Any, startX: float, startY: float) -> None:
            state["dragStart"] = (startX, startY)
            node = state["node"]
            handler = None
            if node is not None:
                handler = _dragHandler(
                    _hit(node, startX + state["scrollX"], startY + state["scrollY"])
                )
            state["dragHandler"] = handler
            if handler is not None and callable(handler.props.get("onDragStart")):
                handler.props["onDragStart"](startX + state["scrollX"], startY + state["scrollY"])
            if handler is not None:
                dispatchEvent(
                    DragEvent("dragstart", x=startX, y=startY),
                    nodePath(handler),
                )

        def dragPathAt(x: float, y: float) -> list[str] | None:
            node = state["node"]
            if node is None:
                return None
            hits = _hit(node, x + state["scrollX"], y + state["scrollY"])
            return nodePath(hits[-1]) if hits else None

        def onDragUpdate(_gesture: Any, offsetX: float, offsetY: float) -> None:
            handler = state.get("dragHandler")
            if handler is not None:
                if callable(handler.props.get("onDrag")):
                    handler.props["onDrag"](offsetX, offsetY)
                start = state.get("dragStart") or (0.0, 0.0)
                x = start[0] + offsetX
                y = start[1] + offsetY
                dispatchEvent(DragEvent("drag", x=x, y=y), nodePath(handler))
                over = state.get("dragOver")
                path = dragPathAt(x, y)
                if path is not None and path != over:
                    if over is not None:
                        dispatchEvent(DragEvent("dragleave"), over)
                    dispatchEvent(DragEvent("dragenter", x=x, y=y), path)
                    state["dragOver"] = path
                if path is not None:
                    dispatchEvent(DragEvent("dragover", x=x, y=y), path)
                view.queue_draw()
                return
            start = state.get("dragStart")
            dragging = state.get("dragging")
            anchor = state.get("dragAnchor")
            if start is None or dragging is None or anchor is None:
                return
            x = start[0] + offsetX
            y = start[1] + offsetY
            painter = Painter(view, state["scrollY"], state["scrollX"])
            if dragging.kind == "Input" and dragging.frame is not None:
                dragging.props["_caretIndex"] = painter._textInputIndexAt(
                    dragging,
                    painter._style(dragging),
                    dragging.frame,
                    x + state["scrollX"],
                    y + state["scrollY"],
                )
            elif _textSelectable(dragging):
                point = nearestTextPoint(x, y)
                if point is not None:
                    applyTextSelection(anchor, point)
            view.queue_draw()

        def onDragEnd(_gesture: Any, _offsetX: float, _offsetY: float) -> None:
            handler = state.get("dragHandler")
            state["dragHandler"] = None
            if handler is not None and callable(handler.props.get("onDragEnd")):
                handler.props["onDragEnd"]()
            over = state.get("dragOver")
            if over is not None:
                dispatchEvent(DragEvent("drop"), over)
            if handler is not None:
                dispatchEvent(DragEvent("dragend"), nodePath(handler))
            state["dragOver"] = None
            state["dragging"] = None
            state["dragStart"] = None

        drag.connect("drag-begin", onDragBegin)
        drag.connect("drag-update", onDragUpdate)
        drag.connect("drag-end", onDragEnd)
        view.add_controller(drag)
        key = Gtk.EventControllerKey()
        key.connect("key-pressed", onKey)

        def onKeyReleased(_controller: Any, keyval: int, _keycode: int, mods: int) -> bool:
            sendKey("keyup", keyval, mods)
            return False

        key.connect("key-released", onKeyReleased)
        window.add_controller(key)

        def onMotionLeave(_controller: Any) -> None:
            """The pointer left the view: leave every hovered node, like the DOM."""
            previous = state.get("hoverPath") or []
            state["hoverPath"] = []
            for hover, hoverPath in hoverEvents(PointerEvent("pointermove"), previous, []):
                dispatchEvent(hover, hoverPath)
            hovered = state.get("hovered")
            state["hovered"] = None
            view._ruoHoveredNode = None
            if hovered is not None and callable(hovered.props.get("onHover")):
                hovered.props["onHover"](False)
            view.queue_draw()

        motion = Gtk.EventControllerMotion()
        motion.connect("motion", onMotion)
        motion.connect("leave", onMotionLeave)
        view.add_controller(motion)

        def hitItem(x: float, y: float) -> Any:
            node = state["node"]
            if node is None:
                return None
            hits = _hit(node, x + state["scrollX"], y + state["scrollY"])
            return hits[-1] if hits else None

        def onLegacyTouch(_controller: Any, event: Any) -> bool:
            """Track every raw Gdk touch sequence: multi-touch and axes.

            A single finger keeps using the click gesture path (press, capture,
            legacy touch events); once a second finger lands the raw sequences
            own the touch events so every finger is reported at once, with the
            pressure/rotation axes the event carries.
            """
            # GTK sends a null event for some cross-device legacy events.
            if event is None:
                return False
            kinds = {
                Gdk.EventType.TOUCH_BEGIN: "touchstart",
                Gdk.EventType.TOUCH_UPDATE: "touchmove",
                Gdk.EventType.TOUCH_END: "touchend",
                Gdk.EventType.TOUCH_CANCEL: "touchcancel",
            }
            kind = kinds.get(event.get_event_type())
            if kind is None:
                return False
            sequence = event.get_event_sequence()
            if sequence is None:
                return False
            found, x, y = event.get_position()
            if not found:
                return False
            identifier = sequenceId(sequence)
            axes = _eventAxes(event)
            point = TouchPoint(
                identifier=identifier,
                x=float(x),
                y=float(y),
                force=axes.get("force", 0.5),
                rotation_angle=axes.get("rotation", 0.0),
                radius_x=axes.get("radiusX", 0.0),
                radius_y=axes.get("radiusY", 0.0),
            )
            active: dict[int, TouchPoint] = state["multiTouches"]
            item = hitItem(x, y)
            if kind == "touchstart":
                active[identifier] = point
                if item is not None:
                    state["touchTargets"][identifier] = str(id(item))
                if len(active) >= 2:
                    state["multiTouch"] = True
            elif identifier in active:
                if kind == "touchmove":
                    active[identifier] = point
                else:
                    active.pop(identifier, None)
                    state["touchTargets"].pop(identifier, None)
                    state["touchIds"].pop(id(sequence), None)
            if not state.get("multiTouch"):
                return False
            target = str(id(item)) if item is not None else ""
            dispatchEvent(
                TouchEvent(
                    kind,
                    touches=tuple(active.values()),
                    changed_touches=(point,),
                    target_touches=tuple(
                        touch
                        for touchId, touch in active.items()
                        if state["touchTargets"].get(touchId) == target
                    ),
                ),
                nodePath(item) if item is not None else [],
            )
            if not active:
                state["multiTouch"] = False
                state["gestures"].reset()
                state["gesturePath"] = None
            return False

        touchController = Gtk.EventControllerLegacy()
        touchController.connect("event", onLegacyTouch)
        view.add_controller(touchController)

        def centeredItem(gesture: Any) -> tuple[Any, float, float]:
            node = state["node"]
            if node is None:
                return None, 0.0, 0.0
            with contextlib.suppress(Exception):
                success, bounds = gesture.get_bounding_box()
                if success and bounds is not None:
                    x = bounds.get_x() + bounds.get_width() / 2
                    y = bounds.get_y() + bounds.get_height() / 2
                    hits = _hit(node, x + state["scrollX"], y + state["scrollY"])
                    if hits:
                        return hits[-1], x, y
            return None, 0.0, 0.0

        zoom = Gtk.GestureZoom()

        def onScaleChanged(gesture: Any, scale: float) -> None:
            item, x, y = centeredItem(gesture)
            if item is not None:
                dispatchEvent(GestureEvent("pinch", x=x, y=y, scale=scale), nodePath(item))

        zoom.connect("scale-changed", onScaleChanged)
        view.add_controller(zoom)
        rotate = Gtk.GestureRotate()

        def onAngleChanged(gesture: Any, angle: float, _delta: float) -> None:
            item, x, y = centeredItem(gesture)
            if item is not None:
                dispatchEvent(
                    GestureEvent("rotate", x=x, y=y, rotation=math.degrees(angle)),
                    nodePath(item),
                )

        rotate.connect("angle-changed", onAngleChanged)
        view.add_controller(rotate)

        def tickGestures() -> bool:
            path = state.get("gesturePath")
            if path:
                for gesture in state["gestures"].tick():
                    dispatchEvent(gesture, path)
            return True

        state["gestureTimer"] = GLib.timeout_add(50, tickGestures)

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
                hitX = pointer[0] + state["scrollX"]
                hitY = pointer[1] + state["scrollY"]
                for item, localX, localY in reversed(_hitPoints(node, hitX, hitY)):
                    if callable(item.props.get("onWheel")):
                        result = dispatchEvent(
                            WheelEvent(
                                "wheel",
                                x=localX,
                                y=localY,
                                delta_x=deltaX,
                                delta_y=deltaY,
                            ),
                            nodePath(item),
                        )
                        if result is not None and result.default_prevented:
                            return True
                        break
                for item in reversed(_hit(node, hitX, hitY)):
                    style = item.props.get("style")
                    if not isinstance(style, Style):
                        continue
                    scrollX = style.overflowX if style.overflowX is not None else style.overflow
                    scrollY = style.overflowY if style.overflowY is not None else style.overflow
                    canX = scrollX in {"scroll", "auto"}
                    canY = scrollY in {"scroll", "auto"}
                    if not (canX or canY):
                        continue
                    if backend.scrollBy(
                        item,
                        deltaX if canX else 0.0,
                        deltaY if canY else 0.0,
                    ):
                        dispatchEvent(
                            ScrollEvent(
                                "scroll",
                                scroll_x=item.scrollX,
                                scroll_y=item.scrollY,
                            ),
                            nodePath(item),
                        )
                        view.queue_draw()
                        return True
            root = state["root"]
            maxX = 0.0
            maxY = 0.0
            if root is not None:
                # Only a root that allows scrolling may move: overflow: hidden
                # keeps the body strictly contained.
                rootBox = getattr(root, "_rootBox", None)
                rootStyle = getattr(rootBox, "style", None)
                if getattr(rootStyle, "overflowX", None) in {"auto", "scroll"}:
                    maxX = max(root.contentSize.width - view.get_width(), 0.0)
                if getattr(rootStyle, "overflowY", None) in {"auto", "scroll"}:
                    maxY = max(root.contentSize.height - view.get_height(), 0.0)
                view.documentWidth = root.contentSize.width
                view.documentHeight = root.contentSize.height
            valueX = min(max(state["scrollX"] + deltaX, 0.0), maxX)
            valueY = min(max(state["scrollY"] + deltaY, 0.0), maxY)
            changed = valueX != state["scrollX"] or valueY != state["scrollY"]
            state["scrollX"] = valueX
            state["scrollY"] = valueY
            root.setScroll(valueX, valueY)
            view.scrollX = valueX
            view.scrollY = valueY
            if changed:
                rootItem = state.get("node")
                if rootItem is not None:
                    dispatchEvent(
                        ScrollEvent("scroll", scroll_x=valueX, scroll_y=valueY),
                        nodePath(rootItem),
                    )
                view.queue_draw()
            return True

        wheel = Gtk.EventControllerScroll.new(Gtk.EventControllerScrollFlags.BOTH_AXES)
        wheel.connect("scroll", onScroll)
        view.add_controller(wheel)

        def syncSize(w: int, h: int) -> None:
            root = state["root"]
            node = state["node"]
            if w > 1 and h > 1 and root is not None and node is not None:
                current = root.size
                if current.width != w or current.height != h:
                    node.props["style"] = Style(width=w, height=h)
                    root.setSize(Size(w, h))
                    maxX = max(root.contentSize.width - w, 0.0)
                    maxY = max(root.contentSize.height - h, 0.0)
                    view.documentWidth = root.contentSize.width
                    view.documentHeight = root.contentSize.height
                    if state["scrollX"] > maxX:
                        state["scrollX"] = maxX
                        view.scrollX = maxX
                    if state["scrollY"] > maxY:
                        state["scrollY"] = maxY
                        view.scrollY = maxY
                    view.queue_draw()

        view.onResize = syncSize
        if decorated:
            window.set_child(view)
        else:
            # No GTK title bar: a WindowHandle lets the app drag the window
            # from its own header.
            handle = Gtk.WindowHandle()
            handle.set_child(view)
            window.set_child(handle)
        window.present()
        # The first mount happens before the window exists: style the title
        # bar now, and again on every later mount.
        _styleTitleBar(window, state["node"])

        if initialElement is not None:
            # The lightweight view is on screen: hydrate the real app in
            # chunks, in the same root, so matching host nodes are reused and
            # the loop can paint between them.
            full = appElement if appElement is not None else (app() if callable(app) else app)
            chunks = _streamChunks(full)

            def hydrateNext() -> bool:
                chunk = next(chunks, None)
                if chunk is None:
                    return False
                safeMount(chunk, reuse=True)
                view.node = state["node"]
                view.queue_draw()
                GLib.idle_add(hydrateNext)
                return False

            GLib.idle_add(hydrateNext)

        if watch is not None:
            mtimes: dict[Path, float] = {}

            def snapshotFiles() -> dict[Path, float]:
                files = [
                    *watch.rglob("*.py"),
                    *watch.rglob("*.css"),
                ]
                return {
                    path: path.stat().st_mtime for path in files if "__pycache__" not in path.parts
                }

            mtimes.update(snapshotFiles())

            def poll() -> bool:
                current = snapshotFiles()
                if current == mtimes:
                    return True
                changed = sorted(
                    str(path.relative_to(watch))
                    for path in current
                    if mtimes.get(path) != current[path]
                )
                removed = sorted(
                    str(path.relative_to(watch)) for path in mtimes if path not in current
                )
                mtimes.clear()
                mtimes.update(current)
                names = changed + [f"-{path}" for path in removed]
                shown = ", ".join(names[:3]) + (f" (+{len(names) - 3})" if len(names) > 3 else "")
                print(f"[ruo] change: {shown} - reloading...", file=sys.stderr, flush=True)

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
                hotReload()
                return True

            GLib.timeout_add(400, poll)

        def drain() -> bool:
            """Run the terminal commands queued while the window is open."""
            while True:
                try:
                    key = commands.get_nowait()
                except queue.Empty:
                    return True
                command(key)

        GLib.timeout_add(50, drain)

    def onShutdown(*_args: Any) -> None:
        caretTimer = int(state.get("caretTimer", 0))
        if caretTimer:
            GLib.source_remove(caretTimer)
            state["caretTimer"] = 0
        gestureTimer = int(state.get("gestureTimer", 0))
        if gestureTimer:
            GLib.source_remove(gestureTimer)
            state["gestureTimer"] = 0
        state["window"] = None
        state["view"] = None

    def openWindow() -> None:
        refreshConfig()
        application = Gtk.Application(application_id=appId)
        state["app"] = application
        application.connect("shutdown", onShutdown)
        application.connect("activate", onActivate)
        application.run(None)

    restoreKeys = _installKeyCommands(commands.put)
    try:
        if watch is not None:
            # Dev server: the web view runs from the start, like Expo's.
            openWeb()
        banner()
        openWindow()
        # The dev server outlives its window: keep handling commands until q.
        while not state.get("quit"):
            key = commands.get()
            if key.lower() == "d":
                openWindow()
            else:
                command(key)
    except KeyboardInterrupt:
        # Ctrl+C: leave the loop quietly instead of a traceback.
        pass
    finally:
        restoreKeys()
