"""Toga backend for Ruo.

Maps the Ruo primitives to native Toga widgets. Toga owns widget placement
for now: frames computed by the Ruo layout engine are applied as size hints,
and exact positioning will arrive with the Skia renderer.
"""

from __future__ import annotations

import contextlib
import importlib
import math
import sys
from collections.abc import Callable, Mapping
from dataclasses import dataclass, field
from pathlib import Path
from typing import Any

import toga
from toga.style import Pack

from ruo import DEFAULT_THEME, Element, Root, Style, Theme
from ruo.layout import Frame, Size

__all__ = ["TogaBackend", "run"]

_DIRECTIONS = {"row": "row", "column": "column"}
_ALIGNMENTS = {
    "flex-start": "start",
    "start": "start",
    "center": "center",
    "flex-end": "end",
    "end": "end",
}
_JUSTIFY = {
    "flex-start": "start",
    "start": "start",
    "center": "center",
    "flex-end": "end",
    "end": "end",
}
_EDGES = ("Top", "Right", "Bottom", "Left")


@dataclass
class _TextNode:
    """A text child of a ``<Text>`` host node."""

    text: str
    parent: Any


@dataclass
class _TextBox:
    """The box and label that render a ``<Text>``."""

    box: toga.Box
    label: toga.Label
    children: list[_TextNode] = field(default_factory=list)


