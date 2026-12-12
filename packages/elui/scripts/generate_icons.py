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
    "path": "SvgPath",
    "circle": "SvgCircle",
    "rect": "SvgRect",
    "line": "SvgLine",
    "polyline": "SvgPolyline",
    "polygon": "SvgPolygon",
    "ellipse": "SvgEllipse",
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


def _pascal(name: str) -> str:
    return "".join(part.capitalize() for part in name.split("-"))


def _attribute(name: str, value: object) -> str:
    if isinstance(value, str):
        return f"{json.dumps(name)}: {json.dumps(value)}"
    return f"{json.dumps(name)}: {value!r}"


def _jsxName(name: str) -> str:
    """``fill-rule`` -> ``fillRule`` (JSX prop)."""
    first, *rest = name.split("-")
    return first + "".join(part.capitalize() for part in rest)


def _jsxAttribute(name: str, value: object) -> str:
    key = _jsxName(name)
    if isinstance(value, str):
        escaped = value.replace("\\", "\\\\").replace('"', '\\"')
        return f'{key}="{escaped}"'
    return f"{key}={{{value}}}"


def _componentNames(icons: dict[str, list[IconNode]]) -> dict[str, str]:
    """Map each icon to its PascalCase component name (collisions get a suffix)."""
    used = {"Element", "Svg", "iconNames"}
    names: dict[str, str] = {}
    for name in sorted(icons):
        key = _pascal(name)
        index = 2
        while key in used:
            key = f"{_pascal(name)}_{index}"
            index += 1
        used.add(key)
        names[name] = key
    return names


def _chunks(values: list[str], size: int = 6) -> list[str]:
    return [", ".join(values[index : index + size]) for index in range(0, len(values), size)]


def renderTemplate(icons: dict[str, list[IconNode]]) -> str:
    """Render the JSX icon template with one explicit function per icon."""
    names = _componentNames(icons)
    allNames = [names[name] for name in sorted(icons)]
    lines = [
        '"""Icon components, lucide/heroicons-style.',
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
        "from ruo import Element",
        "from ruo.svg import (",
        "    Circle as SvgCircle,",
        "    Ellipse as SvgEllipse,",
        "    Line as SvgLine,",
        "    Path as SvgPath,",
        "    Polygon as SvgPolygon,",
        "    Polyline as SvgPolyline,",
        "    Rect as SvgRect,",
        "    Svg,",
        ")",
        "",
        "",
        "__all__ = [",
        '    "iconNames",',
    ]
    for chunk in _chunks([f'"{name}"' for name in allNames]):
        lines.append(f"    {chunk},")
    lines += [
        "]",
        "",
        "",
        "_NAMES = (",
    ]
    for chunk in _chunks([f'"{name}"' for name in sorted(icons)]):
        lines.append(f"    {chunk},")
    lines += [
        ")",
        "",
        "",
        "def iconNames() -> tuple[str, ...]:",
        '    """Return every icon name (kebab-case)."""',
        "    return _NAMES",
    ]
    for name in sorted(icons):
        lines += [
            "",
            "",
            f"def {names[name]}(",
            "    size: int = 24,",
            "    color: str | None = None,",
            "    strokeWidth: float = 1.5,",
            ") -> Element:",
            f'    """Render the ``{name}`` icon."""',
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
        ]
        for tag, attrs in icons[name]:
            rendered = " ".join(_jsxAttribute(key, value) for key, value in attrs.items())
            lines.append(f"            <{PRIMITIVES[tag]} {rendered} />")
        lines += [
            "        </Svg>",
            "    )",
        ]
    lines.append("")
    return "\n".join(lines)


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--lucide", required=True, type=Path, help="Lucide icons directory")
    parser.add_argument("--heroicons", required=True, type=Path, help="Heroicons outline directory")
    parser.add_argument("--output", required=True, type=Path, help="icon template path")
    args = parser.parse_args()

    icons: dict[str, list[IconNode]] = {}
    if not args.lucide.is_dir() or not args.heroicons.is_dir():
        raise SystemExit("icon sources not found; pass the extracted Lucide/Heroicons directories")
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
