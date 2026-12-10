"""Skia renderer backend for Ruo.

This backend renders the laid-out Ruo tree with Skia. Unlike the Toga backend,
it uses the frames computed by the Ruo layout engine, so positioning, sizing,
clipping and painting are controlled by Ruo.
"""

from __future__ import annotations

import contextlib
import math
import os
from collections.abc import Callable, Mapping
from dataclasses import dataclass, field
from pathlib import Path
from typing import Any

from ruo import DEFAULT_THEME, Element, Root, Style, Theme
from ruo.layout import Frame, Size

__all__ = ["SkiaBackend", "run"]

try:
    import skia
except Exception:  # pragma: no cover - optional dependency
    skia = None


@dataclass
class _Node:
    kind: str
    props: dict[str, Any] = field(default_factory=dict)
    children: list[Any] = field(default_factory=list)
    frame: Frame = field(default_factory=lambda: Frame(0, 0, 0, 0))
    text: str = ""
    parent: _Node | None = None


class SkiaBackend:
    """Ruo host backend that paints with Skia."""

    name = "skia"

    def __init__(self, theme: Theme = DEFAULT_THEME) -> None:
        self.theme = theme
        self._scale = 1.0

    # -- tree ---------------------------------------------------------------

    def createInstance(self, kind: str, props: Mapping[str, Any]) -> _Node:
        return _Node(kind=kind, props=dict(props))

    def updateInstance(
        self, node: _Node, props: Mapping[str, Any], previous: Mapping[str, Any]
    ) -> None:
        del previous
        node.props = dict(props)

    def appendChild(self, parent: _Node, child: Any) -> None:
        oldParent = getattr(child, "parent", None)
        if isinstance(oldParent, _Node) and child in oldParent.children:
            oldParent.children.remove(child)
        if child in parent.children:
            parent.children.remove(child)
        parent.children.append(child)
        if isinstance(child, _Node):
            child.parent = parent

    def removeChild(self, parent: _Node, child: Any) -> None:
        if child in parent.children:
            parent.children.remove(child)
        if isinstance(child, _Node):
            child.parent = None

    def createText(self, text: str) -> _Node:
        return _Node(kind="#text", text=text)

    def updateText(self, node: _Node, text: str) -> None:
        node.text = text

    def setFrame(self, node: Any, frame: Frame) -> None:
        if isinstance(node, _Node):
            node.frame = frame

    def measureText(self, text: str, style: Style, maxWidth: float) -> Size:
        fontSize = float(style.fontSize or 14.0)
        rawLineHeight = style.lineHeight
        lineHeight = (
            float(rawLineHeight) if isinstance(rawLineHeight, (int, float)) else fontSize * 1.4
        )
        charWidth = fontSize * 0.56
        width = len(text) * charWidth
        lines = 1
        if maxWidth > 0 and width > maxWidth:
            lines = max(1, math.ceil(width / maxWidth))
            width = maxWidth
        return Size(width, lines * lineHeight)

    # -- rendering ----------------------------------------------------------

    def renderPng(self, node: _Node, width: int, height: int, scale: float = 1.0) -> bytes:
        """Render the tree to PNG bytes at *scale* device pixels per CSS pixel."""
        scale = max(float(scale), 0.5)
        self._scale = scale
        if skia is not None:
            surface = skia.Surface(int(width * scale), int(height * scale))
            canvas = surface.getCanvas()
            canvas.scale(scale, scale)
            canvas.clear(self._skColor("#09090B"))
            self._drawNode(canvas, node)
            image = surface.makeImageSnapshot()
            data = image.encodeToData()
            if data is None:
                raise RuntimeError("failed to encode Skia image")
            return bytes(data)
        return self._renderPngCairo(node, width, height, scale)

    def renderPixels(
        self, node: _Node, width: int, height: int, scale: float = 1.0
    ) -> tuple[bytes, int, int]:
        """Render to raw premultiplied BGRA pixels (no PNG encoding).

        Returns ``(pixels, pixelWidth, pixelHeight)`` ready for a
        ``Gdk.MemoryTexture`` upload, which is much faster than encoding a PNG
        on every frame. Requires cairo.
        """
        import cairo

        scale = max(float(scale), 0.5)
        self._scale = scale
        surface = cairo.ImageSurface(cairo.FORMAT_ARGB32, int(width * scale), int(height * scale))
        ctx = cairo.Context(surface)
        ctx.scale(scale, scale)
        self._drawNodeCairo(ctx, node)
        surface.flush()
        return bytes(surface.get_data()), surface.get_width(), surface.get_height()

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
        self._drawNodeCairo(ctx, node)
        buf = BytesIO()
        surface.write_to_png(buf)
        return buf.getvalue()

    def _skColor(self, value: str | None, opacity: float = 1.0) -> Any:
        if skia is None:
            return 0
        if value is None:
            return skia.Color4f(0, 0, 0, 0)
        text = value.strip()
        if text.startswith("#"):
            hexv = text[1:]
            if len(hexv) == 6:
                r = int(hexv[0:2], 16)
                g = int(hexv[2:4], 16)
                b = int(hexv[4:6], 16)
                a = int(255 * max(0.0, min(1.0, opacity)))
                return skia.Color(r, g, b, a)
            if len(hexv) == 8:
                r = int(hexv[0:2], 16)
                g = int(hexv[2:4], 16)
                b = int(hexv[4:6], 16)
                a = int(int(hexv[6:8], 16) * max(0.0, min(1.0, opacity)))
                return skia.Color(r, g, b, a)
        named = {
            "white": (255, 255, 255, 255),
            "black": (0, 0, 0, 255),
            "transparent": (0, 0, 0, 0),
        }
        rgba = named.get(text.lower())
        if rgba is not None:
            a = int(rgba[3] * max(0.0, min(1.0, opacity)))
            return skia.Color(rgba[0], rgba[1], rgba[2], a)
        return skia.Color(0, 0, 0, int(255 * max(0.0, min(1.0, opacity))))

    def _style(self, node: _Node) -> Style:
        style = node.props.get("style")
        return style if isinstance(style, Style) else Style()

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

        needsLayer = opacity < 1.0 or style.overflow in {"hidden", "scroll", "auto"}
        if needsLayer:
            paint = skia.Paint(Alphaf=opacity)
            canvas.saveLayer(rect, paint)
        else:
            canvas.save()

        if style.backgroundColor:
            paint = skia.Paint(AntiAlias=True, Color=self._skColor(style.backgroundColor, 1.0))
            canvas.drawRRect(rrect, paint)

        self._drawBorders(canvas, rect, style, radius)

        if style.overflow in {"hidden", "scroll", "auto"}:
            canvas.clipRRect(rrect, skia.ClipOp.kIntersect, True)

        if node.kind == "Text":
            self._drawText(canvas, node, style, frame)
        elif node.kind == "Image":
            self._drawImage(canvas, node, style, frame, rrect)
        elif node.kind == "TextInput":
            self._drawTextInput(canvas, node, style, frame)

        for child in node.children:
            if isinstance(child, _Node):
                self._drawNode(canvas, child)

        canvas.restore()

    def _borderEdges(self, style: Style) -> tuple[float, float, float, float]:
        """(top, right, bottom, left) border widths, falling back to borderWidth."""
        uniform = float(style.borderWidth) if isinstance(style.borderWidth, (int, float)) else 0.0

        def edge(value: Any) -> float:
            return float(value) if isinstance(value, (int, float)) else uniform

        return (
            edge(style.borderTopWidth),
            edge(style.borderRightWidth),
            edge(style.borderBottomWidth),
            edge(style.borderLeftWidth),
        )

    def _drawBorders(self, canvas: Any, rect: Any, style: Style, radius: float) -> None:
        assert skia is not None
        top, right, bottom, left = self._borderEdges(style)
        if not style.borderColor or max(top, right, bottom, left) <= 0:
            return
        color = self._skColor(style.borderColor, 1.0)
        if top == right == bottom == left:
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
        for width, x1, y1, x2, y2 in edges:
            if width <= 0:
                continue
            paint.setStrokeWidth(width)
            canvas.drawLine(x1, y1, x2, y2, paint)

    def _family(self, style: Style) -> str:
        return style.fontFamily or "Adwaita Sans"

    def _font(self, style: Style) -> Any:
        assert skia is not None
        size = float(style.fontSize or 14.0)
        weight = style.fontWeight
        skWeight = skia.FontStyle.kNormal_Weight
        if isinstance(weight, (int, float)):
            skWeight = int(weight)
        elif isinstance(weight, str) and weight.lower() in {"bold", "semibold", "700", "600"}:
            skWeight = 700
        fontStyle = skia.FontStyle(skWeight, 5, skia.FontStyle.kUpright_Slant)
        typeface = None
        with contextlib.suppress(Exception):
            typeface = skia.Typeface.MakeFromName(self._family(style), fontStyle)
        if typeface is None:
            with contextlib.suppress(Exception):
                typeface = skia.Typeface(None, fontStyle)
        return skia.Font(typeface, size)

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

    def _drawText(self, canvas: Any, node: _Node, style: Style, frame: Frame) -> None:
        assert skia is not None
        text = "".join(
            child.text
            for child in node.children
            if isinstance(child, _Node) and child.kind == "#text"
        )
        if not text:
            return
        font = self._font(style)
        paint = skia.Paint(AntiAlias=True, Color=self._skColor(style.color or "#FAFAFA", 1.0))
        rawLineHeight = style.lineHeight
        lineHeight = (
            float(rawLineHeight)
            if isinstance(rawLineHeight, (int, float))
            else float(style.fontSize or 14.0) * 1.4
        )
        x, y0, maxWidth, _h = self._contentBox(style, frame)
        metrics = font.getMetrics()
        y = self._snap(y0 - metrics.fAscent)
        x = self._snap(x)
        words = text.split(" ")
        line = ""
        for word in words:
            trial = word if not line else f"{line} {word}"
            if maxWidth > 0 and font.measureText(trial) > maxWidth and line:
                canvas.drawString(line, x, y, font, paint)
                line = word
                y += lineHeight
            else:
                line = trial
        if line:
            canvas.drawString(line, x, y, font, paint)

    def _drawImage(self, canvas: Any, node: _Node, style: Style, frame: Frame, rrect: Any) -> None:
        del style, rrect
        src = node.props.get("src")
        if not src:
            return
        image = self._loadImage(str(src), frame)
        if image is None:
            return
        dst = skia.Rect.MakeXYWH(frame.x, frame.y, frame.width, frame.height)
        canvas.drawImageRect(image, dst)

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
        if text:
            canvas.drawString(text, x, y, font, paint)
        if node.props.get("_focused"):
            caret_x = x + (font.measureText(value) if value else 0) + 1
            caret = skia.Paint(
                AntiAlias=True, Color=self._skColor(style.color or "#FAFAFA", 1.0), StrokeWidth=1
            )
            canvas.drawLine(caret_x, frame.y + 4, caret_x, frame.y + frame.height - 4, caret)

    def _loadImage(self, src: str, frame: Frame) -> Any:
        if skia is None:
            return None
        # rasterize vectors at device resolution so icons stay crisp on HiDPI
        scaled = Frame(frame.x, frame.y, frame.width * self._scale, frame.height * self._scale)
        if src.lstrip().startswith("<svg"):
            return _rasterSvgMarkup(src, scaled)
        path = Path(src)
        if path.is_file() and path.suffix.lower() == ".svg":
            return _rasterSvgMarkup(path.read_text(), scaled)
        if path.is_file():
            data = path.read_bytes()
            return skia.Image.MakeFromEncoded(skia.Data.MakeWithCopy(data))
        return None

    # -- cairo fallback rendering ------------------------------------------

    def _cairoColor(
        self, value: str | None, opacity: float = 1.0
    ) -> tuple[float, float, float, float]:
        if value is None:
            return (0.0, 0.0, 0.0, 0.0)
        text = value.strip()
        if text.startswith("#"):
            hexv = text[1:]
            if len(hexv) == 6:
                r = int(hexv[0:2], 16) / 255
                g = int(hexv[2:4], 16) / 255
                b = int(hexv[4:6], 16) / 255
                return (r, g, b, max(0.0, min(1.0, opacity)))
            if len(hexv) == 8:
                r = int(hexv[0:2], 16) / 255
                g = int(hexv[2:4], 16) / 255
                b = int(hexv[4:6], 16) / 255
                a = int(hexv[6:8], 16) / 255 * max(0.0, min(1.0, opacity))
                return (r, g, b, a)
        named = {"white": (1, 1, 1, 1), "black": (0, 0, 0, 1), "transparent": (0, 0, 0, 0)}
        rgba = named.get(text.lower())
        if rgba is not None:
            return (rgba[0], rgba[1], rgba[2], rgba[3] * max(0.0, min(1.0, opacity)))
        return (0.0, 0.0, 0.0, max(0.0, min(1.0, opacity)))

    def _roundedRect(self, ctx: Any, x: float, y: float, w: float, h: float, r: float) -> None:
        r = max(0.0, min(r, min(w, h) / 2))
        import math as _math

        ctx.new_sub_path()
        ctx.arc(x + w - r, y + r, r, -_math.pi / 2, 0)
        ctx.arc(x + w - r, y + h - r, r, 0, _math.pi / 2)
        ctx.arc(x + r, y + h - r, r, _math.pi / 2, _math.pi)
        ctx.arc(x + r, y + r, r, _math.pi, 3 * _math.pi / 2)
        ctx.close_path()

    def _drawNodeCairo(self, ctx: Any, node: _Node) -> None:
        if node.kind == "#text":
            return
        style = self._style(node)
        if style.display == "none" or style.visibility == "hidden":
            return
        frame = self._snapFrame(node.frame)
        opacity = 1.0 if style.opacity is None else float(style.opacity)
        if opacity <= 0:
            return
        rawRadius = style.borderRadius
        radius = float(rawRadius) if isinstance(rawRadius, (int, float)) else 0.0
        ctx.save()
        self._roundedRect(ctx, frame.x, frame.y, frame.width, frame.height, radius)
        if style.overflow in {"hidden", "scroll", "auto"}:
            ctx.clip_preserve()
        if style.backgroundColor:
            r, g, b, a = self._cairoColor(style.backgroundColor, opacity)
            ctx.set_source_rgba(r, g, b, a)
            ctx.fill_preserve()
        top, right, bottom, left = self._borderEdges(style)
        if style.borderColor and max(top, right, bottom, left) > 0:
            r, g, b, a = self._cairoColor(style.borderColor, opacity)
            ctx.set_source_rgba(r, g, b, a)
            if top == right == bottom == left:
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
                for width, x1, y1, x2, y2 in edges:
                    if width <= 0:
                        continue
                    if y1 == y2:
                        y1, width = self._snapLine(y1, width)
                        y2 = y1
                    else:
                        x1, width = self._snapLine(x1, width)
                        x2 = x1
                    ctx.set_line_width(width)
                    ctx.move_to(x1, y1)
                    ctx.line_to(x2, y2)
                    ctx.stroke()
        ctx.new_path()

        if node.kind == "Text":
            self._drawTextCairo(ctx, node, style, frame, opacity)
        elif node.kind == "Image":
            self._drawImageCairo(ctx, node, frame)
        elif node.kind == "TextInput":
            self._drawTextInputCairo(ctx, node, style, frame, opacity)

        for child in node.children:
            if isinstance(child, _Node):
                self._drawNodeCairo(ctx, child)
        ctx.restore()

    def _drawTextCairo(
        self, ctx: Any, node: _Node, style: Style, frame: Frame, opacity: float
    ) -> None:
        text = "".join(
            child.text
            for child in node.children
            if isinstance(child, _Node) and child.kind == "#text"
        )
        if not text:
            return
        import cairo

        size = float(style.fontSize or 14.0)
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
        ascent = ctx.font_extents()[0]
        x = self._snap(x)
        y = self._snap(y0 + ascent)
        line = ""
        for word in text.split(" "):
            trial = word if not line else f"{line} {word}"
            ext = ctx.text_extents(trial)
            if maxWidth > 0 and ext.width > maxWidth and line:
                ctx.move_to(x, y)
                ctx.show_text(line)
                line = word
                y += lineHeight
            else:
                line = trial
        if line:
            ctx.move_to(x, y)
            ctx.show_text(line)

    def _drawImageCairo(self, ctx: Any, node: _Node, frame: Frame) -> None:
        src = node.props.get("src")
        if not src:
            return
        import cairo
        import gi

        srcText = str(src)
        try:
            if srcText.lstrip().startswith("<svg") or (
                Path(srcText).is_file() and Path(srcText).suffix.lower() == ".svg"
            ):
                gi.require_version("Rsvg", "2.0")
                from gi.repository import Rsvg

                markup = (
                    srcText if srcText.lstrip().startswith("<svg") else Path(srcText).read_text()
                )
                handle = Rsvg.Handle.new_from_data(markup.encode("utf-8"))
                viewport = Rsvg.Rectangle()
                viewport.x = frame.x
                viewport.y = frame.y
                viewport.width = frame.width
                viewport.height = frame.height
                handle.render_document(ctx, viewport)
                return
            path = Path(srcText)
            if path.is_file():
                img = cairo.ImageSurface.create_from_png(str(path))
                ctx.save()
                ctx.translate(frame.x, frame.y)
                sx = frame.width / max(img.get_width(), 1)
                sy = frame.height / max(img.get_height(), 1)
                ctx.scale(sx, sy)
                ctx.set_source_surface(img, 0, 0)
                ctx.paint()
                ctx.restore()
        except Exception:
            return

    def _drawTextInputCairo(
        self, ctx: Any, node: _Node, style: Style, frame: Frame, opacity: float
    ) -> None:
        value = str(node.props.get("value") or "")
        placeholder = str(node.props.get("placeholder") or "")
        text = value or placeholder
        if not text and not node.props.get("_focused"):
            return
        import cairo

        size = float(style.fontSize or 14.0)
        ctx.select_font_face(self._family(style), cairo.FONT_SLANT_NORMAL, cairo.FONT_WEIGHT_NORMAL)
        ctx.set_font_size(size)
        ctx.set_font_options(self._cairoFontOptions(cairo))
        color = style.color or ("#71717A" if not value else "#FAFAFA")
        r, g, b, a = self._cairoColor(color, opacity)
        ctx.set_source_rgba(r, g, b, a)
        ascent, descent = ctx.font_extents()[:2]
        x = self._snap(frame.x + 2)
        y = self._snap(frame.y + frame.height / 2 + (ascent - descent) / 2)
        if text:
            ctx.move_to(x, y)
            ctx.show_text(text)
        if node.props.get("_focused"):
            ext = ctx.text_extents(value) if value else (0, 0, 0, 0, 0, 0)
            caret_x = self._snap(x + (ext.x_advance if hasattr(ext, "x_advance") else ext[4]) + 1)
            ctx.set_line_width(1)
            ctx.move_to(caret_x, frame.y + 4)
            ctx.line_to(caret_x, frame.y + frame.height - 4)
            ctx.stroke()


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


