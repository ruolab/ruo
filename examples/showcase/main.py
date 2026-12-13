"""Run the Ruo showcase dashboard with the Skia renderer."""

import re
from pathlib import Path

from ruo import StyleSheet, View
from ruo.element import el
from ruo.css import stylesheetFromCss
from ruo_lang.import_hook import install
from ruo_skia.gsk import run
from utils.tailwind import tailwindCss

ROOT = Path(__file__).parent
install([ROOT])

_ARBITRARY = re.compile(r"[a-z][a-z0-9-]*-\[[^\]]+\]")


def arbitraryClasses() -> list[str]:
    """Arbitrary-value classes used by the showcase sources."""
    tokens: set[str] = set()
    for path in ROOT.rglob("*.py"):
        tokens.update(_ARBITRARY.findall(path.read_text(encoding="utf-8")))
    return sorted(
        token
        for token in tokens
        if any(char.isdigit() for char in token.split("[", 1)[1].rstrip("]"))
        or token.split("[", 1)[1].startswith(("#", "var(", "calc(", "color("))
    )


def styles() -> StyleSheet:
    customCss = (ROOT / "style.css").read_text(encoding="utf-8")
    return stylesheetFromCss(customCss + "\n" + tailwindCss(arbitraryClasses()))


def app():
    from component import ComponentGallery
    from dashboard import Dashboard

    return View(
        className="showcase-root",
        # children=[el(Dashboard), el(ComponentGallery)],
        children=[el(Dashboard)],
    )


if __name__ == "__main__":
    run(
        app,
        title="Dashboard",
        size=(1280, 800),
        watch=ROOT,
        styles=styles,
        icon=ROOT / "assets" / "icon-desktop.svg",
    )
