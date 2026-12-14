"""SVG primitives and icon loading.

Usage:
    from ruo.svg import Svg, Path, home

    <home size={18} />
    <Svg viewBox="0 0 24 24" width={24} height={24}>
        <Path d="..." fill="none" stroke="currentColor" />
    </Svg>
"""

from __future__ import annotations

import inspect
from collections.abc import Mapping
from functools import cache
from pathlib import Path as FsPath
from typing import Any

from ruo.element import Component, Element
from ruo.style import Style

# Motion props forwarded from SVG extras to the host element.
_MOTION_PROPS = (
    "animate",
    "initial",
    "transition",
    "motionTransition",
    "variants",
    "whileHover",
    "whileTap",
    "whileFocus",
    "whileDrag",
    "exit",
)

__all__ = [
    "Circle",
    "Defs",
    "Ellipse",
    "G",
    "Line",
    "LinearGradient",
    "Path",
    "Polygon",
    "Polyline",
    "Rect",
    "Stop",
    "Svg",
    "SvgCircle",
    "SvgEllipse",
    "SvgIcon",
    "SvgLine",
    "SvgPath",
    "SvgPolygon",
    "SvgPolyline",
    "SvgRect",
    "SvgText",
    "loadSvg",
]

_SVG_TAGS = {
    "Svg": "svg",
    "Path": "path",
    "Circle": "circle",
    "Rect": "rect",
    "Line": "line",
    "Polyline": "polyline",
    "Polygon": "polygon",
    "Ellipse": "ellipse",
    "G": "g",
    "Defs": "defs",
    "ClipPath": "clipPath",
    "LinearGradient": "linearGradient",
    "RadialGradient": "radialGradient",
    "Stop": "stop",
    "Mask": "mask",
    "Use": "use",
    "Symbol": "symbol",
    "Text": "text",
    "TSpan": "tspan",
}

_ATTR_NAMES = {
    "strokeWidth": "stroke-width",
    "strokeLinecap": "stroke-linecap",
    "strokeLinejoin": "stroke-linejoin",
    "fillRule": "fill-rule",
    "clipRule": "clip-rule",
    "clipPath": "clip-path",
    "viewBox": "viewBox",
    "gradientUnits": "gradientUnits",
    "gradientTransform": "gradientTransform",
    "stopColor": "stop-color",
    "stopOpacity": "stop-opacity",
    "xlinkHref": "xlink:href",
}


def _attrName(name: str) -> str:
    return _ATTR_NAMES.get(name, name)


def _escape(value: Any) -> str:
    return (
        str(value)
        .replace("&", "&amp;")
        .replace("<", "&lt;")
        .replace(">", "&gt;")
        .replace('"', "&quot;")
    )


def _styleValue(style: Any) -> str | None:
    if style is None:
        return None
    if isinstance(style, str):
        return style
    if isinstance(style, Style):
        items = [(k, v) for k, v in vars(style).items() if v is not None]
    elif isinstance(style, dict):
        items = list(style.items())
    else:
        return None
    parts: list[str] = []
    for key, value in items:
        cssKey = "".join(f"-{c.lower()}" if c.isupper() else c for c in key)
        parts.append(f"{cssKey}:{value}")
    return ";".join(parts)


def _attrs(props: dict[str, Any]) -> str:
    parts: list[str] = []
    for key, value in props.items():
        if key in {"children", "key", "style"} or value is None or value is False:
            continue
        if value is True:
            parts.append(_attrName(key))
            continue
        parts.append(f'{_attrName(key)}="{_escape(value)}"')
    style = _styleValue(props.get("style"))
    if style:
        parts.append(f'style="{_escape(style)}"')
    return (" " + " ".join(parts)) if parts else ""


def _renderNode(node: Any) -> str:
    if node is None or isinstance(node, bool):
        return ""
    if isinstance(node, (str, int, float)):
        return _escape(node)
    if isinstance(node, Element):
        tag = node.type
        if isinstance(tag, Component) and isinstance(tag, _SvgPrimitive):
            tagName = tag.tag
            props = dict(node.props)
            inner = "".join(_renderNode(child) for child in node.children)
            attrs = _attrs(props)
            if inner:
                return f"<{tagName}{attrs}>{inner}</{tagName}>"
            return f"<{tagName}{attrs} />"
        # nested Svg or unknown component: not supported as SVG node
        return ""
    if isinstance(node, (list, tuple)):
        return "".join(_renderNode(item) for item in node)
    return ""