def _walk(node: _Node) -> list[_Node]:
    out = [node]
    for child in node.children:
        if isinstance(child, _Node):
            out.extend(_walk(child))
    return out


def _hit(node: _Node, x: float, y: float) -> list[_Node]:
    hits: list[_Node] = []
    for item in _walk(node):
        f = item.frame
        if f.width <= 0 or f.height <= 0:
            continue
        if f.x <= x <= f.x + f.width and f.y <= y <= f.y + f.height:
            hits.append(item)
    return hits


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
    backend = SkiaBackend()
    state: dict[str, Any] = {"node": None, "root": None, "focused": None, "w": width, "h": height}

    def mount() -> None:
        node = backend.createInstance("View", {"style": Style(width=state["w"], height=state["h"])})
        root = Root(backend, node, size=Size(state["w"], state["h"]))
        element = app() if callable(app) else app
        root.render(element)
        state["node"] = node
        state["root"] = root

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

        def redraw() -> bool:
            node = state["node"]
            root = state["root"]
            if node is None or root is None:
                return True
            scale = 1.0
            with contextlib.suppress(Exception):
                scale = float(picture.get_scale_factor())
            width = max(state["w"], 1)
            height = max(state["h"], 1)
            texture = None
            with contextlib.suppress(Exception):
                pixels, pxWidth, pxHeight = backend.renderPixels(node, width, height, scale)
                texture = Gdk.MemoryTexture.new(
                    pxWidth,
                    pxHeight,
                    Gdk.MemoryFormat.B8G8R8A8_PREMULTIPLIED,
                    GLib.Bytes.new(pixels),
                    pxWidth * 4,
                )
            if texture is None:
                png = backend.renderPng(node, width, height, scale)
                texture = Gdk.Texture.new_from_bytes(GLib.Bytes.new(png))
            picture.set_paintable(texture)
            capture = os.environ.get("RUO_SCREENSHOT")
            if capture:
                with contextlib.suppress(OSError):
                    Path(capture).write_bytes(backend.renderPng(node, width, height, scale))
            return True

        pending = {"scheduled": False}

        def requestRedraw() -> None:
            """Coalesce redraws so a burst of events encodes a single frame."""
            if pending["scheduled"]:
                return
            pending["scheduled"] = True

            def tick() -> bool:
                pending["scheduled"] = False
                redraw()
                return False

            GLib.idle_add(tick)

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
                requestRedraw()

        def onClick(_gesture: Any, _n: int, x: float, y: float) -> None:
            node = state["node"]
            if node is None:
                return
            hits = _hit(node, x, y)
            # focus text input if clicked
            focused = None
            for item in reversed(hits):
                if item.kind == "TextInput":
                    focused = item
                    break
            prev = state.get("focused")
            if isinstance(prev, _Node):
                prev.props["_focused"] = False
                if callable(prev.props.get("onFocus")):
                    prev.props["onFocus"](False)
            if isinstance(focused, _Node):
                focused.props["_focused"] = True
                if callable(focused.props.get("onFocus")):
                    focused.props["onFocus"](True)
            state["focused"] = focused
            for item in reversed(hits):
                handler = item.props.get("onPress")
                if callable(handler):
                    handler()
                    requestRedraw()
                    return
            requestRedraw()

        def onKey(_controller: Any, keyval: int, _keycode: int, _state: int) -> bool:
            focused = state["focused"]
            if not isinstance(focused, _Node) or focused.kind != "TextInput":
                return False
            handler = focused.props.get("onChange")
            if not callable(handler):
                return False
            value = str(focused.props.get("value", ""))
            # Backspace
            if keyval == Gdk.KEY_BackSpace:
                handler(value[:-1])
                requestRedraw()
                return True
            # Return/Escape ignore for now
            if keyval in (Gdk.KEY_Return, Gdk.KEY_KP_Enter, Gdk.KEY_Escape, Gdk.KEY_Tab):
                return False
            uni = Gdk.keyval_to_unicode(keyval)
            if uni and uni >= 32:
                handler(value + chr(uni))
                requestRedraw()
                return True
            return False

        def onMotion(_controller: Any, x: float, y: float) -> None:
            node = state["node"]
            if node is None:
                return
            target = None
            pointer = "default"
            for item in reversed(_hit(node, x, y)):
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
            if isinstance(hovered, _Node) and callable(hovered.props.get("onHover")):
                hovered.props["onHover"](False)
            state["hovered"] = target
            if isinstance(target, _Node) and callable(target.props.get("onHover")):
                target.props["onHover"](True)
                requestRedraw()

        click = Gtk.GestureClick()
        click.connect("pressed", onClick)
        picture.add_controller(click)

        key = Gtk.EventControllerKey()
        key.connect("key-pressed", onKey)
        window.add_controller(key)

        motion = Gtk.EventControllerMotion()
        motion.connect("motion", onMotion)
        picture.add_controller(motion)

        window.set_child(picture)
        window.present()
        GLib.idle_add(syncSize)
        redraw()
        # Poll for size changes: works across GTK4 versions for resize,
        # maximize and monitor scale changes alike.
        GLib.timeout_add(250, syncSize)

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
                    syncSize()
                    requestRedraw()
                except Exception as exc:
                    print(f"[ruo] reload error: {exc}")
                return True

            GLib.timeout_add(400, poll)

    appGtk.connect("activate", onActivate)
    appGtk.run(None)
