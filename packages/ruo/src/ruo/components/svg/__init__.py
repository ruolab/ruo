"""SVG primitives and icon loading.

This package is a facade during the refactor: implementations still live in
``ruo.svg``. Primitives, icons and rendering will be split by intent.
"""

from ruo.svg import (
    Circle,
    Defs,
    Ellipse,
    G,
    Line,
    LinearGradient,
    Path,
    Polygon,
    Polyline,
    Rect,
    Stop,
    Svg,
    SvgIcon,
    loadSvg,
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
    "SvgIcon",
    "loadSvg",
]