class TogaBackend:
    """Ruo host backend implemented with Toga."""

    name: str = "toga"

    def __init__(self, theme: Theme = DEFAULT_THEME) -> None:
        self.theme = theme
        self._textBoxes: dict[int, _TextBox] = {}
        self._press: dict[int, Callable[[], None]] = {}
        self._gestures: dict[int, Any] = {}
        self._css: dict[int, tuple[str, Any]] = {}

    # -- tree ---------------------------------------------------------------

    def createInstance(self, kind: str, props: Mapping[str, Any]) -> Any:
        if kind == "View":
            node: Any = toga.Box(style=Pack(direction="column"))
        elif kind == "Text":
            label = toga.Label("")
            box = toga.Box(children=[label], style=Pack(direction="column", align_items="start"))
            self._textBoxes[id(box)] = _TextBox(box, label)
            node = box
        elif kind == "Input":
            node = toga.TextInput()
        elif kind == "Button":
            node = toga.Button("")
        elif kind == "Image":
            node = toga.ImageView()
        else:
            raise ValueError(f"unknown host component: {kind}")
        self.updateInstance(node, props, {})
        return node

    def updateInstance(
        self, node: Any, props: Mapping[str, Any], previous: Mapping[str, Any]
    ) -> None:
        style = props.get("style")
        textBox = self._textBoxes.get(id(node))
        if isinstance(style, Style):
            if textBox is None:
                self._applyStyle(node, style)
            else:
                self._applyStyle(textBox.box, style)
                self._applyTextStyle(textBox.label, style)

        press = props.get("onPress")
        if press is not previous.get("onPress"):
            if isinstance(node, toga.Button):
                pass
            else:
                self._setPress(node, press if callable(press) else None)

        if isinstance(node, toga.TextInput):
            if props.get("value") != previous.get("value"):
                node.value = str(props.get("value", ""))
            if props.get("placeholder") != previous.get("placeholder"):
                node.placeholder = str(props.get("placeholder", ""))
            change = props.get("onChange")
            if change is not previous.get("onChange"):
                if callable(change):

                    def _on_change(widget: Any, **_: Any) -> None:
                        change(widget.value)

                    node.on_change = _on_change
                else:
                    node.on_change = None
        if isinstance(node, toga.Button):
            label = props.get("label", props.get("children"))
            if label is not None and str(label) != str(
                previous.get("label", previous.get("children", ""))
            ):
                node.text = str(label)
            if press is not previous.get("onPress"):
                if callable(press):
                    node.on_press = lambda *_: press()
                else:
                    node.on_press = None
        if isinstance(node, toga.ImageView) and props.get("src") != previous.get("src"):
            source = props.get("src")
            node.image = self._image(str(source), style) if source else None

    def appendChild(self, parent: Any, child: Any) -> None:
        textBox = self._textBoxes.get(id(parent))
        if textBox is not None and isinstance(child, _TextNode):
            textBox.children.append(child)
            self._syncText(textBox)
            return
        if child in parent.children:
            parent.remove(child)
        parent.add(child)

    def removeChild(self, parent: Any, child: Any) -> None:
        textBox = self._textBoxes.get(id(parent))
        if textBox is not None and isinstance(child, _TextNode):
            textBox.children.remove(child)
            self._syncText(textBox)
            return
        self._textBoxes.pop(id(child), None)
        self._press.pop(id(child), None)
        self._gestures.pop(id(child), None)
        self._css.pop(id(child), None)
        parent.remove(child)

    def createText(self, text: str) -> _TextNode:
        return _TextNode(text, None)

    def updateText(self, node: _TextNode, text: str) -> None:
        node.text = text
        textBox = self._textBoxes.get(id(node.parent))
        if textBox is not None:
            self._syncText(textBox)

    def setFrame(self, node: Any, frame: Frame) -> None:
        """Toga owns placement: frames are ignored until the Skia renderer."""

    def measureText(self, text: str, style: Style, maxWidth: float) -> Size:
        fontSize = style.fontSize or 14.0
        charWidth = fontSize * 0.55
        rawLineHeight = style.lineHeight
        lineHeight = (
            float(rawLineHeight) if isinstance(rawLineHeight, (int, float)) else fontSize * 1.4
        )
        width = len(text) * charWidth
        lines = 1
        if maxWidth > 0 and width > maxWidth:
            lines = math.ceil(width / maxWidth)
            width = maxWidth
        return Size(width, lines * lineHeight)

    # -- internals ----------------------------------------------------------

    def _syncText(self, textBox: _TextBox) -> None:
        textBox.label.text = "".join(child.text for child in textBox.children)
        for child in textBox.children:
            child.parent = textBox.box

    def _applyStyle(self, widget: Any, style: Style) -> None:
        pack = getattr(widget, "style", None)
        if not isinstance(pack, Pack):
            return
        color = self._color(style.backgroundColor)
        if color is not None:
            pack.background_color = color
        direction = _DIRECTIONS.get(style.flexDirection or "")
        if direction is not None:
            pack.direction = direction
        elif isinstance(widget, toga.Box):
            pack.direction = "column"
        align_raw = (style.alignItems or "stretch").strip().lower()
        align = {
            "stretch": None,  # Toga/Pack default
            "start": "start",
            "flex-start": "start",
            "center": "center",
            "end": "end",
            "flex-end": "end",
        }.get(align_raw)
        if align is not None:
            pack.align_items = align
        justify_raw = (style.justifyContent or "flex-start").strip().lower()
        justify = {
            "start": "start",
            "flex-start": "start",
            "center": "center",
            "end": "end",
            "flex-end": "end",
            "space-between": None,
            "space-around": None,
            "space-evenly": None,
        }.get(justify_raw)
        if justify is not None:
            pack.justify_content = justify
        gap = self._px(style.gap)
        if gap is not None and hasattr(pack, "gap"):
            pack.gap = int(gap)
        width = self._px(style.width)
        if width is not None:
            pack.width = int(width)
        height = self._px(style.height)
        if height is not None:
            pack.height = int(height)
        flex = style.flexGrow
        if style.flex is not None:
            if isinstance(style.flex, (int, float)):
                flex = float(style.flex)
            elif isinstance(style.flex, str) and style.flex.strip().lower() == "auto":
                flex = 1.0
        if flex is not None:
            pack.flex = float(flex)
        for edge in _EDGES:
            margin = self._px(getattr(style, f"margin{edge}"))
            if margin is None:
                if edge in ("Left", "Right"):
                    margin = self._px(style.marginHorizontal)
                else:
                    margin = self._px(style.marginVertical)
            if margin is None:
                margin = self._px(style.margin)
            if margin is not None:
                setattr(pack, f"margin_{edge.lower()}", int(margin))
            padding = self._px(getattr(style, f"padding{edge}"))
            if padding is None:
                if edge in ("Left", "Right"):
                    padding = self._px(style.paddingHorizontal)
                else:
                    padding = self._px(style.paddingVertical)
            if padding is None:
                padding = self._px(style.padding)
            if padding is not None:
                with contextlib.suppress(Exception):
                    setattr(pack, f"padding_{edge.lower()}", int(padding))
        pack.display = "none" if style.display == "none" else "pack"
        self._applyNativeLayer(widget, style)
        self._applyCss(widget, style)

    def _applyNativeLayer(self, widget: Any, style: Style) -> None:
        """What Toga's Pack cannot express, set on the UIKit view itself.

        Rounded corners and opacity today; borders, shadows and padding need
        more mapping (see the README). No-op on GTK, which has its own CSS.
        """
        native = getattr(getattr(widget, "_impl", None), "native", None)
        layer = getattr(native, "layer", None)
        if layer is None:
            return
        radius = self._px(style.borderRadius)
        if radius is not None:
            with contextlib.suppress(Exception):
                layer.cornerRadius = float(radius)
        if style.opacity is not None:
            with contextlib.suppress(Exception):
                native.alpha = float(style.opacity)

    def _applyTextStyle(self, label: toga.Label, style: Style) -> None:
        pack = label.style
        color = self._color(style.color)
        if color is not None:
            pack.color = color
        if style.fontSize is not None:
            pack.font_size = int(style.fontSize)
        weight = _fontWeight(style.fontWeight)
        if weight is not None:
            pack.font_weight = weight
        if style.fontFamily is not None:
            pack.font_family = style.fontFamily
        if style.textAlign is not None:
            pack.text_align = style.textAlign
        native = getattr(getattr(label, "_impl", None), "native", None)
        if native is not None and hasattr(native, "set_selectable"):
            with contextlib.suppress(Exception):
                native.set_selectable((style.userSelect or "auto") != "none")

    def _applyCss(self, widget: Any, style: Style) -> None:
        gtk = _gtk()
        native = getattr(getattr(widget, "_impl", None), "native", None)
        if gtk is None or native is None:
            return
        css = " ".join(self._cssRules(style))
        previous = self._css.get(id(widget))
        if previous is not None and previous[0] == css:
            return
        context = native.get_style_context()
        if previous is not None:
            context.remove_provider(previous[1])
        if not css:
            self._css.pop(id(widget), None)
            return
        name = f"ruo-{id(widget)}"
        context.add_class(name)
        provider = gtk.CssProvider()
        provider.load_from_data(f".{name} {{ {css} }}".encode())
        context.add_provider(provider, gtk.STYLE_PROVIDER_PRIORITY_APPLICATION)
        self._css[id(widget)] = (css, provider)

    def _cssRules(self, style: Style) -> list[str]:
        rules: list[str] = []
        radius = self._px(style.borderRadius)
        if radius is not None:
            rules.append(f"border-radius: {int(radius)}px;")
        borderColor = self._cssColor(style.borderColor) or "rgba(255, 255, 255, 0.1)"
        width = self._px(style.borderWidth)
        if width is not None:
            rules.append(f"border: {int(width)}px solid {borderColor};")
        baseStyle = style.borderStyle or "solid"
        for edge in _EDGES:
            edgeWidth = self._px(getattr(style, f"border{edge}Width"))
            edgeColorValue = getattr(style, f"border{edge}Color")
            edgeStyleValue = getattr(style, f"border{edge}Style")
            if edgeWidth is None and edgeColorValue is None and edgeStyleValue is None:
                continue
            effectiveWidth = edgeWidth if edgeWidth is not None else (width or 0)
            if effectiveWidth <= 0:
                continue
            edgeColor = self._cssColor(edgeColorValue) or borderColor
            edgeStyle = edgeStyleValue or baseStyle
            rules.append(f"border-{edge.lower()}: {int(effectiveWidth)}px {edgeStyle} {edgeColor};")
        for edge in _EDGES:
            padding = self._px(getattr(style, f"padding{edge}"))
            if padding is None:
                if edge in ("Left", "Right"):
                    padding = self._px(style.paddingHorizontal)
                else:
                    padding = self._px(style.paddingVertical)
            if padding is None:
                padding = self._px(style.padding)
            if padding is not None:
                rules.append(f"padding-{edge.lower()}: {int(padding)}px;")
        if style.opacity is not None:
            rules.append(f"opacity: {style.opacity};")
        bg = self._cssColor(style.backgroundColor)
        if bg is not None:
            rules.append(f"background-color: {bg};")
        fg = self._cssColor(style.color)
        if fg is not None:
            rules.append(f"color: {fg};")
        decoration = style.textDecorationLine
        if decoration:
            rules.append(f"text-decoration-line: {decoration};")
            if style.textDecorationStyle:
                rules.append(f"text-decoration-style: {style.textDecorationStyle};")
            decorationColor = self._cssColor(style.textDecorationColor)
            if decorationColor is not None:
                rules.append(f"text-decoration-color: {decorationColor};")
        underlineOffset = self._px(style.textUnderlineOffset)
        if underlineOffset is not None:
            rules.append(f"text-underline-offset: {int(underlineOffset)}px;")
        outlineWidth = self._px(style.outlineWidth)
        if outlineWidth is not None and outlineWidth > 0:
            outlineColor = (
                self._cssColor(style.outlineColor) or self._cssColor(style.color) or "currentColor"
            )
            outlineStyle = style.outlineStyle or "solid"
            rules.append(f"outline: {int(outlineWidth)}px {outlineStyle} {outlineColor};")
            outlineOffset = self._px(style.outlineOffset)
            if outlineOffset is not None:
                rules.append(f"outline-offset: {int(outlineOffset)}px;")
        if style.mixBlendMode:
            rules.append(f"mix-blend-mode: {style.mixBlendMode};")
        if style.isolation:
            rules.append(f"isolation: {style.isolation};")
        wordSpacing = self._px(style.wordSpacing)
        if wordSpacing is not None:
            rules.append(f"word-spacing: {int(wordSpacing)}px;")
        fontStyle = str(style.fontStyle or "normal").strip().lower()
        if fontStyle in ("italic", "oblique"):
            rules.append(f"font-style: {fontStyle};")
        if style.fontWeight is not None:
            rules.append(f"font-weight: {style.fontWeight};")
        return rules

    def _cssColor(self, value: str | None) -> str | None:
        color = self._color(value)
        if color is None:
            return None
        if len(color) == 9 and color.startswith("#"):
            red, green, blue = (int(color[index : index + 2], 16) for index in (1, 3, 5))
            alpha = int(color[7:9], 16) / 255
            return f"rgba({red}, {green}, {blue}, {alpha:.2f})"
        return color

    def _image(self, source: str, style: Style | None) -> Any:
        size = 18
        if style is not None:
            width = self._px(style.width)
            height = self._px(style.height)
            if width is not None and height is not None:
                size = int(min(width, height))
        if source.lstrip().startswith("<svg"):
            pixbuf = _svgMarkupPixbuf(source, size)
            if pixbuf is not None:
                return toga.Image(pixbuf)
        if source.lower().endswith(".svg"):
            pixbuf = _svgPixbuf(Path(source), size)
            if pixbuf is not None:
                return toga.Image(pixbuf)
        return toga.Image(source)

    def _px(self, value: Any) -> float | None:
        if value is None:
            return None
        resolved = self.theme.resolveLength(value)
        if isinstance(resolved, (int, float)):
            return float(resolved)
        return None

    def _color(self, value: str | None) -> str | None:
        if value is None or not value.strip():
            return None
        resolved = self.theme.resolveColor(value)
        if resolved is None or "/" in resolved:
            return None
        return resolved

    def _setPress(self, node: Any, handler: Callable[[], None] | None) -> None:
        key = id(node)
        if handler is None:
            self._press.pop(key, None)
            return
        self._press[key] = handler
        native = getattr(getattr(node, "_impl", None), "native", None)
        gtk = _gtk()
        gdk = _gdk()
        # best-effort pointer cursor
        if gdk is not None and native is not None:
            with contextlib.suppress(Exception):
                if hasattr(native, "set_cursor_from_name"):
                    native.set_cursor_from_name("pointer")
                elif hasattr(gdk, "Cursor") and hasattr(native, "get_window"):
                    window = native.get_window()
                    if window is not None:
                        window.set_cursor(gdk.Cursor.new_from_name(window.get_display(), "pointer"))
        if key in self._gestures:
            return
        if gtk is None or native is None:
            return

        def callback(*_: Any) -> None:
            self._press.get(key, lambda: None)()

        if hasattr(native, "add_controller"):  # GTK4
            gesture = gtk.GestureClick()
            gesture.connect("pressed", callback)
            native.add_controller(gesture)
            self._gestures[key] = gesture
        else:  # GTK3
            if gdk is not None:
                with contextlib.suppress(Exception):
                    native.add_events(gdk.EventMask.BUTTON_PRESS_MASK)

            def _gtk3_press(*_: Any) -> bool:
                callback()
                return True

            self._gestures[key] = native.connect("button-press-event", _gtk3_press)


