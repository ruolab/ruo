"""Tests for easing, animation longhands, discrete transitions and 3D."""

from __future__ import annotations

from typing import Any

import pytest
import skia

from ruo import Style
from ruo.css import Keyframe, Keyframes
from ruo.layout import Frame
from ruo_skia import (
    SkiaBackend,
    _easing,
    _interpolatedValue,
    _parseTransforms,
    _rrectFor,
    _transformMatrix,
)


def fadeKeyframes(name: str = "fade") -> Keyframes:
    return Keyframes(name, (Keyframe(0.0, {"opacity": "0"}), Keyframe(1.0, {"opacity": "1"})))


def test_easing_supports_cubic_bezier_steps_and_linear() -> None:
    assert _easing("linear", 0.5) == 0.5
    assert 0.6 < _easing("ease", 0.5) < 0.9
    assert _easing("ease-in", 0.5) < _easing("ease-out", 0.5)
    assert _easing("cubic-bezier(0.42, 0, 0.58, 1)", 0.5) == pytest.approx(0.5)
    assert _easing("steps(4, end)", 0.5) == 0.5
    assert _easing("steps(4, start)", 0.5) == 0.75
    assert _easing("steps(4, jump-none)", 0.5) == 2 / 3
    assert _easing("linear(0, 1)", 0.25) == 0.25
    assert _easing("step-start", 0.25) == 1.0
    assert _easing("step-end", 0.25) == 0.0


def test_animation_longhands_override_the_shorthand() -> None:
    backend = SkiaBackend()
    backend.defineKeyframes("fade", fadeKeyframes())
    node = backend.createInstance(
        "View",
        {"style": Style(width=10, height=10, animationName="fade", animationDuration="2s")},
    )
    animation = backend._cssAnimations[id(node)][0]
    assert animation.spec.name == "fade"
    assert animation.spec.duration == 2.0


def test_multiple_animations_are_tracked_and_merged() -> None:
    backend = SkiaBackend()
    backend.defineKeyframes("fade", fadeKeyframes())
    backend.defineKeyframes(
        "grow",
        Keyframes("grow", (Keyframe(0.0, {"width": "0px"}), Keyframe(1.0, {"width": "10px"}))),
    )
    node = backend.createInstance(
        "View",
        {
            "style": Style(
                width=10,
                height=10,
                animation="fade 1s linear, grow 1s linear",
            )
        },
    )
    animations = backend._cssAnimations[id(node)]
    assert len(animations) == 2
    backend.advanceAnimations(animations[0].start + 0.5)
    assert backend._cssAnimated[id(node)]["opacity"] == 0.5
    assert float(backend._cssAnimated[id(node)]["width"][:-2]) == pytest.approx(5.0, abs=1e-3)


def test_paused_animation_holds_its_progress() -> None:
    backend = SkiaBackend()
    backend.defineKeyframes("fade", fadeKeyframes())
    node = backend.createInstance(
        "View",
        {
            "style": Style(
                width=10,
                height=10,
                animation="fade 1s linear",
                animationPlayState="paused",
            )
        },
    )
    animation = backend._cssAnimations[id(node)][0]
    backend.advanceAnimations(animation.start + 0.25)
    assert backend._cssAnimated[id(node)]["opacity"] == 0.25
    backend.advanceAnimations(animation.start + 0.75)
    assert backend._cssAnimated[id(node)]["opacity"] == 0.25


def test_discrete_transition_with_allow_discrete() -> None:
    backend = SkiaBackend()
    node = backend.createInstance(
        "View",
        {
            "style": Style(
                width=10,
                height=10,
                display="flex",
                transition="display 1s allow-discrete",
            )
        },
    )
    backend.updateInstance(
        node,
        {
            "style": Style(
                width=10,
                height=10,
                display="block",
                transition="display 1s allow-discrete",
            )
        },
        node.props,
    )
    animation = backend._animations[id(node)]["display"]
    backend.advanceAnimations(animation.start + 0.25)
    assert backend._style(node).display == "flex"
    backend.advanceAnimations(animation.start + 0.75)
    assert backend._style(node).display == "block"


def test_3d_transform_parsing_and_projection() -> None:
    transforms = _parseTransforms("rotateX(60deg) rotateY(30deg) translateZ(10px) scaleZ(2)")
    assert [transform.kind for transform in transforms] == [
        "rotateX",
        "rotateY",
        "translateZ",
        "scaleZ",
    ]
    matrix = _transformMatrix(transforms, 0.0, 0.0)
    assert round(matrix[3], 4) == round(0.5, 4)  # cos(60deg) vertical scale
    assert round(matrix[0], 4) == round(0.866, 4)  # cos(30deg) horizontal scale