class _SvgPrimitive(Component):
    def __init__(self, name: str, tag: str) -> None:
        self.name = name
        self.tag = tag
        super().__init__(self._render)

    def _render(self, **props: Any) -> Element:
        # Primitives are serialized by <Svg>; rendering them directly is a no-op.
        children = props.pop("children", ())
        return Element(self, props, children if isinstance(children, tuple) else (children,))

    def __repr__(self) -> str:
        return f"<{self.name}>"


def _mergeImageStyle(style: Any, *, width: int, height: int) -> Style | dict[str, Any]:
    base = {"width": width, "height": height}
    if style is None:
        return base
    if isinstance(style, Style):
        data = {key: value for key, value in vars(style).items() if value is not None}
        data.setdefault("width", width)
        data.setdefault("height", height)
        return Style(**data)
    if isinstance(style, dict):
        merged = dict(base)
        merged.update(style)
        return merged
    return base


# Motion props forwarded to the rendered Image host (kept in sync with ruo.runtime).
_MOTION_PROPS = (
    "animate",
    "initial",
    "transition",
    "motionTransition",
    "variants",
    "whileHover",
    "whileTap",
    "whileFocus",
    "whileDrag",
    "exit",
)


class _SvgRoot(Component):
    def __init__(self) -> None:
        super().__init__(self._render)

    def _render(
        self,
        width: int | float = 24,
        height: int | float = 24,
        viewBox: str | None = None,
        fill: str | None = None,
        stroke: str | None = None,
        style: Any = None,
        className: str | None = None,
        extraProps: Mapping[str, Any] | None = None,
        children: Any = (),
        **props: Any,
    ) -> Element:
        extras: dict[str, Any] = dict(extraProps or {})
        hostProps: dict[str, Any] = {}
        if className is not None:
            hostProps["className"] = className
        for name in (*_MOTION_PROPS, "key"):
            if name in extras:
                hostProps[name] = extras.pop(name)
        attrs: dict[str, Any] = {
            "xmlns": "http://www.w3.org/2000/svg",
            "width": width,
            "height": height,
            "viewBox": viewBox or f"0 0 {int(width)} {int(height)}",
        }
        if fill is not None:
            attrs["fill"] = fill
        if stroke is not None:
            attrs["stroke"] = stroke
        attrs.update(props)
        attrs.update(extras)
        inner = _renderNode(children)
        markup = f"<svg{_attrs(attrs)}>{inner}</svg>"
        from ruo import Image

        imageProps: dict[str, Any] = {
            "src": markup,
            "style": _mergeImageStyle(style, width=int(width), height=int(height)),
        }
        imageProps.update(hostProps)
        return Image(**imageProps)


# primitives
Svg = _SvgRoot()
Path = _SvgPrimitive("Path", "path")
Circle = _SvgPrimitive("Circle", "circle")
Rect = _SvgPrimitive("Rect", "rect")
Line = _SvgPrimitive("Line", "line")
Polyline = _SvgPrimitive("Polyline", "polyline")
Polygon = _SvgPrimitive("Polygon", "polygon")
Ellipse = _SvgPrimitive("Ellipse", "ellipse")
G = _SvgPrimitive("G", "g")
Defs = _SvgPrimitive("Defs", "defs")
ClipPath = _SvgPrimitive("ClipPath", "clipPath")
LinearGradient = _SvgPrimitive("LinearGradient", "linearGradient")
RadialGradient = _SvgPrimitive("RadialGradient", "radialGradient")
Stop = _SvgPrimitive("Stop", "stop")
Mask = _SvgPrimitive("Mask", "mask")
Use = _SvgPrimitive("Use", "use")
Symbol = _SvgPrimitive("Symbol", "symbol")
SvgText = _SvgPrimitive("Text", "text")

# Explicit aliases: `Path`, `Circle`... also double as icon component names in
# generated icon modules, so the `Svg`-prefixed names are the safe ones to import.
SvgPath = Path
SvgCircle = Circle
SvgRect = Rect
SvgLine = Line
SvgPolyline = Polyline
SvgPolygon = Polygon
SvgEllipse = Ellipse