def _fontWeight(value: int | str | None) -> str | None:
    if value is None:
        return None
    if isinstance(value, int):
        return "bold" if value >= 600 else "normal"
    return value if value in {"normal", "bold"} else None


def _gtk() -> Any:
    try:
        return importlib.import_module("gi.repository.Gtk")
    except ImportError:
        return None


def _gdk() -> Any:
    try:
        return importlib.import_module("gi.repository.Gdk")
    except ImportError:
        return None


def _svgHandle(data: bytes) -> Any:
    try:
        gi = importlib.import_module("gi")
        gi.require_version("Rsvg", "2.0")
        rsvg = importlib.import_module("gi.repository.Rsvg")
    except (ImportError, ValueError):
        return None
    try:
        return rsvg.Handle.new_from_data(data)
    except Exception:
        return None


def _renderSvg(handle: Any, size: int) -> Any:
    try:
        rsvg = importlib.import_module("gi.repository.Rsvg")
        gdk = importlib.import_module("gi.repository.Gdk")
        cairo = importlib.import_module("cairo")
    except ImportError:
        return None
    surface = cairo.ImageSurface(cairo.FORMAT_ARGB32, size, size)
    context = cairo.Context(surface)
    viewport = rsvg.Rectangle()
    viewport.x = 0
    viewport.y = 0
    viewport.width = size
    viewport.height = size
    handle.render_document(context, viewport)
    surface.flush()
    return gdk.pixbuf_get_from_surface(surface, 0, 0, size, size)


