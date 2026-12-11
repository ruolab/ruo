from __future__ import annotations

import pytest

from ruo import Canvas, Root, Scene, StyleSheet, Text, View
from ruo.canvas import renderCanvasSvg, renderSceneSvg
from ruo.layout import Size
from ruo_skia import SkiaBackend


def test_canvas_vector_commands() -> None:
    svg = renderCanvasSvg(
        [
            {"kind": "roundedRect", "x": 4, "y": 4, "width": 40, "height": 30, "radius": 8},
            {"kind": "circle", "cx": 20, "cy": 20, "r": 10, "fill": "#F500ED"},
            {"kind": "path", "d": "M0 0L10 10", "stroke": "white", "fill": "none"},
            {"kind": "text", "x": 10, "y": 40, "text": "Hello & welcome"},
        ],
        width=100,
        height=60,
    )

    assert svg.startswith("<svg")
    assert 'viewBox="0 0 100 60"' in svg
    assert "<rect" in svg and 'rx="8"' in svg
    assert "<circle" in svg
    assert "<path" in svg
    assert "Hello &amp; welcome" in svg


def test_scene_minimal_3d() -> None:
    svg = renderSceneSvg(
        [
            {"kind": "cube", "position": [0, 0, 0], "size": 1, "color": "#F500ED"},
            {"kind": "sphere", "position": [2, 0, 0], "size": 1, "color": "#44AAFF"},
            {"kind": "line", "vertices": [[0, 0, 0], [1, 1, 1]], "color": "white"},
            {"kind": "point", "position": [0, 1, 0], "color": "yellow"},
            {
                "kind": "mesh",
                "vertices": [[0, 0, 0], [1, 0, 0], [0, 1, 0]],
                "faces": [[0, 1, 2]],
                "color": "red",
            },
        ],
        rotation=[0.3, 0.5, 0],
    )

    assert "<polygon" in svg
    assert "<line" in svg
    assert "<circle" in svg
    assert len(svg) > 500


def test_canvas_scene_render_svg_png_pixels() -> None:
    pytest.importorskip("skia")
    backend = SkiaBackend()
    node = backend.createInstance("View", {})
    root = Root(backend, node, size=Size(320, 240), styles=StyleSheet({}))
    root.render(
        View(
            children=[
                Canvas(
                    commands=[{"kind": "rect", "x": 0, "y": 0, "width": 30, "height": 30}],
                    width=40,
                    height=40,
                ),
                Scene(objects=[{"kind": "cube"}], width=120, height=120),
            ]
        )
    )

    svg = backend.renderSvg(node, 320, 240).decode()
    png = backend.renderPng(node, 320, 240)
    pixels, pixelWidth, pixelHeight = backend.renderPixels(node, 320, 240)
    assert svg.startswith("<?xml") or svg.lstrip().startswith("<svg")
    assert png.startswith(b"\x89PNG\r\n\x1a\n")
    assert len(pixels) == pixelWidth * pixelHeight * 4
    assert "<rect" in svg or "<path" in svg


def test_text_can_nest_and_paint_like_view() -> None:
    pytest.importorskip("skia")
    backend = SkiaBackend()
    node = backend.createInstance("View", {})
    root = Root(backend, node, size=Size(320, 240), styles=StyleSheet({}))
    root.render(
        View(
            children=[
                Text(
                    style={"backgroundColor": "#111111", "borderRadius": 8, "padding": 8},
                    children=[
                        Text(children="Paragraph one."),
                        Text(children="Span-like nested text."),
                    ],
                )
            ]
        )
    )
    svg = backend.renderSvg(node, 320, 240).decode()
    assert "Paragraph" in svg
    assert "one." in svg
    assert "Span-like nested text." in svg
