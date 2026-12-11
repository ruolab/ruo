"""GPU painting for Ruo trees with GtkSnapshot (GTK4 render nodes).

Unlike the bitmap renderer, this path hands every box, border and text run to
GTK's scene graph, so painting is composited on the GPU by the same engine that
renders HTML-like CSS widgets, and text is shaped by Pango.
"""

from __future__ import annotations

import contextlib
from collections.abc import Callable
from pathlib import Path
from typing import Any

from ruo import Element, Root, Style
from ruo.layout import Frame, Size
from ruo_skia import (
    _contentExtent,
    _filterMatrix,
    _fontSize,
    _hit,
    _insetValue,
    _objectFitRect,
    _objectPosition,
    _outlineParts,
    _parseFilters,
    _parseGradient,
    _parseTransforms,
    _resolveTransforms,
    _scrollbar,
    _stickyOffset,
    _svgIntrinsicSize,
    _transformMatrix,
    _transformOrigin,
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

    def __init__(self, widget: Any, scrollY: float = 0.0) -> None:
        self.widget = widget
        self.scale = float(widget.get_scale_factor() or 1)
        self.scrollY = scrollY
        self.paintScroll: tuple[float, float] = (0.0, scrollY)

    def _bar(self, snapshot: Any, bar: Any) -> None:
        for frame, alpha in ((bar.track, 0.05), (bar.thumb, 0.28)):
            snapshot.append_color(
                _rgba("#FFFFFF", alpha),
                self._rect(frame.x, frame.y, frame.width, frame.height),
            )

    def _scrollbar(self, snapshot: Any, node: Any) -> None:
        style = self._style(node)
        clipX = style.overflowX if style.overflowX is not None else style.overflow
        clipY = style.overflowY if style.overflowY is not None else style.overflow
        if clipX not in {"scroll", "auto"} and clipY not in {"scroll", "auto"}:
            return
        frame = node.frame
        content = _contentExtent(node)
        thickness = 6.0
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
                self._bar(snapshot, bar)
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
                self._bar(snapshot, bar)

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
        return style if isinstance(style, Style) else Style()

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
        previousScroll = self.paintScroll
        if hasBox:
            rect = self._rect(frame.x, frame.y, frame.width, frame.height)
            radius = _px(style.borderRadius)
            if opacity < 1.0 and hasattr(snapshot, "push_opacity"):
                snapshot.push_opacity(opacity)
                pushed.append("opacity")
            clipX = style.overflowX if style.overflowX is not None else style.overflow
            clipY = style.overflowY if style.overflowY is not None else style.overflow
            clipValues = {"hidden", "scroll", "auto", "clip"}
            clipsX = clipX in clipValues
            clipsY = clipY in clipValues
            if clipsX and clipsY:
                if radius > 0:
                    from gi.repository import Gsk

                    rounded = Gsk.RoundedRect()
                    rounded.init_from_rect(rect, radius)
                    snapshot.push_rounded_clip(rounded)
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

            if style.backgroundColor:
                snapshot.append_color(_rgba(style.backgroundColor), rect)

            gradient = _parseGradient(style.backgroundImage)
            if gradient is not None:
                for color, band in _gskGradientBands(gradient, frame):
                    snapshot.append_color(
                        _rgbaColor(color),
                        self._rect(band.x, band.y, band.width, band.height),
                    )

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
                gskTransform = None
                if hasattr(snapshot, "transform"):
                    try:
                        from gi.repository import Graphene, Gsk

                        gskTransform = Gsk.Transform.new_matrix(
                            Graphene.Matrix().init_from_float(
                                _gskMatrix(_transformMatrix(resolved, originX, originY))
                            )
                        )
                    except Exception:
                        gskTransform = None
                if gskTransform is not None:
                    snapshot.save()
                    pushed.append("save")
                    snapshot.transform(gskTransform)
                else:
                    offsetX = sum(t.x for t in resolved if t.kind == "translate")
                    offsetY = sum(t.y for t in resolved if t.kind == "translate")
                    if (offsetX or offsetY) and hasattr(snapshot, "save"):
                        from gi.repository import Graphene

                        snapshot.save()
                        pushed.append("save")
                        snapshot.translate(Graphene.Point().init(offsetX, offsetY))

            self._borders(snapshot, style, frame)

            outlineWidth, outlineColor, outlineOffset = _outlineParts(style)
            if outlineWidth > 0:
                outline = _rgba(outlineColor or style.color or "#FAFAFA")
                outer = outlineWidth + outlineOffset
                for band in (
                    (
                        frame.x - outer,
                        frame.y - outer,
                        frame.width + 2 * outer,
                        outlineWidth,
                    ),
                    (
                        frame.x - outer,
                        frame.y + frame.height + outlineOffset,
                        frame.width + 2 * outer,
                        outlineWidth,
                    ),
                    (
                        frame.x - outer,
                        frame.y - outlineOffset,
                        outlineWidth,
                        frame.height + 2 * outlineOffset,
                    ),
                    (
                        frame.x + frame.width + outlineOffset,
                        frame.y - outlineOffset,
                        outlineWidth,
                        frame.height + 2 * outlineOffset,
                    ),
                ):
                    snapshot.append_color(outline, self._rect(*band))

            if node.kind == "Text":
                self._text(snapshot, node, style, frame)
            elif node.kind == "TextInput":
                self._textInput(snapshot, node, style, frame)
            elif node.kind == "Image":
                self._image(snapshot, node, frame)

        children = sorted(
            (child for child in node.children if hasattr(child, "kind")),
            key=lambda child: self._style(child).zIndex or 0,
        )
        for child in children:
            self.paint(snapshot, child)
            self._scrollbar(snapshot, child)

        for tag in reversed(pushed):
            if tag == "save":
                snapshot.restore()
            else:
                snapshot.pop()
        self.paintScroll = previousScroll

    def _borders(self, snapshot: Any, style: Style, frame: Frame) -> None:
        sides = ("Top", "Right", "Bottom", "Left")
        colors = [getattr(style, f"border{side}Color") or style.borderColor for side in sides]
        if not any(colors):
            return
        top, right, bottom, left = _borderEdges(style)
        if max(top, right, bottom, left) <= 0:
            return
        if top == right == bottom == left and top > 0 and len(set(colors)) == 1:
            color = _rgba(colors[0])
            width = top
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

    def _text(self, snapshot: Any, node: Any, style: Style, frame: Frame) -> None:
        text = "".join(
            child.text for child in node.children if getattr(child, "kind", "") == "#text"
        )
        if not text:
            return
        from gi.repository import Graphene, Pango

        padTop = _side(style, "padding", "Top", "Vertical")
        padLeft = _side(style, "padding", "Left", "Horizontal")
        padRight = _side(style, "padding", "Right", "Horizontal")
        borderTop, borderRight, _borderBottom, borderLeft = _borderEdges(style)
        width = max(frame.width - padLeft - padRight - borderLeft - borderRight, 0.0)

        layout = self.widget.create_pango_layout(text)
        desc = layout.get_font_description() or Pango.FontDescription()
        desc = desc.copy()
        desc.set_family(style.fontFamily or "Adwaita Sans")
        desc.set_absolute_size(_fontSize(style) * Pango.SCALE)
        bold = str(style.fontWeight).lower() in {"bold", "700", "600", "semibold"}
        desc.set_weight(Pango.Weight.BOLD if bold else Pango.Weight.NORMAL)
        layout.set_font_description(desc)
        if width > 0:
            layout.set_width(int(width * Pango.SCALE))
        layout.set_wrap(_pangoWrapMode(style))

        x = self._snap(frame.x + borderLeft + padLeft)
        y = self._snap(frame.y + borderTop + padTop)
        snapshot.translate(Graphene.Point().init(x, y))
        snapshot.append_layout(layout, _rgba(style.color or "#FAFAFA"))
        snapshot.translate(Graphene.Point().init(-x, -y))

    def _textInput(self, snapshot: Any, node: Any, style: Style, frame: Frame) -> None:
        value = str(node.props.get("value") or "")
        placeholder = str(node.props.get("placeholder") or "")
        text = value or placeholder
        focused = bool(node.props.get("_focused"))
        if not text and not focused:
            return
        from gi.repository import Graphene, Pango

        layout = self.widget.create_pango_layout(text)
        desc = layout.get_font_description() or Pango.FontDescription()
        desc = desc.copy()
        desc.set_family(style.fontFamily or "Adwaita Sans")
        desc.set_absolute_size(_fontSize(style) * Pango.SCALE)
        layout.set_font_description(desc)

        x = self._snap(frame.x + 2)
        height = layout.get_pixel_size()[1]
        y = self._snap(frame.y + (frame.height - height) / 2)
        color = style.color or ("#71717A" if not value else "#FAFAFA")
        snapshot.translate(Graphene.Point().init(x, y))
        snapshot.append_layout(layout, _rgba(color))
        snapshot.translate(Graphene.Point().init(-x, -y))
        if focused:
            caretX = self._snap(x + layout.get_pixel_size()[0] + 1)
            snapshot.append_color(
                _rgba(style.color or "#FAFAFA"),
                self._rect(caretX, frame.y + 3, 1, max(frame.height - 6, 0)),
            )

    def _image(self, snapshot: Any, node: Any, frame: Frame) -> None:
        src = node.props.get("src")
        if not src:
            return
        style = self._style(node)
        text = str(src)
        path = Path(text)
        if text.lstrip().startswith("<svg") or (path.is_file() and path.suffix.lower() == ".svg"):
            markup = text if text.lstrip().startswith("<svg") else path.read_text()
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
            texture = Gdk.Texture.new_from_filename(text)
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

        try:
            if src.lstrip().startswith("<svg") or (
                Path(src).is_file() and Path(src).suffix.lower() == ".svg"
            ):
                markup = src if src.lstrip().startswith("<svg") else Path(src).read_text()
                width = max(round(frame.width * self.scale), 1)
                height = max(round(frame.height * self.scale), 1)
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
                return Gdk.Texture.new_for_pixbuf(pixbuf)
            path = Path(src)
            if path.is_file():
                return Gdk.Texture.new_from_filename(str(path))
        except Exception:
            return None
        return None


def _make_view_class() -> Any:
    import gi

    gi.require_version("Gtk", "4.0")
    from gi.repository import Gtk

    class RuoGskView(Gtk.Widget):  # type: ignore[misc]
        __gtype_name__ = "RuoGskView"

        def __init__(self) -> None:
            super().__init__()
            self.node: Any = None
            self.scrollY: float = 0.0
            self.documentHeight: float = 0.0

        def do_snapshot(self, snapshot: Any) -> None:
            if self.node is None:
                return
            from gi.repository import Graphene

            snapshot.save()
            if self.scrollY:
                snapshot.translate(Graphene.Point().init(0, -self.scrollY))
            painter = Painter(self, self.scrollY)
            painter.paint(snapshot, self.node)
            snapshot.restore()
            if self.documentHeight > self.get_height():
                bar = _scrollbar(
                    Frame(self.get_width() - 10, 2, 8, self.get_height() - 4),
                    self.documentHeight,
                    self.get_height(),
                    self.scrollY,
                )
                if bar is not None:
                    painter._bar(snapshot, bar)

    return RuoGskView


def _texts(node: Any) -> str:
    if node.kind == "#text":
        return str(node.text)
    return "".join(_texts(c) for c in node.children if hasattr(c, "kind"))


def run(
    app: Element | Callable[[], Element],
    *,
    title: str = "Ruo",
    size: tuple[int, int] = (800, 600),
    watch: Path | None = None,
) -> None:
    """Render a Ruo tree as GPU-composited Gsk render nodes in a GTK window."""
    import gi

    from ruo_skia import SkiaBackend

    gi.require_version("Gtk", "4.0")
    gi.require_version("Gdk", "4.0")
    from gi.repository import Gdk, GLib, Gtk

    ViewClass = _make_view_class()
    backend = SkiaBackend()
    width, height = size
    state: dict[str, Any] = {
        "node": None,
        "root": None,
        "focused": None,
        "hovered": None,
        "scroll": 0.0,
        "pointer": None,
    }

    def mount() -> None:
        node = backend.createInstance("View", {"style": Style(width=width, height=height)})
        root = Root(backend, node, size=Size(width, height))
        element = app() if callable(app) else app
        root.render(element)
        state["node"] = node
        state["root"] = root

    mount()
    appGtk = Gtk.Application(application_id="dev.ruo.gsk")

    def onActivate(application: Gtk.Application) -> None:
        window = Gtk.ApplicationWindow(application=application, title=title)
        window.set_default_size(width, height)
        view = ViewClass()
        view.node = state["node"]
        view.set_hexpand(True)
        view.set_vexpand(True)

        def onClick(_gesture: Any, _n: int, x: float, y: float) -> None:
            node = state["node"]
            if node is None:
                return
            hits = _hit(node, x, y + state["scroll"])
            focused = next((h for h in reversed(hits) if h.kind == "TextInput"), None)
            previous = state.get("focused")
            if previous is not focused:
                if previous is not None and callable(previous.props.get("onFocus")):
                    previous.props["onFocus"](False)
                if focused is not None and callable(focused.props.get("onFocus")):
                    focused.props["onFocus"](True)
                state["focused"] = focused
            for item in reversed(hits):
                handler = item.props.get("onPress")
                if callable(handler):
                    handler()
                    break
            view.queue_draw()

        def onKey(_controller: Any, keyval: int, _keycode: int, _mods: int) -> bool:
            focused = state.get("focused")
            if focused is None or focused.kind != "TextInput":
                return False
            handler = focused.props.get("onChange")
            if not callable(handler):
                return False
            value = str(focused.props.get("value", ""))
            if keyval == Gdk.KEY_BackSpace:
                handler(value[:-1])
            elif keyval in (Gdk.KEY_Return, Gdk.KEY_KP_Enter, Gdk.KEY_Escape, Gdk.KEY_Tab):
                return False
            else:
                uni = Gdk.keyval_to_unicode(keyval)
                if not uni or uni < 32:
                    return False
                handler(value + chr(uni))
            view.queue_draw()
            return True

        def onMotion(_controller: Any, x: float, y: float) -> None:
            node = state["node"]
            if node is None:
                return
            state["pointer"] = (x, y)
            target = None
            cursor = "default"
            for item in reversed(_hit(node, x, y + state["scroll"])):
                if item.kind == "TextInput":
                    target, cursor = item, "text"
                    break
                if callable(item.props.get("onPress")) or callable(item.props.get("onHover")):
                    target, cursor = item, "pointer"
                    break
            with contextlib.suppress(Exception):
                view.set_cursor_from_name(cursor)
            if target is state.get("hovered"):
                return
            previous = state.get("hovered")
            if previous is not None and callable(previous.props.get("onHover")):
                previous.props["onHover"](False)
            state["hovered"] = target
            if target is not None and callable(target.props.get("onHover")):
                target.props["onHover"](True)
            view.queue_draw()

        click = Gtk.GestureClick()
        click.connect("pressed", onClick)
        view.add_controller(click)
        key = Gtk.EventControllerKey()
        key.connect("key-pressed", onKey)
        window.add_controller(key)
        motion = Gtk.EventControllerMotion()
        motion.connect("motion", onMotion)
        view.add_controller(motion)

        def onScroll(controller: Any, _dx: float, dy: float) -> bool:
            unit = Gdk.ScrollUnit.WHEEL
            with contextlib.suppress(Exception):
                unit = controller.get_unit()
            step = 48.0 if unit == Gdk.ScrollUnit.WHEEL else 1.0
            delta = dy * step
            pointer = state.get("pointer")
            node = state["node"]
            if pointer is not None and node is not None:
                for item in reversed(_hit(node, pointer[0], pointer[1] + state["scroll"])):
                    style = item.props.get("style")
                    if not isinstance(style, Style):
                        continue
                    scrollY = style.overflowY if style.overflowY is not None else style.overflow
                    if scrollY not in {"scroll", "auto"}:
                        continue
                    if backend.scrollBy(item, 0.0, delta):
                        view.queue_draw()
                        return True
            root = state["root"]
            maximum = 0.0
            if root is not None:
                maximum = max(root.contentSize.height - view.get_height(), 0.0)
            value = min(max(state["scroll"] + delta, 0.0), maximum)
            if root is not None:
                view.documentHeight = root.contentSize.height
            if value != state["scroll"]:
                state["scroll"] = value
                view.scrollY = value
                view.queue_draw()
            return True

        wheel = Gtk.EventControllerScroll.new(Gtk.EventControllerScrollFlags.BOTH_AXES)
        wheel.connect("scroll", onScroll)
        view.add_controller(wheel)

        def syncSize() -> bool:
            w, h = view.get_width(), view.get_height()
            root = state["root"]
            node = state["node"]
            if w > 1 and h > 1 and root is not None and node is not None:
                current = root.size
                if current.width != w or current.height != h:
                    node.props["style"] = Style(width=w, height=h)
                    root.setSize(Size(w, h))
                    maximum = max(root.contentSize.height - h, 0.0)
                    view.documentHeight = root.contentSize.height
                    if state["scroll"] > maximum:
                        state["scroll"] = maximum
                        view.scrollY = maximum
                    view.queue_draw()
            return True

        GLib.timeout_add(250, syncSize)
        window.set_child(view)
        window.present()

        if watch is not None:
            mtimes: dict[Path, float] = {}

            def snapshotFiles() -> dict[Path, float]:
                return {
                    path: path.stat().st_mtime
                    for path in watch.rglob("*.py")
                    if "__pycache__" not in path.parts
                }

            mtimes.update(snapshotFiles())

            def poll() -> bool:
                current = snapshotFiles()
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
                    view.node = state["node"]
                    view.queue_draw()
                except Exception as exc:
                    print(f"[ruo] reload error: {exc}")
                return True

            GLib.timeout_add(400, poll)

    appGtk.connect("activate", onActivate)
    appGtk.run(None)
