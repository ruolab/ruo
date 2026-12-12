"""Generate the ELUI icon template from Lucide and Heroicons sources.

Both inputs are directories of ``.svg`` files:

- Lucide (ISC): ``package/icons`` from the ``lucide-static`` npm tarball.
- Heroicons (MIT): ``package/24/outline`` from the ``heroicons`` npm tarball.

Lucide provides the complete list; Heroicons fills the names Lucide lacks and
gives the house style (24x24, 1.5 stroke, round caps and joins). Licenses are
reproduced in ``THIRD_PARTY_NOTICES.md``.

Usage:
    python scripts/generate_icons.py \
        --lucide package/icons \
        --heroicons package/24/outline \
        --output src/elui/templates/icon.pyt
"""

from __future__ import annotations

import argparse
import json
import xml.etree.ElementTree as ET
from pathlib import Path

PRIMITIVES: dict[str, str] = {
    "path": "Path",
    "circle": "Circle",
    "rect": "Rect",
    "line": "Line",
    "polyline": "Polyline",
    "polygon": "Polygon",
    "ellipse": "Ellipse",
}

# Presentation attributes are applied by the Icon root, not per node.
DROPPED_ATTRIBUTES = frozenset(
    {"class", "style", "stroke", "stroke-width", "stroke-linecap", "stroke-linejoin"}
)

IconNode = tuple[str, dict[str, object]]


def _scalar(value: str) -> object:
    """Keep numbers numeric so the generated file stays compact and readable."""
    try:
        return int(value)
    except ValueError:
        pass
    try:
        return float(value)
    except ValueError:
        return value


def parseIcon(path: Path) -> list[IconNode]:
    """Return the drawable nodes of one SVG file."""
    nodes: list[IconNode] = []
    root = ET.parse(path).getroot()
    for child in root:
        tag = child.tag.split("}")[-1]
        if tag not in PRIMITIVES:
            raise ValueError(f"{path}: unsupported SVG tag {tag!r}")
        attrs: dict[str, object] = {}
        for name, value in child.attrib.items():
            if name in DROPPED_ATTRIBUTES:
                continue
            if name == "fill" and value == "none":
                continue
            attrs[name] = _scalar(value)
        nodes.append((tag, attrs))
    return nodes


def loadIcons(directory: Path, icons: dict[str, list[IconNode]]) -> None:
    """Add every SVG of *directory* to *icons*, keeping existing names."""
    for path in sorted(directory.glob("*.svg")):
        icons.setdefault(path.stem, parseIcon(path))


def _attribute(name: str, value: object) -> str:
    if isinstance(value, str):
        return f"{json.dumps(name)}: {json.dumps(value)}"
    return f"{json.dumps(name)}: {value!r}"


def renderTemplate(icons: dict[str, list[IconNode]]) -> str:
    """Render the JSX icon template with every icon."""
    lines = [
        '"""Icon primitives, lucide/heroicons-style.',
        "",
        "Icon geometry comes from Lucide (ISC) and Heroicons (MIT);",
        "see THIRD_PARTY_NOTICES.md. Stroke defaults follow Heroicons outline.",
        "",
        "Usage:",
        "    from component.ui.icon import House, Search",
        "",
        "    <House size={16} />",
        '"""',
        "",
        "from __future__ import annotations",
        "",
        "from typing import Any",
        "",
        "from ruo import Element",
        "from ruo.svg import (",
        "    Circle as _Circle,",
        "    Ellipse as _Ellipse,",
        "    Line as _Line,",
        "    Path as _Path,",
        "    Polygon as _Polygon,",
        "    Polyline as _Polyline,",
        "    Rect as _Rect,",
        "    Svg,",
        ")",
        "",
        "",
        "ICON_NODES: dict[str, list[tuple[Any, dict[str, Any]]]] = {",
    ]
    for name in sorted(icons):
        lines.append(f'    "{name}": [')
        for tag, attrs in icons[name]:
            rendered = ", ".join(_attribute(key, value) for key, value in attrs.items())
            lines.append(f"        (_{PRIMITIVES[tag]}, {{{rendered}}}),")
        lines.append("    ],")
    lines += [
        "}",
        "",
        "",
        "def _pascal(name: str) -> str:",
        '    return "".join(part.capitalize() for part in name.split("-"))',
        "",
        "",
        "# PascalCase component name -> kebab-case icon name. Colliding names",
        "# (arrow-down-0-1 / arrow-down-01) get a numeric suffix on later ones.",
        "_NAMES: dict[str, str] = {}",
        "for _iconName in sorted(ICON_NODES):",
        "    _key = _pascal(_iconName)",
        "    _index = 2",
        "    while _key in _NAMES:",
        '        _key = f"{_pascal(_iconName)}_{_index}"',
        "        _index += 1",
        "    _NAMES[_key] = _iconName",
        "",
        "",
        "def _draw(name: str, size: int, color: str | None, strokeWidth: float) -> Element:",
        "    return (",
        "        <Svg",
        "            width={size}",
        "            height={size}",
        '            viewBox="0 0 24 24"',
        '            fill="none"',
        '            stroke={color or "currentColor"}',
        "            strokeWidth={strokeWidth}",
        '            strokeLinecap="round"',
        '            strokeLinejoin="round"',
        "        >",
        "            {[primitive(**attrs) for primitive, attrs in ICON_NODES[name]]}",
        "        </Svg>",
        "    )",
        "",
        "",
        "def _make(name: str) -> Any:",
        "    def Icon(",
        "        size: int = 24,",
        "        color: str | None = None,",
        "        strokeWidth: float = 1.5,",
        "    ) -> Element:",
        "        return _draw(name, size, color, strokeWidth)",
        "",
        "    Icon.__name__ = _pascal(name)",
        "    Icon.__qualname__ = _pascal(name)",
        "    return Icon",
        "",
        "",
        "def iconNames() -> tuple[str, ...]:",
        '    """Return every icon name (kebab-case)."""',
        "    return tuple(sorted(ICON_NODES))",
        "",
        "",
        "def __getattr__(name: str) -> Any:",
        '    """Expose every icon as a PascalCase component: ``User``, ``ArrowDown01``."""',
        "    icon = _NAMES.get(name)",
        "    if icon is None:",
        '        raise AttributeError(f"module {__name__!r} has no icon {name!r}")',
        "    return _make(icon)",
        "",
        "",
        '__all__ = ["iconNames", *sorted(_NAMES)]',
        "",
    ]
    return "\n".join(lines)


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--lucide", required=True, type=Path, help="Lucide icons directory")
    parser.add_argument("--heroicons", required=True, type=Path, help="Heroicons outline directory")
    parser.add_argument("--output", required=True, type=Path, help="icon template path")
    args = parser.parse_args()

    icons: dict[str, list[IconNode]] = {}
    loadIcons(args.lucide, icons)
    lucideCount = len(icons)
    loadIcons(args.heroicons, icons)
    args.output.write_text(renderTemplate(icons), encoding="utf-8")
    print(
        f"Wrote {len(icons)} icons to {args.output} "
        f"({lucideCount} Lucide, {len(icons) - lucideCount} Heroicons-only)"
    )


if __name__ == "__main__":
    main()
