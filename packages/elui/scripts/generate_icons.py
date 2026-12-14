"""Generate the ELUI icon package from Lucide and Heroicons sources.

Inputs are extracted npm tarballs:

- Lucide (ISC): ``package/icons`` from ``lucide-static``.
- Heroicons (MIT): ``package/{24/outline,24/solid,20/solid,16/solid}``.

Every icon becomes a direct JSX component in a family module
(``icons/user.py`` holds ``User``, ``UserCheck``...). Variants come from real
Heroicons geometry only: ``outline`` for every icon, plus ``solid``, ``mini``
and ``micro`` for icons that Heroicons provides and Lucide does not. Licenses
are reproduced in ``THIRD_PARTY_NOTICES.md``.

Usage:
    python scripts/generate_icons.py \
        --lucide package/icons \
        --heroicons package \
        --output src/elui/templates/icons
"""

from __future__ import annotations

import argparse
import json
import keyword
import xml.etree.ElementTree as ET
from collections import defaultdict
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

# Presentation attributes are applied by the Svg root, not per node.
DROPPED_ATTRIBUTES = frozenset(
    {"class", "style", "stroke", "stroke-width", "stroke-linecap", "stroke-linejoin"}
)

# Names a generated icon must never shadow.
RESERVED = frozenset(
    {
        "Element",
        "Svg",
        "SvgCircle",
        "SvgEllipse",
        "SvgLine",
        "SvgPath",
        "SvgPolygon",
        "SvgPolyline",
        "SvgRect",
        "iconNames",
    }
)

IconNode = tuple[str, dict[str, object]]
Variant = tuple[str, list[IconNode]]  # viewBox + nodes


def _scalar(value: str) -> object:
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


def loadIcons(lucide: Path, heroicons: Path) -> dict[str, dict[str, Variant]]:
    """Merge Lucide's list with Heroicons geometry, keeping Lucide names first."""
    icons: dict[str, dict[str, Variant]] = {}
    lucideNames: set[str] = set()
    for path in sorted(lucide.glob("*.svg")):
        icons[path.stem] = {"outline": ("0 0 24 24", parseIcon(path))}
        lucideNames.add(path.stem)

    heroiconsOutline = heroicons / "24" / "outline"
    for path in sorted(heroiconsOutline.glob("*.svg")):
        if path.stem in lucideNames:
            # Mixing Lucide outline with Heroicons variants would break the design.
            continue
        variants: dict[str, Variant] = {"outline": ("0 0 24 24", parseIcon(path))}
        for variant, subdirectory, viewBox in (
            ("solid", "24/solid", "0 0 24 24"),
            ("mini", "20/solid", "0 0 20 20"),
            ("micro", "16/solid", "0 0 16 16"),
        ):
            candidate = heroicons / subdirectory / path.name
            if candidate.exists():
                variants[variant] = (viewBox, parseIcon(candidate))
        icons[path.stem] = variants
    return icons


def _pascal(name: str) -> str:
    return "".join(part.capitalize() for part in name.split("-"))


def _componentNames(icons: dict[str, dict[str, Variant]]) -> dict[str, str]:
    used = set(RESERVED)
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


def _family(name: str) -> str:
    family = name.split("-")[0]
    return f"{family}_" if keyword.iskeyword(family) else family


def _jsxName(name: str) -> str:
    first, *rest = name.split("-")
    return first + "".join(part.capitalize() for part in rest)


def _jsxAttribute(name: str, value: object) -> str:
    key = _jsxName(name)
    if isinstance(value, str):
        escaped = value.replace("\\", "\\\\").replace('"', '\\"')
        return f'{key}="{escaped}"'
    return f"{key}={{{value}}}"


def _nodeLine(tag: str, attrs: dict[str, object], indent: str) -> str:
    rendered = " ".join(_jsxAttribute(key, value) for key, value in attrs.items())
    return f"{indent}<{PRIMITIVES[tag]} {rendered} />"


def _svgOpen(variant: str, viewBox: str, *, indent: str = "        ") -> list[str]:
    outline = variant == "outline"
    derived = variant == "solid-derived"
    stroked = outline or derived
    lines = [
        f"{indent}<Svg",
        f"{indent}    width={{size}}",
        f"{indent}    height={{size}}",
        f'{indent}    viewBox="{viewBox}"',
        f'{indent}    fill="none"' if outline else f'{indent}    fill={{color or "currentColor"}}',
        (
            f'{indent}    stroke={{color or "currentColor"}}'
            if stroked
            else f'{indent}    stroke="none"'
        ),
    ]
    if outline:
        lines.append(f"{indent}    strokeWidth={{strokeWidth}}")
    elif derived:
        # Hairline stroke keeps open paths (a search handle...) visible.
        lines.append(f"{indent}    strokeWidth={{1}}")
    if stroked:
        lines += [
            f'{indent}    strokeLinecap="round"',
            f'{indent}    strokeLinejoin="round"',
        ]
    lines += [
        f"{indent}    className={{className}}",
        f"{indent}    extraProps={{props}}",
        f'{indent}    style={{{{"cornerShape": "squircle"}}}}',
        f"{indent}>",
    ]
    return lines


