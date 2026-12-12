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
        '"""Icon primitive, lucide/heroicons-style.',
        "",
        "Icon geometry comes from Lucide (ISC) and Heroicons (MIT);",
        "see THIRD_PARTY_NOTICES.md. Stroke defaults follow Heroicons outline.",
        '"""',
        "",
        "from __future__ import annotations",
        "",
        "from typing import Any",
        "",
        "from ruo import Element, component",
        "from ruo.svg import Circle, Ellipse, Line, Path, Polygon, Polyline, Rect, Svg",
        "",
        "",
        "ICON_NODES: dict[str, list[tuple[Any, dict[str, Any]]]] = {",
    ]
    for name in sorted(icons):
        lines.append(f'    "{name}": [')
        for tag, attrs in icons[name]:
            rendered = ", ".join(_attribute(key, value) for key, value in attrs.items())
            lines.append(f"        ({PRIMITIVES[tag]}, {{{rendered}}}),")
        lines.append("    ],")
    lines += [
        "}",
        "",
        "",
        "@component",
        "def Icon(",
        "    name: str,",
        "    size: int = 24,",
        "    color: str | None = None,",
        "    strokeWidth: float = 1.5,",
        ") -> Element:",
        '    """Render a built-in icon by name."""',
        "    nodes = ICON_NODES.get(name)",
        "    if nodes is None:",
        '        raise ValueError(f"unknown icon {name!r}; see iconNames()")',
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
        "            {[primitive(**attrs) for primitive, attrs in nodes]}",
        "        </Svg>",
        "    )",
        "",
        "",
        "def iconNames() -> tuple[str, ...]:",
        '    """Return every built-in icon name."""',
        "    return tuple(sorted(ICON_NODES))",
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
