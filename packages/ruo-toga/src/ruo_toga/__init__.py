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
from ruo_toga.sync import mainThreadPost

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
# Pack only knows start/center/end: these justify modes are emulated with
# expanding spacers (see _syncSpacers). Values are (at the ends, between).
_SPACER_WEIGHTS = {
    "space-between": (0, 1),
    "space-around": (1, 2),
    "space-evenly": (1, 1),
}
# Pack only knows physical alignments: logical ones map left-to-right.
_TEXT_ALIGN = {
    "left": "left",
    "start": "left",
    "center": "center",
    "right": "right",
    "end": "right",
    "justify": "justify",
}
_EDGES = ("Top", "Right", "Bottom", "Left")
_Edges = tuple[int, int, int, int]
_NO_EDGES: _Edges = (0, 0, 0, 0)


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
        # Pack has margins but no padding: a box's padding is added to its
        # children's margins (see _placeChild). Edges are (top, right,
        # bottom, left).
        self._margins: dict[int, _Edges] = {}
        self._paddings: dict[int, tuple[_Edges, bool]] = {}
        # Emulated spacing for justify modes Pack cannot express.
        self._spacers: dict[int, list[Any]] = {}
        self._justify: dict[int, str | None] = {}
        # flex-wrap emulation: the real children of a wrapping box grouped
        # into one toga.Box per line, according to the engine's frames.
        self._wrapParents: dict[int, Any] = {}
        self._wrapReal: dict[int, list[Any]] = {}
        self._wrapLines: dict[int, list[Any]] = {}
        self._wrapDirection: dict[int, str] = {}
        self._gridParents: dict[int, Any] = {}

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
        if id(parent) in self._wrapParents:
            self._appendWrapped(parent, child)
            return
        if child in parent.children:
            self.removeChild(parent, child, forget=False)
        siblings = parent.children
        previous = siblings[-1] if siblings else None
        parent.add(child)
        # Only the new last child and the former one change edges: O(1).
        if previous is not None:
            self._placeChild(parent, previous)
        self._placeChild(parent, child)
        if id(parent) in self._justify:
            self._syncSpacers(parent)

    def removeChild(self, parent: Any, child: Any, *, forget: bool = True) -> None:
        textBox = self._textBoxes.get(id(parent))
        if textBox is not None and isinstance(child, _TextNode):
            textBox.children.remove(child)
            self._syncText(textBox)
            return
        if id(parent) in self._wrapParents:
            real = self._wrapReal.get(id(parent), [])
            if child in real:
                real.remove(child)
            for line in self._wrapLines.get(id(parent), []):
                if child in line.children:
                    line.remove(child)
                    break
            self._regroup(parent)
            return
        if forget:
            self._textBoxes.pop(id(child), None)
            self._press.pop(id(child), None)
            self._gestures.pop(id(child), None)
            self._css.pop(id(child), None)
            self._margins.pop(id(child), None)
            self._paddings.pop(id(child), None)
            self._spacers.pop(id(child), None)
            self._justify.pop(id(child), None)
        siblings = parent.children
        edge = bool(siblings) and (siblings[0] is child or siblings[-1] is child)
        parent.remove(child)
        siblings = parent.children
        if edge and siblings:
            # The new first or last child takes the padding of that end.
            self._placeChild(parent, siblings[0])
            self._placeChild(parent, siblings[-1])

    def createText(self, text: str) -> _TextNode:
        return _TextNode(text, None)

    def updateText(self, node: _TextNode, text: str) -> None:
        node.text = text
        textBox = self._textBoxes.get(id(node.parent))
        if textBox is not None:
            self._syncText(textBox)

    def setFrame(self, node: Any, frame: Frame) -> None:
        """Toga owns placement: frames only drive the flex-wrap grouping."""
        node._ruoFrame = frame
        owner = getattr(node, "_ruoWrapOwner", None)
        if owner is not None:
            self._regroup(owner)

    def measureText(self, text: str, style: Style, maxWidth: float) -> Size:
        fontSize = style.fontSize or 16.0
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
        clamp = style.lineClamp
        if isinstance(clamp, int) and clamp > 0:
            lines = min(lines, clamp)
        return Size(width, lines * lineHeight)

    # -- internals ----------------------------------------------------------

    def _syncText(self, textBox: _TextBox) -> None:
        textBox.label.text = "".join(child.text for child in textBox.children)
        for child in textBox.children:
            child.parent = textBox.box

    def _applyStyle(self, widget: Any, style: Style) -> None:
        """Map *style* onto the widget's Pack.

        Every managed property is written on each update: one the style no
        longer sets goes back to Toga's default, so a class removed by a
        state change, a navigation or a hot reload does not linger.
        """
        pack = getattr(widget, "style", None)
        if not isinstance(pack, Pack):
            return
        _setPack(pack, "background_color", self._color(style.backgroundColor))
        direction = _DIRECTIONS.get(style.flexDirection or "")
        if direction is None and isinstance(widget, toga.Box):
            direction = "column"
        _setPack(pack, "direction", direction)
        _setPack(pack, "align_items", _ALIGNMENTS.get((style.alignItems or "").strip().lower()))
        _setPack(
            pack, "justify_content", _JUSTIFY.get((style.justifyContent or "").strip().lower())
        )
        self._justify[id(widget)] = (style.justifyContent or "").strip().lower() or None
        self._syncSpacers(widget)
        wrap = (style.flexWrap or "").strip().lower()
        if isinstance(widget, toga.Box):
            grid = (style.display or "").strip().lower() in ("grid", "inline-grid")
            if grid:
                # Grid reuses the wrap machinery: the engine's frames give
                # the rows and each cell's size (set in _regroup).
                self._wrapParents[id(widget)] = widget
                self._wrapReal.setdefault(id(widget), [])
                self._wrapDirection[id(widget)] = "row"
                self._gridParents[id(widget)] = widget
                _setPack(pack, "direction", "column")
            elif wrap in ("wrap", "wrap-reverse"):
                self._wrapParents[id(widget)] = widget
                self._wrapReal.setdefault(id(widget), [])
                original = direction or "column"
                self._wrapDirection[id(widget)] = original
                # The children are lines now: the box stacks them on the
                # other axis and each line keeps the original direction.
                _setPack(pack, "direction", "column" if original == "row" else "row")
            elif id(widget) in self._wrapParents:
                self._unwrap(widget)
        gap = self._px(style.gap)
        if hasattr(pack, "gap"):
            _setPack(pack, "gap", int(gap) if gap is not None else None)
        width = self._px(style.width)
        _setPack(pack, "width", int(width) if width is not None else None)
        height = self._px(style.height)
        _setPack(pack, "height", int(height) if height is not None else None)
        flex = style.flexGrow
        if style.flex is not None:
            if isinstance(style.flex, (int, float)):
                flex = float(style.flex)
            elif isinstance(style.flex, str) and style.flex.strip().lower() == "auto":
                flex = 1.0
        _setPack(pack, "flex", float(flex) if flex is not None else None)
        margins = self._edges(style, "margin")
        if self._margins.get(id(widget), _NO_EDGES) != margins:
            self._margins[id(widget)] = margins
            parent = getattr(widget, "parent", None)
            if parent is not None:
                self._placeChild(parent, widget)
            else:
                _setMargins(pack, margins)
        padding = (self._edges(style, "padding"), pack.direction == "row")
        if self._paddings.get(id(widget), (_NO_EDGES, False)) != padding:
            self._paddings[id(widget)] = padding
            for child in getattr(widget, "children", None) or ():
                self._placeChild(widget, child)
        _setPack(pack, "display", "none" if style.display == "none" else "pack")
        self._applyNativeLayer(widget, style)
        self._applyCss(widget, style)

    def _edges(self, style: Style, prop: str) -> _Edges:
        values = []
        for edge in _EDGES:
            axis = "Horizontal" if edge in ("Left", "Right") else "Vertical"
            value = self._px(getattr(style, f"{prop}{edge}"))
            if value is None:
                value = self._px(getattr(style, f"{prop}{axis}"))
            if value is None:
                value = self._px(getattr(style, prop))
            values.append(max(int(value), 0) if value is not None else 0)
        return (values[0], values[1], values[2], values[3])

    def _syncSpacers(self, widget: Any) -> None:
        """Emulate space-between/around/evenly with expanding spacers.

        Pack only knows start/center/end, but GTK gives the leftover space
        equally to the children that expand, so the gap weight is the spacer
        count: 0/1 between children is space-between, 1/2 is space-around
        (half gaps at the ends) and 1/1 is space-evenly.
        """
        if not isinstance(widget, toga.Box):
            return
        previous = self._spacers.pop(id(widget), [])
        for spacer in previous:
            if spacer in widget.children:
                widget.remove(spacer)
        weights = _SPACER_WEIGHTS.get(self._justify.get(id(widget)) or "")
        if weights is None:
            if previous:
                for child in widget.children:
                    self._placeChild(widget, child)
            return
        start, between = weights
        children = list(widget.children)
        if len(children) < 2:
            return
        positions: list[int] = [0] * start
        for index in range(len(children) - 1):
            positions.extend([index + 1] * between)
        positions.extend([len(children)] * start)

        spacers: list[Any] = []
        # Reverse order: inserting at a higher index never shifts the lower ones.
        for position in reversed(positions):
            spacer = toga.Box()
            native = getattr(getattr(spacer, "_impl", None), "native", None)
            if native is not None:
                with contextlib.suppress(Exception):
                    native.set_hexpand(True)
            widget.insert(position, spacer)
            spacers.append(spacer)
        self._spacers[id(widget)] = spacers
        # The end spacers now carry the box's padding.
        for child in widget.children:
            self._placeChild(widget, child)

    def _lineBox(self, parent: Any) -> Any:
        """An empty line container keeping the parent's original direction."""
        direction = self._wrapDirection.get(id(parent), "row")
        return toga.Box(style=Pack(direction=direction))

    def _appendWrapped(self, parent: Any, child: Any) -> None:
        """Add *child* to a wrapping box; it is grouped into a line."""
        real = self._wrapReal.setdefault(id(parent), [])
        if child in real:
            real.remove(child)
        real.append(child)
        lines = self._wrapLines.setdefault(id(parent), [])
        if not lines:
            line = self._lineBox(parent)
            lines.append(line)
            parent.add(line)
        child._ruoWrapOwner = parent
        self._regroup(parent)

    def _regroup(self, parent: Any) -> None:
        """Group the children into lines from their frames, top to bottom."""
        real = self._wrapReal.get(id(parent), [])
        lines = self._wrapLines.setdefault(id(parent), [])
        if not real:
            for line in lines:
                if line in parent.children:
                    parent.remove(line)
            lines.clear()
            return

        def position(child: Any) -> tuple[float, float, int]:
            frame = getattr(child, "_ruoFrame", None)
            if frame is None:
                return (float("inf"), 0.0, real.index(child))
            return (round(frame.y, 1), frame.x, real.index(child))

        ordered = sorted(real, key=position)
        groups: list[list[Any]] = []
        currentLine: float | None = None
        for child in ordered:
            top = position(child)[0]
            if top != currentLine:
                groups.append([])
                currentLine = top
            groups[-1].append(child)

        while len(lines) < len(groups):
            line = self._lineBox(parent)
            lines.append(line)
            parent.add(line)
        while len(lines) > len(groups):
            line = lines.pop()
            if line in parent.children:
                parent.remove(line)

        for line, members in zip(lines, groups, strict=False):
            for member in members:
                if member in line.children:
                    line.remove(member)
            for member in members:
                for other in lines:
                    if other is not line and member in other.children:
                        other.remove(member)
                line.add(member)
                member._ruoWrapOwner = parent
                if id(parent) in self._gridParents:
                    # The engine's frames are the grid geometry: give each
                    # cell its computed size so the columns align.
                    frame = getattr(member, "_ruoFrame", None)
                    pack = getattr(member, "style", None)
                    if frame is not None and isinstance(pack, Pack):
                        _setPack(pack, "width", max(int(frame.width), 0))
                        _setPack(pack, "height", max(int(frame.height), 0))

    def _unwrap(self, widget: Any) -> None:
        """Put the children back directly under *widget* (no longer wrapping)."""
        key = id(widget)
        self._wrapParents.pop(key, None)
        self._wrapDirection.pop(key, None)
        self._gridParents.pop(key, None)
        real = self._wrapReal.pop(key, [])
        for line in self._wrapLines.pop(key, []):
            for child in list(line.children):
                line.remove(child)
            if line in widget.children:
                widget.remove(line)
        for child in real:
            child._ruoWrapOwner = None
            widget.add(child)

    def _placeChild(self, parent: Any, child: Any) -> None:
        """Set *child*'s margins: its own plus *parent*'s padding.

        Every child gets the cross-axis padding; the first and the last get
        the main-axis start and end padding, so the box keeps its inset.
        """
        pack = getattr(child, "style", None)
        if not isinstance(pack, Pack):
            return
        top, right, bottom, left = self._margins.get(id(child), _NO_EDGES)
        padding, row = self._paddings.get(id(parent), (_NO_EDGES, False))
        if padding != _NO_EDGES:
            siblings = parent.children
            first = bool(siblings) and siblings[0] is child
            last = bool(siblings) and siblings[-1] is child
            padTop, padRight, padBottom, padLeft = padding
            if row:
                top, bottom = top + padTop, bottom + padBottom
                left += padLeft if first else 0
                right += padRight if last else 0
            else:
                left, right = left + padLeft, right + padRight
                top += padTop if first else 0
                bottom += padBottom if last else 0
        _setMargins(pack, (top, right, bottom, left))

    def _applyNativeLayer(self, widget: Any, style: Style) -> None:
        """What Toga's Pack cannot express, set on the UIKit view itself.

        Rounded corners and opacity today (reset when unset); borders,
        shadows and padding need more mapping (see the README). No-op on
        GTK, which has its own CSS.
        """
        native = getattr(getattr(widget, "_impl", None), "native", None)
        layer = getattr(native, "layer", None)
        if native is None or layer is None:
            return
        radius = self._px(style.borderRadius)
        with contextlib.suppress(Exception):
            layer.cornerRadius = float(radius) if radius is not None else 0.0
        opacity = style.opacity
        alpha = 1.0
        if isinstance(opacity, (int, float)) and not isinstance(opacity, bool):
            alpha = max(0.0, min(float(opacity), 1.0))
        with contextlib.suppress(Exception):
            native.alpha = alpha

    def _applyTextStyle(self, label: toga.Label, style: Style) -> None:
        pack = label.style
        _setPack(pack, "color", self._color(style.color))
        _setPack(pack, "font_size", int(style.fontSize) if style.fontSize is not None else None)
        _setPack(pack, "font_weight", _fontWeight(style.fontWeight))
        _setPack(pack, "font_family", (style.fontFamily or "").strip() or None)
        align = (style.textAlign or "").strip().lower()
        _setPack(pack, "text_align", _TEXT_ALIGN.get(align))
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
        clip = style.clipPath
        if isinstance(clip, str):
            shape = clip.strip().lower()
            if radius is None and shape.startswith(("circle(", "ellipse(")):
                # GTK rejects clip-path; a 50% radius is the closest it gets
                # to a circular clip (an ellipse on a non-square box).
                rules.append("border-radius: 50%;")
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
        # Padding is emulated with the children's margins (_placeChild).
        if style.opacity is not None:
            rules.append(f"opacity: {style.opacity};")
        bg = self._cssColor(style.backgroundColor)
        if bg is not None:
            rules.append(f"background-color: {bg};")
        # What GTK's CSS can express on top of Pack (probed against GTK4):
        # shadows, gradients, transforms and filters. clip-path is rejected
        # by the GTK parser, so it stays web-only for now.
        shadow = style.boxShadow
        if isinstance(shadow, str) and shadow.strip():
            rules.append(f"box-shadow: {shadow};")
        background = style.backgroundImage
        if isinstance(background, str) and background.strip() and "url(" not in background.lower():
            # url() would make GTK fetch a resource: only gradients go native.
            rules.append(f"background-image: {background};")
        transform = style.transform
        if isinstance(transform, str) and transform.strip():
            rules.append(f"transform: {transform};")
        filterValue = style.filter
        if isinstance(filterValue, str) and filterValue.strip():
            rules.append(f"filter: {filterValue};")
        textShadow = style.textShadow
        if isinstance(textShadow, str) and textShadow.strip():
            rules.append(f"text-shadow: {textShadow};")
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


def _setMargins(pack: Pack, margins: _Edges) -> None:
    for edge, value in zip(_EDGES, margins, strict=True):
        _setPack(pack, f"margin_{edge.lower()}", value or None)


def _setPack(pack: Pack, name: str, value: Any) -> None:
    """Set a Pack property, or restore Toga's default when *value* is None.

    A value Toga rejects resets the property too: one bad class never
    aborts the whole render.
    """
    if value is not None:
        # Unchanged values are skipped: every write re-applies the style.
        if name in pack and getattr(pack, name, None) == value:
            return
        try:
            setattr(pack, name, value)
            return
        except (ValueError, TypeError, AttributeError):
            pass
    if name in pack:
        with contextlib.suppress(AttributeError, KeyError, ValueError):
            delattr(pack, name)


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
        # Timers, async components and springs come back on the UI thread.
        root.post = mainThreadPost(app.loop)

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