def test_perspective_scales_translate_z() -> None:
    without = _transformMatrix(_parseTransforms("translateZ(50px)"), 0.0, 0.0)
    assert without[0] == 1.0
    withPerspective = _transformMatrix(
        _parseTransforms("perspective(100px) translateZ(50px)"), 0.0, 0.0
    )
    assert round(withPerspective[0], 3) == 2.0


def test_matrix3d_extracts_the_2d_affine_part() -> None:
    transforms = _parseTransforms("matrix3d(2,0,0,0, 0,3,0,0, 0,0,1,0, 5,7,0,1)")
    matrix = _transformMatrix(transforms, 0.0, 0.0)
    assert matrix == (2.0, 0.0, 0.0, 3.0, 5.0, 7.0)


def test_projective_matrix_matches_2d_and_applies_perspective() -> None:
    from ruo_skia import _transformMatrix44

    for text in ("translate(10px, 5px)", "scale(2, 3)", "rotate(45deg)"):
        transforms = _parseTransforms(text)
        affine = _transformMatrix(transforms, 50.0, 20.0)
        matrix = _transformMatrix44(transforms, 50.0, 20.0)
        projected = (
            matrix.get(0),
            matrix.get(3),
            matrix.get(1),
            matrix.get(4),
            matrix.get(2),
            matrix.get(5),
        )
        assert projected == pytest.approx(affine)

    perspective = _transformMatrix44(
        _parseTransforms("perspective(100px) translateZ(50px)"), 50.0, 50.0
    )
    assert perspective.get(8) == pytest.approx(0.5)
    center = perspective.mapXY(50, 50)
    assert (center.x(), center.y()) == pytest.approx((50, 50))
    edge = perspective.mapXY(0, 0)
    assert (edge.x(), edge.y()) == pytest.approx((-50, -50))


def test_backface_visibility_hides_flipped_projection() -> None:
    backend = SkiaBackend()
    node = backend.createInstance(
        "View",
        {
            "style": Style(
                width=20,
                height=20,
                transform="rotateY(180deg)",
                backfaceVisibility="hidden",
            )
        },
    )
    node.frame = Frame(0, 0, 20, 20)
    surface = skia.Surface(20, 20)
    canvas = surface.getCanvas()
    backend._drawNode(canvas, node)
    snapshot = surface.makeImageSnapshot()
    pixel = snapshot.toarray() if hasattr(snapshot, "toarray") else None
    if pixel is not None:
        assert int(pixel.sum()) == 0


def test_3d_transform_interpolation() -> None:
    assert _interpolatedValue("rotateX(0deg)", "rotateX(90deg)", 0.5) == "rotateX(45deg)"
    assert _interpolatedValue("rotateY(0deg)", "rotateY(90deg)", 0.5) == "rotateY(45deg)"
    assert _interpolatedValue("translateZ(0px)", "translateZ(10px)", 0.5) == "translateZ(5px)"
    assert _interpolatedValue("perspective(0px)", "perspective(10px)", 0.5) == "perspective(5px)"


def test_generic_token_interpolation_for_shadows() -> None:
    assert (
        _interpolatedValue("0px 0px 4px #000000", "10px 10px 8px #FFFFFF", 0.5)
        == "5px 5px 6px #808080"
    )
    assert _interpolatedValue("blur(0px)", "blur(4px)", 0.5) == "blur(2px)"


def test_per_corner_radius_rrect() -> None:
    rect = skia.Rect.MakeXYWH(0, 0, 100, 50)
    style = Style(
        borderTopLeftRadius=10,
        borderTopRightRadius=0,
        borderBottomRightRadius="6px",
        borderBottomLeftRadius="4px",
    )
    rrect = _rrectFor(rect, style)
    assert rrect.radii(skia.RRect.kUpperLeft_Corner) == skia.Point(10, 10)
    assert rrect.radii(skia.RRect.kUpperRight_Corner) == skia.Point(0, 0)
    assert rrect.radii(skia.RRect.kLowerRight_Corner) == skia.Point(6, 6)
    assert rrect.radii(skia.RRect.kLowerLeft_Corner) == skia.Point(4, 4)


def test_while_styles_merge_with_backend_interaction_state() -> None:
    backend = SkiaBackend()
    node = backend.createInstance(
        "View",
        {
            "style": Style(opacity=0.5),
            "_whileHoverStyle": Style(opacity=1),
            "_whileTapStyle": Style(width=1),
            "_whileFocusStyle": Style(height=2),
        },
    )
    assert backend._style(node).opacity == 0.5
    backend._hoveredNode = node
    assert backend._style(node).opacity == 1
    backend._pressedNode = node
    assert backend._style(node).width == 1
    backend._focusedNode = node
    assert backend._style(node).height == 2
    backend._hoveredNode = None
    backend._pressedNode = None
    backend._focusedNode = None
    assert backend._style(node).opacity == 0.5


