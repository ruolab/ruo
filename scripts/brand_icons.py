"""Render the Ruo brand PNG sets from the SVG sources.

Rasterizes with rsvg-convert when installed, else cairosvg:

    uv run --with cairosvg python scripts/brand_icons.py

The iOS AppIcon is generated too, but xtool has no asset catalog or
CFBundleIcons support yet, so it cannot be installed by the shell today.
"""

from __future__ import annotations

import shutil
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
BRAND = ROOT / "public" / "brand"
OUT = BRAND / "generated"

#: (source SVG, output name, size in pixels)
ICONS = [
    ("ruo-go-icon.svg", "ios-appicon-1024.png", 1024),
    ("ruo-go-icon.svg", "ios-appicon-180.png", 180),
    ("ruo-go-icon.svg", "ios-appicon-120.png", 120),
    ("ruo-go-icon.svg", "android-foreground-432.png", 432),
    ("ruo-go-icon.svg", "pwa-maskable-512.png", 512),
    ("ruo-go-icon.svg", "desktop-512.png", 512),
    ("ruo-mark.svg", "favicon-32.png", 32),
    ("ruo-mark.svg", "favicon-16.png", 16),
]


def render(source: Path, target: Path, size: int) -> None:
    target.parent.mkdir(parents=True, exist_ok=True)
    if shutil.which("rsvg-convert"):
        subprocess.run(
            ["rsvg-convert", "-w", str(size), "-h", str(size), "-o", str(target), str(source)],
            check=True,
        )
        return
    import cairosvg  # type: ignore[import-not-found]

    cairosvg.svg2png(url=str(source), write_to=str(target), output_width=size, output_height=size)


def main() -> int:
    for name, output, size in ICONS:
        source = BRAND / name
        if not source.is_file():
            print(f"missing {source}", file=sys.stderr)
            return 1
        render(source, OUT / output, size)
        print(f"{output} {size}x{size}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
