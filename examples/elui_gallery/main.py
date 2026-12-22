"""Run the ELUI gallery with the Skia renderer."""

import sys
from pathlib import Path

from ruo import View
from ruo.element import el
from ruo.css import stylesheetFromCss
from ruo_lang.import_hook import install
from ruo_skia.gsk import run

ROOT = Path(__file__).parent
sys.path.insert(0, str(ROOT / "src"))

from tokens import arbitraryClasses  # noqa: E402
from utils.tailwind import tailwindCss  # noqa: E402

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