def test_scroll_timeline_drives_animation_progress() -> None:
    backend = SkiaBackend()
    backend.defineKeyframes("fade", fadeKeyframes())
    container = backend.createInstance("View", {"style": Style(width=100, height=100)})
    container.frame = Frame(0, 0, 100, 100)
    node = backend.createInstance(
        "View",
        {
            "style": Style(
                width=100,
                height=300,
                animation="fade 1s linear",
                animationTimeline="scroll()",
                animationRange="0% 100%",
            )
        },
    )
    node.frame = Frame(0, 0, 100, 300)
    backend.appendChild(container, node)
    backend._ensureCssAnimation(node)

    assert backend._style(node).opacity == pytest.approx(0.0)
    container.scrollY = 100
    assert backend._style(node).opacity == pytest.approx(0.5)
    container.scrollY = 200
    assert backend._style(node).opacity == pytest.approx(1.0)
    assert backend.hasAnimations() is False


def test_named_scroll_timeline_is_wired_from_the_stylesheet() -> None:
    from ruo import Root, View
    from ruo.css import stylesheetFromCss
    from ruo.layout import Size

    sheet = stylesheetFromCss(
        """
        @scroll-timeline --progress { source: selector(#scroller); orientation: block; }
        @keyframes fade { from { opacity: 0; } to { opacity: 1; } }
        .animated { animation: fade 1s linear; animation-timeline: --progress; }
        """
    )
    backend = SkiaBackend()
    containerNode = backend.createInstance("View", {"style": Style(width=100, height=100)})
    root = Root(backend, containerNode, size=Size(100, 100), styles=sheet)
    root.render(
        View(
            id="scroller",
            style=Style(width=100, height=100, overflowY="scroll"),
            children=[View(className="animated", style=Style(width=100, height=300))],
        )
    )
    scroller = containerNode.children[0]
    animated = scroller.children[0]
    assert animated.props["style"].animationTimeline == "scroll(y:scroller)"
    scroller.scrollY = 100
    assert backend._style(animated).opacity == pytest.approx(0.5)


def test_offset_path_and_distance_transform() -> None:
    from ruo_skia import _offsetTransform

    frame = Frame(0, 0, 100, 50)
    offset = _offsetTransform(Style(offsetPath='path("M0 0 L100 0")', offsetDistance="25%"), frame)
    assert offset is not None
    x, y, angle, anchorX, anchorY = offset
    assert x == pytest.approx(25)
    assert y == pytest.approx(0)
    assert angle == pytest.approx(0)
    assert (anchorX, anchorY) == (50, 25)

    rotated = _offsetTransform(
        Style(offsetPath='path("M0 0 L100 0")', offsetDistance=50, offsetRotate="auto 90deg"),
        frame,
    )
    assert rotated is not None
    assert rotated[2] == pytest.approx(90)

    circle = _offsetTransform(
        Style(offsetPath="circle(10px at 50px 50px)", offsetDistance="50%"), frame
    )
    assert circle is not None
    assert circle[0] == pytest.approx(40)
    assert circle[1] == pytest.approx(50)


def test_render_pdf_honours_page_size_and_margins() -> None:
    from ruo import Root, Text, View
    from ruo.css import resolvePageStyle, stylesheetFromCss
    from ruo.layout import Size
    from ruo_skia import _pageMargins, _pageSize

    sheet = stylesheetFromCss("@page { size: A4 landscape; margin: 10mm; }")
    page = resolvePageStyle(sheet)
    width, height = _pageSize(page.get("size"), 200, 100)
    assert (round(width), round(height)) == (842, 595)
    top, right, bottom, left = _pageMargins(page.get("margin"))
    assert round(left) == round(right) == round(top) == round(bottom)

    backend = SkiaBackend()
    rootNode = backend.createInstance("View", {"style": Style(width=200, height=100)})
    root = Root(backend, rootNode, size=Size(200, 100))
    root.render(
        View(
            style=Style(width=200, height=100, backgroundColor="#FFFFFF"),
            children=[Text(children=["PDF"], style=Style(fontSize=20))],
        )
    )
    pdf = backend.renderPdf(rootNode, 200, 100, page)
    assert pdf.startswith(b"%PDF")
    assert len(pdf) > 500


def _textNode(backend: SkiaBackend, text: str, **props: Any) -> Any:
    node = backend.createInstance(
        "Text", {"style": Style(width=200, height=40, fontSize=10), **props}
    )
    node.frame = Frame(0, 0, 200, 40)
    child = backend.createText(text)
    backend.appendChild(node, child)
    return node