def _renderIcon(name: str, variants: dict[str, Variant], component: str) -> list[str]:
    lines = [
        "",
        "",
        f"def {component}(",
        "    size: int = 24,",
        '    variant: str = "outline",',
        "    color: str | None = None,",
        "    strokeWidth: float = 1.5,",
        '    className: str = "",',
        "    **props: Any,",
        ") -> Element:",
    ]
    for variant in ("solid", "mini", "micro"):
        if variant not in variants:
            continue
        viewBox, nodes = variants[variant]
        lines += [
            f'    if variant == "{variant}":',
            "        return (",
            *_svgOpen(variant, viewBox, indent="            "),
            *(_nodeLine(tag, attrs, "                ") for tag, attrs in nodes),
            "        </Svg>",
            "        )",
        ]
    if "solid" not in variants:
        lines += [
            '    if variant == "solid":',
            "        return (",
            *_svgOpen("solid-derived", "0 0 24 24", indent="            "),
            *(_nodeLine(tag, attrs, "                ") for tag, attrs in variants["outline"][1]),
            "        </Svg>",
            "        )",
        ]
    for variant, fallback in (("mini", 20), ("micro", 16)):
        if variant not in variants:
            lines += [f'    if variant == "{variant}":', f"        size = {fallback}"]
    lines += [
        '    if variant not in ("outline", "mini", "micro"):',
        "        raise ValueError(",
        (
            f'            f"{component} has no {{variant!r}} variant; '
            'available: outline, solid, mini, micro"'
        ),
        "        )",
        "    return (",
        *_svgOpen("outline", variants["outline"][0]),
        *(_nodeLine(tag, attrs, "                ") for tag, attrs in variants["outline"][1]),
        "    </Svg>",
        "    )",
    ]
    return lines


def renderFamily(
    family: str,
    members: list[str],
    icons: dict[str, dict[str, Variant]],
    names: dict[str, str],
) -> str:
    usedTags = {tag for member in members for tag, _ in icons[member]["outline"][1]}
    imports = ", ".join(["Svg", *(PRIMITIVES[tag] for tag in sorted(usedTags))])
    lines = [
        "from __future__ import annotations",
        "",
        "from typing import Any",
        "",
        "from ruo import Element",
        f"from ruo.svg import {imports}",
        "",
        f"__all__ = [{', '.join(json.dumps(names[member]) for member in members)}]",
    ]
    for member in members:
        lines += _renderIcon(member, icons[member], names[member])
    lines.append("")
    return "\n".join(lines)


def _chunks(values: list[str], size: int = 6) -> list[str]:
    return [", ".join(values[index : index + size]) for index in range(0, len(values), size)]


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--lucide", required=True, type=Path, help="Lucide icons directory")
    parser.add_argument("--heroicons", required=True, type=Path, help="Heroicons package root")
    parser.add_argument("--output", required=True, type=Path, help="icons template directory")
    args = parser.parse_args()

    if not args.lucide.is_dir() or not (args.heroicons / "24" / "outline").is_dir():
        raise SystemExit("icon sources not found; pass the extracted Lucide/Heroicons directories")

    icons = loadIcons(args.lucide, args.heroicons)
    names = _componentNames(icons)
    families: dict[str, list[str]] = defaultdict(list)
    for name in sorted(icons):
        families[_family(name)].append(name)

    args.output.mkdir(parents=True, exist_ok=True)
    for stale in args.output.glob("*.pyt"):
        stale.unlink()
    for family, members in sorted(families.items()):
        (args.output / f"{family}.pyt").write_text(
            renderFamily(family, members, icons, names), encoding="utf-8"
        )

    init = ["from __future__ import annotations", ""]
    for family in sorted(families):
        init.append(f"from .{family} import *")
    init += ["", "__all__ = ["]
    for chunk in _chunks([json.dumps(names[name]) for name in sorted(icons)]):
        init.append(f"    {chunk},")
    init += ["]", ""]
    (args.output / "__init__.pyt").write_text("\n".join(init), encoding="utf-8")

    variantCount = sum(len(variants) for variants in icons.values())
    print(
        f"Wrote {len(icons)} icons in {len(families)} family modules "
        f"({variantCount} variants) to {args.output}"
    )


if __name__ == "__main__":
    main()
