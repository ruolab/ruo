"""Run the Ruo showcase dashboard with the Skia renderer."""

from pathlib import Path

from ruo import StyleSheet, View
from ruo.css import stylesheetFromCss
from ruo_lang.import_hook import install
from ruo_skia.gsk import run

ROOT = Path(__file__).parent
install([ROOT])


def styles() -> StyleSheet:
    return stylesheetFromCss((ROOT / "style.css").read_text(encoding="utf-8"))


def app():
    from components import ComponentGallery
    from dashboard import Dashboard

    return View(
        className="showcase-root",
        children=[Dashboard(), ComponentGallery()],
    )


if __name__ == "__main__":
    run(
        app,
        title="Dashboard",
        size=(1280, 800),
        watch=ROOT,
        styles=styles,
    )