def _svgPixbuf(path: Path, size: int) -> Any:
    """Rasterize an SVG icon with Rsvg when the platform provides it."""
    handle = _svgHandle(path.read_bytes())
    if handle is None:
        return None
    return _renderSvg(handle, size)


def _svgMarkupPixbuf(markup: str, size: int) -> Any:
    """Rasterize inline SVG markup with Rsvg."""
    handle = _svgHandle(markup.encode("utf-8"))
    if handle is None:
        return None
    return _renderSvg(handle, size)


def _removeDefaultCommands(app: toga.App) -> None:
    """Remove default menu actions so the window chrome stays minimal."""
    hiddenGroups = {
        group
        for group in (getattr(toga.Group, "APP", None), getattr(toga.Group, "HELP", None))
        if group is not None
    }
    for command in list(app.commands):
        if not isinstance(command, toga.Command):
            continue
        group = getattr(command, "group", None)
        if group in hiddenGroups or command.id in {
            "about",
            "exit",
            "preferences",
            "visit_homepage",
        }:
            app.commands.discard(command)


_IGNORED = {".git", ".mypy_cache", ".ruff_cache", ".venv", "__pycache__", "node_modules", "tmp"}


def _snapshot(root: Path) -> dict[Path, int]:
    files: dict[Path, int] = {}
    for path in sorted(root.rglob("*.py")):
        if any(part in _IGNORED for part in path.relative_to(root).parts):
            continue
        try:
            files[path] = path.stat().st_mtime_ns
        except OSError:
            continue
    return files


