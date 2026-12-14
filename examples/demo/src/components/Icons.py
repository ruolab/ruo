"""Inline SVG icons, drawn with Ruo's SVG primitives.

Every icon lives on a 24x24 grid, stroked with round caps. Keeping them inline
(no asset files) makes them identical on the web and desktop backends.
"""

from __future__ import annotations

from typing import Any

from ruo.svg import Circle, Ellipse, Line, Path, Polygon, Polyline, Rect, Svg

__all__ = ["Icon"]

_PRIMITIVES = {
    "path": Path,
    "circle": Circle,
    "ellipse": Ellipse,
    "line": Line,
    "polygon": Polygon,
    "polyline": Polyline,
    "rect": Rect,
}

# (primitive, attributes). ``fill="__color__"`` means "fill with the icon
# color", for the solid dots of otherwise stroked icons.
_SHAPES: dict[str, tuple[tuple[str, dict[str, Any]], ...]] = {
    "chat": (("path", {"d": "M7.9 20A9 9 0 1 0 4 16.1L2 22Z"}),),
    "status": (
        ("circle", {"cx": 12, "cy": 12, "r": 9}),
        ("circle", {"cx": 12, "cy": 12, "r": 3, "fill": "__color__", "stroke": "none"}),
    ),
    "calls": (
        (
            "path",
            {
                "d": "M22 16.92v3a2 2 0 0 1-2.18 2 19.79 19.79 0 0 1-8.63-3.07 "
                "19.5 19.5 0 0 1-6-6 19.79 19.79 0 0 1-3.07-8.67A2 2 0 0 1 4.11 2h3a2 "
                "2 0 0 1 2 1.72 12.84 12.84 0 0 0 .7 2.81 2 2 0 0 1-.45 2.11L8.09 "
                "9.91a16 16 0 0 0 6 6l1.27-1.27a2 2 0 0 1 2.11-.45 12.84 12.84 0 0 0 "
                "2.81.7A2 2 0 0 1 22 16.92z"
            },
        ),
    ),
    "settings": (
        (
            "path",
            {
                "d": "M12.22 2h-.44a2 2 0 0 0-2 2v.18a2 2 0 0 1-1 1.73l-.43.25a2 2 0 0 "
                "1-2 0l-.15-.08a2 2 0 0 0-2.73.73l-.22.38a2 2 0 0 0 .73 2.73l.15.1a2 "
                "2 0 0 1 1 1.72v.51a2 2 0 0 1-1 1.74l-.15.09a2 2 0 0 0-.73 2.73l.22.38a2 "
                "2 0 0 0 2.73.73l.15-.08a2 2 0 0 1 2 0l.43.25a2 2 0 0 1 1 1.73V20a2 2 0 "
                "0 0 2 2h.44a2 2 0 0 0 2-2v-.18a2 2 0 0 1 1-1.73l.43-.25a2 2 0 0 1 2 0l"
                ".15.08a2 2 0 0 0 2.73-.73l.22-.39a2 2 0 0 0-.73-2.73l-.15-.08a2 2 0 0 "
                "1-1-1.74v-.5a2 2 0 0 1 1-1.74l.15-.09a2 2 0 0 0 .73-2.73l-.22-.38a2 2 "
                "0 0 0-2.73-.73l-.15.08a2 2 0 0 1-2 0l-.43-.25a2 2 0 0 1-1-1.73V4a2 2 0 "
                "0 0-2-2z"
            },
        ),
        ("circle", {"cx": 12, "cy": 12, "r": 3}),
    ),
    "search": (
        ("circle", {"cx": 11, "cy": 11, "r": 8}),
        ("line", {"x1": 21, "y1": 21, "x2": 16.65, "y2": 16.65}),
    ),
    "compose": (
        ("path", {"d": "M11 4H4a2 2 0 0 0-2 2v14a2 2 0 0 0 2 2h14a2 2 0 0 0 2-2v-7"}),
        ("path", {"d": "M18.5 2.5a2.121 2.121 0 0 1 3 3L12 15l-4 1 1-4Z"}),
    ),
    "menu": (
        ("circle", {"cx": 12, "cy": 5, "r": 1.4, "fill": "__color__", "stroke": "none"}),
        ("circle", {"cx": 12, "cy": 12, "r": 1.4, "fill": "__color__", "stroke": "none"}),
        ("circle", {"cx": 12, "cy": 19, "r": 1.4, "fill": "__color__", "stroke": "none"}),
    ),
    "back": (
        ("line", {"x1": 19, "y1": 12, "x2": 5, "y2": 12}),
        ("polyline", {"points": "12 19 5 12 12 5"}),
    ),
    "video": (
        ("path", {"d": "m22 8-6 4 6 4V8Z"}),
        ("rect", {"x": 2, "y": 6, "width": 14, "height": 12, "rx": 2}),
    ),
    "send": (
        ("path", {"d": "M22 2 11 13"}),
        ("path", {"d": "M22 2 15 22l-4-9-9-4Z"}),
    ),
    "mic": (
        ("rect", {"x": 9, "y": 2, "width": 6, "height": 12, "rx": 3}),
        ("path", {"d": "M5 10v1a7 7 0 0 0 14 0v-1"}),
        ("line", {"x1": 12, "y1": 19, "x2": 12, "y2": 22}),
    ),
    "plus": (
        ("line", {"x1": 12, "y1": 5, "x2": 12, "y2": 19}),
        ("line", {"x1": 5, "y1": 12, "x2": 19, "y2": 12}),
    ),
    "emoji": (
        ("circle", {"cx": 12, "cy": 12, "r": 10}),
        ("path", {"d": "M8 14s1.5 2 4 2 4-2 4-2"}),
        ("circle", {"cx": 9, "cy": 9.5, "r": 1, "fill": "__color__", "stroke": "none"}),
        ("circle", {"cx": 15, "cy": 9.5, "r": 1, "fill": "__color__", "stroke": "none"}),
    ),
    "attach": (
        (
            "path",
            {
                "d": "m21.44 11.05-9.19 9.19a6 6 0 0 1-8.49-8.49l8.57-8.57A4 4 0 1 1 "
                "18 8.84l-8.59 8.57a2 2 0 0 1-2.83-2.83l8.49-8.48"
            },
        ),
    ),
    "check": (("polyline", {"points": "20 6 9 17 4 12"}),),
    "check-double": (
        ("path", {"d": "M18 6 7 17l-5-5"}),
        ("path", {"d": "m22 10-7.5 7.5L13 16"}),
    ),
    "lock": (
        ("rect", {"x": 3, "y": 11, "width": 18, "height": 11, "rx": 2}),
        ("path", {"d": "M7 11V7a5 5 0 0 1 10 0v4"}),
    ),
    "camera": (
        (
            "path",
            {
                "d": "M14.5 4h-5L7 7H4a2 2 0 0 0-2 2v9a2 2 0 0 0 2 2h16a2 2 0 0 0 2-2V9a2 "
                "2 0 0 0-2-2h-3l-2.5-3z"
            },
        ),
        ("circle", {"cx": 12, "cy": 13, "r": 3}),
    ),
    "chevron-right": (("path", {"d": "m9 18 6-6-6-6"}),),
    "close": (
        ("path", {"d": "M18 6 6 18"}),
        ("path", {"d": "m6 6 12 12"}),
    ),
    "bell": (
        ("path", {"d": "M10.268 21a2 2 0 0 0 3.464 0"}),
        (
            "path",
            {
                "d": "M3.262 15.326A1 1 0 0 0 4 17h16a1 1 0 0 0 .74-1.673C19.41 13.956 18 "
                "12.499 18 8A6 6 0 0 0 6 8c0 4.499-1.411 5.956-2.738 7.326"
            },
        ),
    ),
    "bell-off": (
        ("path", {"d": "M10.268 21a2 2 0 0 0 3.464 0"}),
        (
            "path",
            {
                "d": "M3.262 15.326A1 1 0 0 0 4 17h16a1 1 0 0 0 .74-1.673C19.41 13.956 18 "
                "12.499 18 8A6 6 0 0 0 6 8c0 4.499-1.411 5.956-2.738 7.326"
            },
        ),
        ("line", {"x1": 2, "y1": 2, "x2": 22, "y2": 22}),
    ),
    "shield": (
        (
            "path",
            {
                "d": "M20 13c0 5-3.5 7.5-7.66 8.95a1 1 0 0 1-.67-.01C7.5 20.5 4 18 4 13V6a1 "
                "1 0 0 1 1-1c2 0 4.5-1.2 6.24-2.72a1.17 1.17 0 0 1 1.52 0C14.51 3.81 17 "
                "5 19 5a1 1 0 0 1 1 1z"
            },
        ),
    ),
    "help": (
        ("circle", {"cx": 12, "cy": 12, "r": 10}),
        ("path", {"d": "M9.09 9a3 3 0 0 1 5.83 1c0 2-3 3-3 3"}),
        ("circle", {"cx": 12, "cy": 17, "r": 1, "fill": "__color__", "stroke": "none"}),
    ),
    "storage": (
        ("ellipse", {"cx": 12, "cy": 5, "rx": 9, "ry": 3}),
        ("path", {"d": "M3 5v14a9 3 0 0 0 18 0V5"}),
        ("path", {"d": "M3 12a9 3 0 0 0 18 0"}),
    ),
    "user": (
        ("path", {"d": "M19 21v-2a4 4 0 0 0-4-4H9a4 4 0 0 0-4 4v2"}),
        ("circle", {"cx": 12, "cy": 7, "r": 4}),
    ),
    "arrow-down-left": (
        ("path", {"d": "M17 7 7 17"}),
        ("polyline", {"points": "17 17 7 17 7 7"}),
    ),
    "arrow-up-right": (
        ("path", {"d": "M7 17 17 7"}),
        ("polyline", {"points": "7 7 17 7 17 17"}),
    ),
    "filter": (("path", {"d": "M22 3H2l8 9.46V19l4 2v-8.54Z"}),),
    "info": (
        ("circle", {"cx": 12, "cy": 12, "r": 10}),
        ("path", {"d": "M12 16v-4"}),
        ("circle", {"cx": 12, "cy": 8, "r": 1, "fill": "__color__", "stroke": "none"}),
    ),
    "logout": (
        ("path", {"d": "M9 21H5a2 2 0 0 1-2-2V5a2 2 0 0 1 2-2h4"}),
        ("polyline", {"points": "16 17 21 12 16 7"}),
        ("line", {"x1": 21, "y1": 12, "x2": 9, "y2": 12}),
    ),
    "image": (
        ("rect", {"x": 3, "y": 3, "width": 18, "height": 18, "rx": 2}),
        ("circle", {"cx": 8.5, "cy": 8.5, "r": 1.5}),
        ("path", {"d": "m21 15-5-5L5 21"}),
    ),
    "play": (("polygon", {"points": "7 4 20 12 7 20 7 4", "fill": "__color__", "stroke": "none"}),),
    "edit": (
        ("path", {"d": "M12 20h9"}),
        ("path", {"d": "M16.5 3.5a2.12 2.12 0 0 1 3 3L7 19l-4 1 1-4Z"}),
    ),
    "users": (
        ("path", {"d": "M16 21v-2a4 4 0 0 0-4-4H6a4 4 0 0 0-4 4v2"}),
        ("circle", {"cx": 9, "cy": 7, "r": 4}),
        ("path", {"d": "M22 21v-2a4 4 0 0 0-3-3.87"}),
        ("path", {"d": "M16 3.13a4 4 0 0 1 0 7.75"}),
    ),
}


def Icon(name: str, size: int = 20, color: str = "#54656f", strokeWidth: float = 1.8):
    """Draw one icon from the set, at *size* pixels and in *color*."""
    shapes = _SHAPES[name]
    children = []
    for kind, attributes in shapes:
        props = dict(attributes)
        if props.get("fill") == "__color__":
            props["fill"] = color
        props.setdefault("fill", "none")
        children.append(_PRIMITIVES[kind](**props))
    return Svg(
        width=size,
        height=size,
        viewBox="0 0 24 24",
        fill="none",
        stroke=color,
        strokeWidth=strokeWidth,
        strokeLinecap="round",
        strokeLinejoin="round",
        children=children,
    )
