"""Icon primitive, lucide/heroicons-style."""

from __future__ import annotations

from typing import Any

from ruo import Element, component
from ruo.svg import Circle, Ellipse, Line, Path, Polygon, Polyline, Rect, Svg


ICON_NODES: dict[str, list[tuple[Any, dict[str, Any]]]] = {
    "alert-circle": [
        (Circle, {"cx": 12, "cy": 12, "r": 9}),
        (Path, {"d": "M12 8v5M12 16h.01"}),
    ],
    "alert-triangle": [
        (Path, {"d": "M12 3 2 21h20L12 3Z"}),
        (Path, {"d": "M12 9v5M12 17h.01"}),
    ],
    "arrow-down": [
        (Path, {"d": "M12 4v16M5 13l7 7 7-7"}),
    ],
    "arrow-left": [
        (Path, {"d": "M20 12H4M11 5l-7 7 7 7"}),
    ],
    "arrow-right": [
        (Path, {"d": "M4 12h16M13 5l7 7-7 7"}),
    ],
    "arrow-up": [
        (Path, {"d": "M12 20V4M5 11l7-7 7 7"}),
    ],
    "bell": [
        (Path, {"d": "M6 8a6 6 0 0 1 12 0c0 6 2 8 2 8H4s2-2 2-8"}),
        (Path, {"d": "M10 21a2 2 0 0 0 4 0"}),
    ],
    "bookmark": [
        (Path, {"d": "M6 3h12v18l-6-4-6 4V3Z"}),
    ],
    "calendar": [
        (Rect, {"x": 3, "y": 5, "width": 18, "height": 16, "rx": 2}),
        (Path, {"d": "M8 3v4M16 3v4M3 10h18"}),
    ],
    "check": [
        (Path, {"d": "m4 12.5 5 5L20 6.5"}),
    ],
    "check-circle": [
        (Circle, {"cx": 12, "cy": 12, "r": 9}),
        (Path, {"d": "m8 12 3 3 5-6"}),
    ],
    "chevron-down": [
        (Path, {"d": "m6 9 6 6 6-6"}),
    ],
    "chevron-left": [
        (Path, {"d": "m15 6-6 6 6 6"}),
    ],
    "chevron-right": [
        (Path, {"d": "m9 6 6 6-6 6"}),
    ],
    "chevron-up": [
        (Path, {"d": "m6 15 6-6 6 6"}),
    ],
    "clock": [
        (Circle, {"cx": 12, "cy": 12, "r": 9}),
        (Path, {"d": "M12 7v5l3 3"}),
    ],
    "copy": [
        (Rect, {"x": 9, "y": 9, "width": 12, "height": 12, "rx": 2}),
        (Path, {"d": "M5 15V5a2 2 0 0 1 2-2h10"}),
    ],
    "download": [
        (Path, {"d": "M12 3v12M7 10l5 5 5-5M4 21h16"}),
    ],
    "edit": [
        (Path, {"d": "M4 20h4L20 8l-4-4L4 16v4Z"}),
    ],
    "external-link": [
        (Path, {"d": "M14 4h6v6M20 4l-9 9M20 14v5a1 1 0 0 1-1 1H5a1 1 0 0 1-1-1V5a1 1 0 0 1 1-1h5"}),
    ],
    "eye": [
        (Path, {"d": "M2 12s3.5-6 10-6 10 6 10 6-3.5 6-10 6S2 12 2 12Z"}),
        (Circle, {"cx": 12, "cy": 12, "r": 2.5}),
    ],
    "eye-off": [
        (Path, {"d": "m3 3 18 18"}),
        (Path, {"d": "M10.6 6.2A10 10 0 0 1 12 6c6.5 0 10 6 10 6a17 17 0 0 1-3 3.6M6.3 7.5A17 17 0 0 0 2 12s3.5 6 10 6a10 10 0 0 0 4.1-.9"}),
    ],
    "file": [
        (Path, {"d": "M6 2h8l4 4v16H6V2Z"}),
        (Path, {"d": "M14 2v6h6"}),
    ],
    "filter": [
        (Path, {"d": "M3 5h18l-7 8v6l-4 2v-8L3 5Z"}),
    ],
    "folder": [
        (Path, {"d": "M3 6a2 2 0 0 1 2-2h4l2 3h8a2 2 0 0 1 2 2v11a2 2 0 0 1-2 2H5a2 2 0 0 1-2-2V6Z"}),
    ],
    "heart": [
        (Path, {"d": "M12 21s-8-5-8-11a4.5 4.5 0 0 1 8-2.8A4.5 4.5 0 0 1 20 10c0 6-8 11-8 11Z"}),
    ],
    "home": [
        (Path, {"d": "M3 10.5 12 3l9 7.5"}),
        (Path, {"d": "M5 9.5V21h14V9.5"}),
    ],
    "image": [
        (Rect, {"x": 3, "y": 3, "width": 18, "height": 18, "rx": 2}),
        (Circle, {"cx": 8.5, "cy": 8.5, "r": 1.5}),
        (Path, {"d": "m21 15-5-5L5 21"}),
    ],
    "info": [
        (Circle, {"cx": 12, "cy": 12, "r": 9}),
        (Path, {"d": "M12 11v5M12 8h.01"}),
    ],
    "link": [
        (Path, {"d": "M10 13a5 5 0 0 0 7 0l3-3a5 5 0 0 0-7-7l-1.5 1.5"}),
        (Path, {"d": "M14 11a5 5 0 0 0-7 0l-3 3a5 5 0 0 0 7 7l1.5-1.5"}),
    ],
    "loader": [
        (Path, {"d": "M12 2v4M12 18v4M2 12h4M18 12h4M4.9 4.9l2.8 2.8M16.3 16.3l2.8 2.8M19.1 4.9l-2.8 2.8M7.7 16.3l-2.8 2.8"}),
    ],
    "lock": [
        (Rect, {"x": 5, "y": 11, "width": 14, "height": 10, "rx": 2}),
        (Path, {"d": "M8 11V7a4 4 0 0 1 8 0v4"}),
    ],
    "mail": [
        (Rect, {"x": 3, "y": 5, "width": 18, "height": 14, "rx": 2}),
        (Path, {"d": "m3 7 9 6 9-6"}),
    ],
    "menu": [
        (Path, {"d": "M4 6h16M4 12h16M4 18h16"}),
    ],
    "minus": [
        (Path, {"d": "M5 12h14"}),
    ],
    "moon": [
        (Path, {"d": "M20 14.5A8.5 8.5 0 0 1 9.5 4a8.5 8.5 0 1 0 10.5 10.5Z"}),
    ],
    "more-horizontal": [
        (Circle, {"cx": 5, "cy": 12, "r": 1}),
        (Circle, {"cx": 12, "cy": 12, "r": 1}),
        (Circle, {"cx": 19, "cy": 12, "r": 1}),
    ],
    "pause": [
        (Path, {"d": "M8 5v14M16 5v14"}),
    ],
    "play": [
        (Path, {"d": "M8 5v14l11-7Z"}),
    ],
    "plus": [
        (Path, {"d": "M12 5v14M5 12h14"}),
    ],
    "refresh": [
        (Path, {"d": "M21 12a9 9 0 1 1-2.6-6.4M21 4v5h-5"}),
    ],
    "search": [
        (Circle, {"cx": 11, "cy": 11, "r": 7}),
        (Path, {"d": "m16.5 16.5 4.5 4.5"}),
    ],
    "send": [
        (Path, {"d": "m22 2-7 20-4-9-9-4Z"}),
        (Path, {"d": "M22 2 11 13"}),
    ],
    "settings": [
        (Circle, {"cx": 12, "cy": 12, "r": 3.5}),
        (Path, {"d": "M12 2v3M12 19v3M2 12h3M19 12h3M4.9 4.9l2.1 2.1M17 17l2.1 2.1M19.1 4.9 17 7M7 17l-2.1 2.1"}),
    ],
    "share": [
        (Circle, {"cx": 18, "cy": 5, "r": 2.5}),
        (Circle, {"cx": 6, "cy": 12, "r": 2.5}),
        (Circle, {"cx": 18, "cy": 19, "r": 2.5}),
        (Path, {"d": "m8.2 10.8 7.6-4.6M8.2 13.2l7.6 4.6"}),
    ],
    "star": [
        (Path, {"d": "m12 3 2.7 5.6 6.1.9-4.4 4.3 1 6.1-5.4-2.9-5.4 2.9 1-6.1-4.4-4.3 6.1-.9Z"}),
    ],
    "sun": [
        (Circle, {"cx": 12, "cy": 12, "r": 4}),
        (Path, {"d": "M12 2v2M12 20v2M2 12h2M20 12h2M4.9 4.9l1.4 1.4M17.7 17.7l1.4 1.4M19.1 4.9l-1.4 1.4M6.3 17.7l-1.4 1.4"}),
    ],
    "trash": [
        (Path, {"d": "M4 7h16M9 7V5h6v2M6 7l1 14h10l1-14"}),
    ],
    "unlock": [
        (Rect, {"x": 5, "y": 11, "width": 14, "height": 10, "rx": 2}),
        (Path, {"d": "M8 11V7a4 4 0 0 1 7-2.6"}),
    ],
    "upload": [
        (Path, {"d": "M12 21V9M7 14l5-5 5 5M4 3h16"}),
    ],
    "user": [
        (Circle, {"cx": 12, "cy": 8, "r": 4}),
        (Path, {"d": "M4 21c0-4 4-7 8-7s8 3 8 7"}),
    ],
    "x": [
        (Path, {"d": "M6 6l12 12M18 6 6 18"}),
    ],
    "x-circle": [
        (Circle, {"cx": 12, "cy": 12, "r": 9}),
        (Path, {"d": "m9 9 6 6M15 9l-6 6"}),
    ],
}


@component
def Icon(
    name: str,
    size: int = 24,
    color: str | None = None,
    strokeWidth: float = 2,
) -> Element:
    """Render a built-in icon by name."""
    nodes = ICON_NODES.get(name)
    if nodes is None:
        available = ", ".join(sorted(ICON_NODES))
        raise ValueError(f"unknown icon {name!r}; available: {available}")
    return (
        <Svg
            width={size}
            height={size}
            viewBox="0 0 24 24"
            fill="none"
            stroke={color or "currentColor"}
            strokeWidth={strokeWidth}
            strokeLinecap="round"
            strokeLinejoin="round"
        >
            {[primitive(**attrs) for primitive, attrs in nodes]}
        </Svg>
    )


def iconNames() -> tuple[str, ...]:
    """Return every built-in icon name."""
    return tuple(sorted(ICON_NODES))
