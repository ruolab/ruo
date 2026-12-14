"""Serve the ELUI gallery with the Ruo web backend."""

from pathlib import Path

from ruo import View
from ruo.css import stylesheetFromCss
from ruo.element import el
from ruo_lang.import_hook import install
from ruo_web.server import serve
from tokens import arbitraryClasses
from utils.tailwind import tailwindCss

ROOT = Path(__file__).parent
install([ROOT])


def styles():
    customCss = (ROOT / "style.css").read_text(encoding="utf-8")
    return stylesheetFromCss(customCss + "\n" + tailwindCss(arbitraryClasses(ROOT)))


def app():
    from gallery import Gallery

    return View(
        style={"flex": 1, "backgroundColor": "#FFFFFF", "color": "#18181B"},
        children=[el(Gallery)],
    )


if __name__ == "__main__":
    serve(app, styles=styles, port=8765, size=(1100, 800), watch=ROOT)