def test_text_index_at_maps_points_to_characters() -> None:
    backend = SkiaBackend()
    node = _textNode(backend, "hello world")
    font = backend._font(Style(fontSize=10))
    x = font.measureText("he")
    assert backend._textIndexAt(node, x + 0.5, 5) == 2
    assert backend._textIndexAt(node, 0, 5) == 0


def test_text_selection_highlight_is_painted() -> None:
    backend = SkiaBackend()

    def render(selected: bool) -> bytes:
        node = _textNode(backend, "hello world")
        if selected:
            node.props["_selectionAnchor"] = 0
            node.props["_selectionFocus"] = 5
        surface = skia.Surface(200, 40)
        canvas = surface.getCanvas()
        canvas.clear(skia.ColorWHITE)
        backend._drawNode(canvas, node)
        return bytes(surface.makeImageSnapshot().encodeToData())

    assert render(False) != render(True)


def test_unicode_range_parsing_and_per_character_fonts() -> None:
    from pathlib import Path

    from ruo.css import stylesheetFromCss
    from ruo_skia import _unicodeRanges

    assert _unicodeRanges("U+0000-00FF, U+4??") == ((0, 0xFF), (0x400, 0x4FF))
    assert _unicodeRanges(None) == ((0, 0x10FFFF),)

    fontDirectory = Path("/usr/share/fonts/truetype/liberation")
    serif = fontDirectory / "LiberationSerif-Regular.ttf"
    sans = fontDirectory / "LiberationSans-Regular.ttf"
    if not serif.is_file() or not sans.is_file():
        return
    sheet = stylesheetFromCss(
        f"""
        @font-face {{ font-family: "Probe"; src: url({serif}); unicode-range: U+0000-007F; }}
        @font-face {{ font-family: "Probe"; src: url({sans}); unicode-range: U+0080-FFFF; }}
        """
    )
    backend = SkiaBackend()
    for face in sheet.fontFaces:
        descriptors = face.descriptors
        backend.defineFontFace(
            str(descriptors["font-family"]), str(descriptors["src"]), descriptors
        )
    latin = backend._fontForChar(Style(fontFamily="Probe"), "A")
    accented = backend._fontForChar(Style(fontFamily="Probe"), "é")
    assert latin.getTypeface().getFamilyName() != accented.getTypeface().getFamilyName()
    fallback = backend._fontForChar(Style(fontFamily="Probe"), "\u2603")
    assert fallback is not None


def test_border_image_shorthand_is_parsed() -> None:
    from ruo_skia import _parseBorderImage

    spec = _parseBorderImage('url("frame.svg") 10 20 fill / 5px 6px round')
    assert spec is not None
    assert spec.source == "frame.svg"
    assert spec.slices == ("10", "20", "10", "20")
    assert spec.widths == ("5px", "6px", "5px", "6px")
    assert spec.repeat == "round"
    assert spec.fill is True


def test_per_side_border_styles_and_border_image_render(tmp_path: object) -> None:
    from pathlib import Path

    from ruo import Root, Text, View
    from ruo.layout import Size

    directory = Path(str(tmp_path))
    svg = directory / "frame.svg"
    svg.write_text(
        '<svg xmlns="http://www.w3.org/2000/svg" width="30" height="30">'
        '<rect x="0" y="0" width="30" height="30" fill="#FF0000"/></svg>',
        encoding="utf-8",
    )
    backend = SkiaBackend()
    rootNode = backend.createInstance("View", {"style": Style(width=120, height=60)})
    root = Root(backend, rootNode, size=Size(120, 60))
    root.render(
        View(
            style=Style(
                width=120,
                height=60,
                borderWidth=10,
                borderTopStyle="dashed",
                borderRightStyle="dotted",
                borderBottomStyle="double",
                borderLeftColor="#00FF00",
            ),
            children=[Text(children=["x"])],
        )
    )
    assert backend.renderPng(rootNode, 120, 60).startswith(b"\x89PNG\r\n\x1a\n")

    root.render(
        View(
            style=Style(
                width=120,
                height=60,
                borderWidth=10,
                borderImage=f"url({svg}) 10 / 10px stretch",
            ),
            children=[Text(children=["x"])],
        )
    )
    assert backend.renderPng(rootNode, 120, 60).startswith(b"\x89PNG\r\n\x1a\n")


def test_per_corner_radius_accepts_ellipse_syntax() -> None:
    rect = skia.Rect.MakeXYWH(0, 0, 100, 50)
    style = Style(borderTopLeftRadius="10px / 20px")
    rrect = _rrectFor(rect, style)
    assert rrect.radii(skia.RRect.kUpperLeft_Corner) == skia.Point(15, 15)
