"""Skia renderer backend for Ruo.

This backend renders the laid-out Ruo tree with Skia. Unlike the Toga backend,
it uses the frames computed by the Ruo layout engine, so positioning, sizing,
clipping and painting are controlled by Ruo.
"""

from __future__ import annotations

import math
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

    def renderPng(self, node: _Node, width: int, height: int) -> bytes:
        """Render the tree to PNG bytes."""
        if skia is not None:
            surface = skia.Surface(int(width), int(height))
            canvas = surface.getCanvas()
            canvas.clear(self._skColor("#09090B"))
            self._drawNode(canvas, node)
            image = surface.makeImageSnapshot()
            data = image.encodeToData()
            if data is None:
                raise RuntimeError("failed to encode Skia image")
            return bytes(data)
        return self._renderPngCairo(node, width, height)

    def _renderPngCairo(self, node: _Node, width: int, height: int) -> bytes:
        try:
            import cairo
        except Exception as exc:  # pragma: no cover - depends on system libs
            raise RuntimeError(
                "Skia rendering requires skia-python, or pycairo for the fallback renderer."
            ) from exc

        from io import BytesIO

        surface = cairo.ImageSurface(cairo.FORMAT_ARGB32, int(width), int(height))
        ctx = cairo.Context(surface)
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
        frame = node.frame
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

        rawBorder = style.borderWidth
        borderWidth = float(rawBorder) if isinstance(rawBorder, (int, float)) else 0.0
        if style.borderColor and borderWidth > 0:
            paint = skia.Paint(
                AntiAlias=True,
                Color=self._skColor(style.borderColor, 1.0),
                Style=skia.Paint.kStroke_Style,
                StrokeWidth=borderWidth,
            )
            canvas.drawRRect(rrect, paint)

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

    def _font(self, style: Style) -> Any:
        assert skia is not None
        size = float(style.fontSize or 14.0)
        weight = style.fontWeight
        skWeight = skia.FontStyle.kNormal_Weight
        if isinstance(weight, (int, float)):
            skWeight = int(weight)
        elif isinstance(weight, str) and weight.lower() in {"bold", "semibold", "700", "600"}:
            skWeight = 700
        typeface = skia.Typeface(None, skia.FontStyle(skWeight, 5, skia.FontStyle.kUpright_Slant))
        return skia.Font(typeface, size)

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
        x = frame.x
        y = frame.y + float(style.fontSize or 14.0)
        maxWidth = frame.width if frame.width > 0 else 0.0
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
        value = str(node.props.get("value") or node.props.get("placeholder") or "")
        if not value:
            return
        font = self._font(style)
        color = style.color or ("#71717A" if not node.props.get("value") else "#FAFAFA")
        paint = skia.Paint(AntiAlias=True, Color=self._skColor(color, 1.0))
        y = frame.y + frame.height / 2 + float(style.fontSize or 14.0) * 0.35
        canvas.drawString(value, frame.x + 8, y, font, paint)

    def _loadImage(self, src: str, frame: Frame) -> Any:
        if skia is None:
            return None
        if src.lstrip().startswith("<svg"):
            return _rasterSvgMarkup(src, frame)
        path = Path(src)
        if path.is_file() and path.suffix.lower() == ".svg":
            return _rasterSvgMarkup(path.read_text(), frame)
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
        frame = node.frame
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
        rawBorder = style.borderWidth
        borderWidth = float(rawBorder) if isinstance(rawBorder, (int, float)) else 0.0
        if style.borderColor and borderWidth > 0:
            r, g, b, a = self._cairoColor(style.borderColor, opacity)
            ctx.set_source_rgba(r, g, b, a)
            ctx.set_line_width(borderWidth)
            ctx.stroke_preserve()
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
        ctx.select_font_face("Sans", cairo.FONT_SLANT_NORMAL, weight)
        ctx.set_font_size(size)
        rawLineHeight = style.lineHeight
        lineHeight = float(rawLineHeight) if isinstance(rawLineHeight, (int, float)) else size * 1.4
        r, g, b, a = self._cairoColor(style.color or "#FAFAFA", opacity)
        ctx.set_source_rgba(r, g, b, a)
        x = frame.x
        y = frame.y + size
        maxWidth = frame.width if frame.width > 0 else 0.0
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
        value = str(node.props.get("value") or node.props.get("placeholder") or "")
        if not value:
            return
        import cairo

        size = float(style.fontSize or 14.0)
        ctx.select_font_face("Sans", cairo.FONT_SLANT_NORMAL, cairo.FONT_WEIGHT_NORMAL)
        ctx.set_font_size(size)
        color = style.color or ("#71717A" if not node.props.get("value") else "#FAFAFA")
        r, g, b, a = self._cairoColor(color, opacity)
        ctx.set_source_rgba(r, g, b, a)
        ctx.move_to(frame.x + 8, frame.y + frame.height / 2 + size * 0.35)
        ctx.show_text(value)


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


def run(
    app: Element | Callable[[], Element],
    *,
    title: str = "Ruo",
    size: tuple[int, int] = (800, 600),
    watch: Path | None = None,
) -> None:
    """Render a Ruo tree with Skia and display it in a GTK window."""
    import gi

    gi.require_version("Gtk", "4.0")
    from gi.repository import Gdk, GLib, Gtk

    width, height = size
    backend = SkiaBackend()

    def mount() -> tuple[Any, Root]:
        node = backend.createInstance("View", {"style": Style(width=width, height=height)})
        root = Root(backend, node, size=Size(width, height))
        element = app() if callable(app) else app
        root.render(element)
        return node, root

    rootNode, _root = mount()
    state: dict[str, Any] = {"node": rootNode}

    appGtk = Gtk.Application(application_id="dev.ruo.skia")

    def onActivate(application: Gtk.Application) -> None:
        window = Gtk.ApplicationWindow(application=application, title=title)
        window.set_default_size(width, height)
        picture = Gtk.Picture()
        picture.set_can_shrink(False)

        def redraw() -> bool:
            png = backend.renderPng(state["node"], width, height)
            texture = Gdk.Texture.new_from_bytes(GLib.Bytes.new(png))
            picture.set_paintable(texture)
            return True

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
                # reload modules under watch dir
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
                    state["node"], _ = mount()
                    redraw()
                except Exception as exc:
                    print(f"[ruo] reload error: {exc}")
                return True

            GLib.timeout_add(400, poll)

        window.set_child(picture)
        window.present()

    appGtk.connect("activate", onActivate)
    appGtk.run(None)
