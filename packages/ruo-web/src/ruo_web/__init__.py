"""Web backend for Ruo: a serializable host tree rendered as DOM by a browser.

The Python app owns the state; the browser only paints the tree it receives and
sends events back. This module contains the backend itself, the server lives in
:mod:`ruo_web.server`.
"""

from __future__ import annotations

import itertools
from collections.abc import Mapping
from dataclasses import dataclass, field
from typing import Any

from ruo.layout import Frame, Size
from ruo.style import Style

__all__ = ["WebBackend", "WebNode", "WebText", "serialize"]

_nextId = itertools.count(1)


@dataclass
class WebText:
    """A text node in the web host tree."""

    text: str
    id: int = field(default_factory=lambda: next(_nextId))


@dataclass
class WebNode:
    """A host node in the web tree, rendered as a DOM element."""

    kind: str
    props: dict[str, Any] = field(default_factory=dict)
    children: list[WebNode | WebText] = field(default_factory=list)
    frame: Frame | None = None
    id: int = field(default_factory=lambda: next(_nextId))
    parent: WebNode | None = field(default=None, repr=False)


def _styleToCss(style: Style) -> dict[str, Any]:
    """Map a Ruo Style to CSS declarations the browser understands."""
    css: dict[str, Any] = {}
    for name, value in vars(style).items():
        if value is None:
            continue
        if name == "display" and value == "flex":
            css["display"] = "flex"
            continue
        if name in {"overflowX", "overflowY"}:
            css[name[:-1] + "-" + name[-1].lower()] = value
            continue
        prop = "".join("-" + char.lower() if char.isupper() else char for char in name)
        css[prop] = value
    return css


def _serializeNode(node: WebNode | WebText) -> dict[str, Any]:
    if isinstance(node, WebText):
        return {"id": node.id, "text": node.text}
    style = node.props.get("style")
    pressable = callable(node.props.get("onPress"))
    data: dict[str, Any] = {
        "id": node.id,
        "kind": node.kind,
        "children": [_serializeNode(child) for child in node.children],
    }
    if isinstance(style, Style):
        data["css"] = _styleToCss(style)
    if pressable:
        data["press"] = True
    if node.kind == "Input":
        data["value"] = str(node.props.get("value") or "")
        data["placeholder"] = str(node.props.get("placeholder") or "")
        if callable(node.props.get("onChange")):
            data["change"] = True
    for name in ("src", "href"):
        if node.props.get(name) is not None:
            data[name] = str(node.props[name])
    if node.frame is not None:
        data["frame"] = [node.frame.x, node.frame.y, node.frame.width, node.frame.height]
    return data


def serialize(root: WebNode) -> dict[str, Any]:
    """The JSON tree sent to the browser."""
    return _serializeNode(root)


class WebBackend:
    """Host backend that keeps a serializable tree for the browser."""

    name = "web"

    def __init__(self) -> None:
        self.root: WebNode | None = None
        self._byId: dict[int, WebNode | WebText] = {}
        self.onChange = None
        self.textMeasurer = None

    # -- tree --------------------------------------------------------------

    def _register(self, node: WebNode | WebText) -> None:
        self._byId[node.id] = node

    def createInstance(self, kind: str, props: Mapping[str, Any]) -> WebNode:
        node = WebNode(kind, dict(props))
        self._register(node)
        return node

    def updateInstance(
        self, node: WebNode, props: Mapping[str, Any], previous: Mapping[str, Any]
    ) -> None:
        internal = {key: value for key, value in node.props.items() if key.startswith("_")}
        node.props = {**props, **internal}

    def appendChild(self, parent: WebNode, child: WebNode | WebText) -> None:
        if isinstance(child, WebNode) and child.parent is not None:
            child.parent.children = [item for item in child.parent.children if item is not child]
        if child in parent.children:
            parent.children.remove(child)
        parent.children.append(child)
        if isinstance(child, WebNode):
            child.parent = parent

    def removeChild(self, parent: WebNode, child: WebNode | WebText) -> None:
        parent.children = [item for item in parent.children if item is not child]

    def createText(self, text: str) -> WebText:
        node = WebText(text)
        self._register(node)
        return node

    def updateText(self, node: WebText, text: str) -> None:
        node.text = text

    def setFrame(self, node: WebNode, frame: Frame) -> None:
        node.frame = frame

    def measureText(self, text: str, style: Style, maxWidth: float) -> Size:
        # The browser measures text itself with real fonts; the server only
        # needs a rough estimate for layout-driven decisions.
        size = style.fontSize if isinstance(style.fontSize, (int, float)) else 14
        charWidth = float(size) * 0.56
        width = len(text) * charWidth
        if maxWidth > 0 and width > maxWidth:
            lines = max(1, int(-(-width // maxWidth)))
            return Size(maxWidth, lines * float(size) * 1.4)
        return Size(width, float(size) * 1.4)

    # -- events ------------------------------------------------------------

    def nodeById(self, nodeId: int) -> WebNode | WebText | None:
        return self._byId.get(nodeId)

    def press(self, nodeId: int) -> bool:
        """Call the onPress handler of a node; return whether one ran."""
        node = self._byId.get(nodeId)
        if not isinstance(node, WebNode):
            return False
        handler = node.props.get("onPress")
        if not callable(handler):
            return False
        handler()
        return True

    def change(self, nodeId: int, value: str) -> bool:
        node = self._byId.get(nodeId)
        if not isinstance(node, WebNode):
            return False
        handler = node.props.get("onChange")
        if not callable(handler):
            return False
        handler(value)
        return True
