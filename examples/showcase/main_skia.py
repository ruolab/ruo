"""Run the Ruo showcase dashboard with the Skia renderer.

The GSk showcase (``main.py``) cannot paint ``corner-shape``: Gsk rounded
clips only support circular corners. This entry point uses the Skia/Cairo
renderer and appends a corner-shape row, so the property is visible next to
the shadcn dashboard.

    uv run python examples/showcase/main_skia.py
"""

from __future__ import annotations

from pathlib import Path

from main import app, styles
from ruo import Style, Text, View
from ruo_skia import run

ROOT = Path(__file__).parent

SHAPES = ("round", "squircle", "bevel", "square", "scoop", "notch")


def cornerShapes() -> View:
    """One shadcn card per corner-shape keyword."""
    return View(
        style=Style(padding=24, gap=12),
        children=[
            Text(
                children=["corner-shape, une carte par forme (rendu Skia)"],
                style=Style(fontSize=16, fontWeight="bold"),
            ),
            View(
                style=Style(flexDirection="row", flexWrap="wrap", gap=12),
                children=[
                    View(
                        style=Style(
                            width=140,
                            height=80,
                            padding=12,
                            backgroundColor="#FFFFFF",
                            borderWidth=1,
                            borderColor="#E4E4E7",
                            borderRadius=24,
                            cornerShape=shape,
                        ),
                        children=[
                            Text(
                                children=[shape],
                                style=Style(color="#09090B"),
                            )
                        ],
                    )
                    for shape in SHAPES
                ],
            ),
        ],
    )


def skiaApp() -> View:
    base = app()
    return View(
        className="showcase-root",
        children=[*base.children, cornerShapes()],
    )


if __name__ == "__main__":
    run(
        skiaApp,
        title="Dashboard · Skia",
        size=(1280, 900),
        watch=ROOT,
        styles=styles,
    )