def _purgeModules(root: Path) -> None:
    resolved = root.resolve()
    for name, module in list(sys.modules.items()):
        origin = getattr(module, "__file__", None)
        if origin is None:
            continue
        try:
            path = Path(origin).resolve()
        except OSError:
            continue
        if path.is_relative_to(resolved):
            del sys.modules[name]


def _glib() -> Any:
    try:
        return importlib.import_module("gi.repository.GLib")
    except ImportError:
        return None


def run(
    element: Element | Callable[[], Element],
    *,
    title: str = "Ruo",
    size: tuple[int, int] = (390, 844),
    watch: Path | None = None,
) -> None:
    """Mount an element in a Toga window and start the event loop.

    When *watch* is a directory, Python files under it are polled and the app
    is re-rendered on change. Pass a callable *element* so the re-render picks
    up the updated module.
    """
    backend = TogaBackend()

    def startup(app: toga.App, **kwargs: Any) -> toga.Widget:
        _removeDefaultCommands(app)
        window = app.main_window
        if not isinstance(window, toga.MainWindow):
            raise RuntimeError("the main window is not available")
        container = toga.Box(style=Pack(direction="column", flex=1))
        root = Root(backend, container, size=Size(*size))

        def current() -> Element:
            if isinstance(element, Element):
                return element
            return element()

        def onResize(currentWindow: toga.Window, **kwargs: Any) -> None:
            width = max(int(currentWindow.size.width), 1)
            height = max(int(currentWindow.size.height), 1)
            root.setSize(Size(width, height))

        window.size = size
        window.on_resize = onResize
        root.render(current())
        window.on_resize(window)

        if watch is not None:
            state = _snapshot(watch)

            def tick() -> bool:
                nonlocal state
                currentState = _snapshot(watch)
                if currentState == state:
                    return True
                state = currentState
                _purgeModules(watch)
                try:
                    root.render(current())
                except Exception:
                    import traceback

                    traceback.print_exc()
                return True

            glib = _glib()
            if glib is not None:
                glib.timeout_add(400, tick)

        return container

    toga.App(formal_name=title, app_id="org.ruolab.ruo", startup=startup).main_loop()