def _mergeStyle(style: Any, *, size: int) -> Style | dict[str, Any]:
    base = {"width": size, "height": size}
    if style is None:
        return base
    if isinstance(style, Style):
        data = {key: value for key, value in vars(style).items() if value is not None}
        data.setdefault("width", size)
        data.setdefault("height", size)
        return Style(**data)
    if isinstance(style, dict):
        merged = dict(base)
        merged.update(style)
        return merged
    return base


class SvgIcon(Component):
    """A component that renders an SVG file as an image."""

    def __init__(self, name: str, path: FsPath) -> None:
        self.name = name
        self.path = path
        super().__init__(self._render)

    def _render(
        self,
        size: int = 18,
        color: str | None = None,
        stroke: str | None = None,
        fill: str | None = None,
        style: Any = None,
        **props: Any,
    ) -> Element:
        merged = _mergeStyle(style, size=size)
        markup = self.path.read_text()
        if color is not None:
            markup = markup.replace("currentColor", color)
        if stroke is not None:
            markup = markup.replace('stroke="currentColor"', f'stroke="{stroke}"')
        if fill is not None:
            markup = markup.replace('fill="currentColor"', f'fill="{fill}"')
        # default: make currentColor visible on dark UIs
        if color is None and stroke is None and "currentColor" in markup:
            markup = markup.replace("currentColor", "#A1A1AA")
        imageProps: dict[str, Any] = {"src": markup, "style": merged}
        if "key" in props:
            imageProps["key"] = props["key"]
        from ruo import Image

        return Image(**imageProps)

    def __repr__(self) -> str:
        return f"SvgIcon({self.name!r})"


def _iconsDirs() -> list[FsPath]:
    dirs: list[FsPath] = []
    frame = inspect.currentframe()
    try:
        current = frame.f_back if frame is not None else None
        while current is not None:
            filename = current.f_globals.get("__file__")
            if filename:
                path = FsPath(filename).resolve().parent
                candidate = path / "icons"
                if candidate.is_dir():
                    dirs.append(candidate)
            current = current.f_back
    finally:
        del frame
    cwdIcons = FsPath.cwd() / "icons"
    if cwdIcons.is_dir():
        dirs.append(cwdIcons)
    seen: set[FsPath] = set()
    result: list[FsPath] = []
    for item in dirs:
        if item not in seen:
            seen.add(item)
            result.append(item)
    return result


def _candidates(name: str) -> list[str]:
    names = [f"{name}.svg"]
    dashed = name.replace("_", "-")
    if dashed != name:
        names.append(f"{dashed}.svg")
    kebab = "".join(f"-{c.lower()}" if c.isupper() else c for c in name).lstrip("-")
    if kebab not in {name, dashed}:
        names.append(f"{kebab}.svg")
    return names


@cache
def loadSvg(name: str) -> SvgIcon:
    """Load an SVG icon by name from nearby `icons/` directories."""
    for filename in _candidates(name):
        for directory in _iconsDirs():
            path = directory / filename
            if path.is_file():
                return SvgIcon(name, path)
        for directory in _iconsDirs():
            for path in directory.rglob(filename):
                return SvgIcon(name, path)
    raise AttributeError(f"SVG icon {name!r} not found. Looked in: {_iconsDirs()}")


_PRIMITIVES: dict[str, Component] = {
    "Svg": Svg,
    "Path": Path,
    "Circle": Circle,
    "Rect": Rect,
    "Line": Line,
    "Polyline": Polyline,
    "Polygon": Polygon,
    "Ellipse": Ellipse,
    "G": G,
    "Defs": Defs,
    "ClipPath": ClipPath,
    "LinearGradient": LinearGradient,
    "RadialGradient": RadialGradient,
    "Stop": Stop,
    "Mask": Mask,
    "Use": Use,
    "Symbol": Symbol,
}


def __getattr__(name: str) -> Component:
    if name.startswith("_"):
        raise AttributeError(name)
    primitive = _PRIMITIVES.get(name)
    if primitive is not None:
        return primitive
    return loadSvg(name)


def __dir__() -> list[str]:
    names: set[str] = set(__all__) | set(_PRIMITIVES)
    for directory in _iconsDirs():
        for path in directory.glob("*.svg"):
            names.add(path.stem.replace("-", "_"))
    return sorted(names)
