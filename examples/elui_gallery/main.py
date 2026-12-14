"""Run the ELUI gallery with the Skia renderer."""

from pathlib import Path

from ruo import View
from ruo.element import el
from ruo.css import stylesheetFromCss
from ruo_lang.import_hook import install
from ruo_skia.gsk import run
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
    run(app, title="ELUI Gallery", size=(1100, 800), watch=ROOT, styles=styles)
