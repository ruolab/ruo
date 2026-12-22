"""Tests for easing, animation longhands, discrete transitions and 3D."""

from __future__ import annotations

from typing import Any

import pytest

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

skia = pytest.importorskip("skia")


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


def test_transition_shorthand_delay_is_the_second_time() -> None:
    from ruo_skia import _transitionDelay

    assert _transitionDelay(Style(transition="display 1s allow-discrete")) == 0.0
    assert _transitionDelay(Style(transition="opacity 200ms ease 50ms")) == 0.05
    assert _transitionDelay(
        Style(transition="opacity 200ms cubic-bezier(0.4, 0, 0.2, 1) 100ms")
    ) == pytest.approx(0.1)
    assert _transitionDelay(Style(transition="opacity .3s .5s")) == pytest.approx(0.5)
    assert _transitionDelay(Style(transition="opacity 1s -200ms")) == pytest.approx(-0.2)
    # Limitation: one delay applies to every property, taken from the first one.
    assert _transitionDelay(Style(transition="opacity 1s, transform 2s 3s")) == 0.0
    assert _transitionDelay(Style(transitionDelay="250ms", transition="opacity 1s")) == 0.25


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
            children=[View(className="animated", style=Style(width=100, height=300, flexShrink=0))],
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


def test_background_image_url_is_painted(tmp_path: object) -> None:
    from pathlib import Path

    from ruo import Root, View
    from ruo.layout import Size

    directory = Path(str(tmp_path))
    svg = directory / "background.svg"
    svg.write_text(
        '<svg xmlns="http://www.w3.org/2000/svg" width="20" height="20">'
        '<rect width="20" height="20" fill="#FF0000"/></svg>',
        encoding="utf-8",
    )
    backend = SkiaBackend()
    rootNode = backend.createInstance("View", {"style": Style(width=20, height=20)})
    root = Root(backend, rootNode, size=Size(20, 20))

    def rendered(source: str | None) -> bytes:
        root.render(View(style=Style(width=20, height=20, backgroundImage=source)))
        return backend.renderPng(rootNode, 20, 20)

    plain = rendered(None)
    painted = rendered(f"url({svg})")
    assert painted != plain
    assert rendered("url(/definitely/missing.png)") == plain


def test_clip_path_path_shape_rect_and_xywh() -> None:
    from ruo_skia import _parseClipPath, _parseShapePath

    pathClip = _parseClipPath('path("M0 0 L10 0 L10 10 Z")')
    assert pathClip is not None
    assert pathClip.kind == "path"
    assert pathClip.text == "M0 0 L10 0 L10 10 Z"

    shapeClip = _parseClipPath("shape(from 0 0, line to 10px 0, close)")
    assert shapeClip is not None
    assert shapeClip.kind == "shape"

    rectClip = _parseClipPath("rect(10px 20px 30px 40px round 5px)")
    assert rectClip is not None
    assert rectClip.kind == "rect"
    assert rectClip.radius == 5.0
    assert len(rectClip.values) == 4

    xywhClip = _parseClipPath("xywh(1px 2px 3px 4px)")
    assert xywhClip is not None
    assert xywhClip.kind == "xywh"

    frame = Frame(10, 20, 100, 50)
    path = _parseShapePath(
        "from 0 0, line to 100% 0, line to 100% 100%, line to 0 100%, close", frame
    )
    assert path is not None
    bounds = path.computeTightBounds()
    assert (bounds.left(), bounds.top(), bounds.right(), bounds.bottom()) == (
        10,
        20,
        110,
        70,
    )


def test_clip_path_path_renders() -> None:
    from ruo import Root, Text, View
    from ruo.layout import Size

    backend = SkiaBackend()
    rootNode = backend.createInstance("View", {"style": Style(width=40, height=40)})
    root = Root(backend, rootNode, size=Size(40, 40))
    root.render(
        View(
            style=Style(
                width=40,
                height=40,
                backgroundColor="#FF0000",
                clipPath='path("M0 0 L40 0 L0 40 Z")',
            ),
            children=[Text(children=["x"])],
        )
    )
    assert backend.renderPng(rootNode, 40, 40).startswith(b"\x89PNG\r\n\x1a\n")


def test_text_wrap_balance_pretty_and_nowrap() -> None:
    from ruo_skia import _textLines

    measure = lambda value: len(value) * 10.0  # noqa: E731
    text = "aaaa bbbb cccc dddd eeee"
    normal = _textLines(text, 100, measure, Style())
    balanced = _textLines(text, 100, measure, Style(textWrap="balance"))
    assert len(balanced) == len(normal)
    normalSpread = max(map(measure, normal)) - min(map(measure, normal))
    balancedSpread = max(map(measure, balanced)) - min(map(measure, balanced))
    assert balancedSpread <= normalSpread

    nowrap = _textLines(text, 100, measure, Style(textWrap="nowrap"))
    assert nowrap == [text]

    prettyText = "aaaa bbbb cccc dddd eeee ff"
    pretty = _textLines(prettyText, 100, measure, Style(textWrap="pretty"))
    assert pretty


def test_font_style_stretch_and_variant_mapping() -> None:
    from ruo_skia import _fontStyleKey

    assert _fontStyleKey(Style(fontStyle="italic", fontWeight="bold", fontStretch="condensed")) == (
        700,
        3,
        1,
    )
    assert _fontStyleKey(Style(fontStyle="oblique", fontStretch="120%")) == (400, 6, 1)
    assert _fontStyleKey(Style()) == (400, 5, 0)

    pytest.importorskip("gi")
    from gi.repository import Pango

    from ruo_skia.gsk import _pangoDescription

    desc = _pangoDescription(
        Style(fontStyle="italic", fontStretch="condensed", fontVariant="small-caps")
    )
    assert desc.get_style() == Pango.Style.ITALIC
    assert desc.get_stretch() == Pango.Stretch.CONDENSED
    assert desc.get_variant() == Pango.Variant.SMALL_CAPS


def test_word_spacing_affects_wrapping_and_painting() -> None:
    from ruo import Root, Text, View
    from ruo.layout import Size

    backend = SkiaBackend()
    rootNode = backend.createInstance("View", {"style": Style(width=80, height=200)})
    root = Root(backend, rootNode, size=Size(80, 200))

    def rendered(spacing: str | None) -> bytes:
        root.render(
            View(
                style=Style(width=80, height=200),
                children=[
                    Text(
                        style=Style(width=80, fontSize=10, wordSpacing=spacing),
                        children=["one two three four five six"],
                    )
                ],
            )
        )
        return backend.renderPng(rootNode, 80, 200)

    assert rendered(None) != rendered("20px")


def test_mask_helpers_and_rendering() -> None:
    from ruo import Root, View
    from ruo.layout import Size
    from ruo_skia import _maskSizePair, _maskTiles, _parseMaskLayers

    frame = Frame(0, 0, 100, 50)
    layers = _parseMaskLayers("url(a.png), linear-gradient(#000, transparent)")
    assert len(layers) == 2
    assert _parseMaskLayers("none") == []
    assert _maskSizePair("cover", frame, (10, 10)) == (100, 100)
    assert _maskSizePair("contain", frame, (10, 10)) == (50, 50)
    assert _maskSizePair("50% 10px", frame, (10, 10)) == (50, 10)
    assert len(_maskTiles("no-repeat", frame, (0, 0), (20, 20))) == 1
    assert len(_maskTiles("repeat", frame, (0, 0), (20, 20))) > 1

    backend = SkiaBackend()
    rootNode = backend.createInstance("View", {"style": Style(width=40, height=40)})
    root = Root(backend, rootNode, size=Size(40, 40))

    def rendered(mask: str | None) -> bytes:
        root.render(
            View(style=Style(width=40, height=40, backgroundColor="#FF0000", maskImage=mask))
        )
        return backend.renderPng(rootNode, 40, 40)

    plain = rendered(None)
    assert rendered("none") == plain
    assert rendered("linear-gradient(to right, black, transparent)") != plain


def test_mask_boxes_and_space_round_tiling() -> None:
    from ruo_skia import _maskTiles

    backend = SkiaBackend()
    frame = Frame(10, 20, 100, 50)
    style = Style(maskOrigin="content-box", maskClip="padding-box", padding=5, borderWidth=2)
    origin = backend._maskBox(frame, style, "content-box")
    assert origin is not None
    assert (origin.x, origin.y, origin.width, origin.height) == (17, 27, 86, 36)
    clip = backend._maskBox(frame, style, "padding-box")
    assert clip is not None
    assert (clip.x, clip.y, clip.width, clip.height) == (12, 22, 96, 46)
    assert backend._maskBox(frame, style, "no-clip") is None

    space = _maskTiles("space", Frame(0, 0, 100, 100), (0, 0), (30, 30))
    assert len(space) == 9
    assert sorted({tile.x for tile in space}) == pytest.approx([0, 35, 70])
    rounded = _maskTiles("round", Frame(0, 0, 100, 100), (0, 0), (30, 30))
    assert len(rounded) == 9
    assert rounded[0].width == pytest.approx(100 / 3)


def test_cairo_mask_is_applied_to_the_group() -> None:
    pytest.importorskip("cairo")

    backend = SkiaBackend()

    def rendered(mask: str | None) -> bytes:
        node = backend.createInstance(
            "View",
            {
                "style": Style(
                    width=40,
                    height=40,
                    backgroundColor="#FF0000",
                    maskImage=mask,
                )
            },
        )
        node.frame = Frame(0, 0, 40, 40)
        pixels, _width, _height = backend.renderPixels(node, 40, 40)
        return bytes(pixels)

    plain = rendered(None)
    assert rendered("none") == plain
    assert rendered("linear-gradient(to right, black, transparent)") != plain


def test_gsk_mask_node_is_painted() -> None:
    pytest.importorskip("gi")
    import gi

    gi.require_version("Gtk", "4.0")
    gi.require_version("Gsk", "4.0")
    from gi.repository import Gsk, Gtk

    from ruo_skia.gsk import Painter

    class FakeWidget:
        def get_scale_factor(self) -> int:
            return 1

    node = type(
        "Node",
        (),
        {
            "kind": "View",
            "props": {
                "style": Style(
                    width=40,
                    height=40,
                    backgroundColor="#FF0000",
                    maskImage="linear-gradient(to right, black, transparent)",
                )
            },
            "children": [],
            "frame": Frame(0, 0, 40, 40),
            "scrollX": 0.0,
            "scrollY": 0.0,
            "parent": None,
        },
    )()
    painter = Painter(FakeWidget())
    snapshot = Gtk.Snapshot.new()
    painter.paint(snapshot, node)
    rendered = snapshot.to_node()
    assert rendered is not None
    assert rendered.get_node_type() == Gsk.RenderNodeType.MASK_NODE


def test_view_transition_crossfade_and_pseudo_duration() -> None:
    from ruo import Root, View
    from ruo.css import stylesheetFromCss
    from ruo.layout import Size

    backend = SkiaBackend()
    rootNode = backend.createInstance("View", {"style": Style(width=40, height=40)})
    sheet = stylesheetFromCss(
        """
        ::view-transition-old(root) { animation-duration: 0.5s; opacity: 0.8; }
        ::view-transition-new(root) { opacity: 0.5; }
        """
    )
    root = Root(backend, rootNode, size=Size(40, 40), styles=sheet)
    root.render(View(style=Style(width=40, height=40, backgroundColor="#FF0000")))

    started = root.startViewTransition(
        lambda: root.render(View(style=Style(width=40, height=40, backgroundColor="#0000FF")))
    )
    assert started is True
    active = backend._viewTransition
    assert active is not None
    assert active["duration"] == pytest.approx(0.5)
    assert active["oldOpacity"] == pytest.approx(0.8)
    assert active["newOpacity"] == pytest.approx(0.5)
    assert active["new"] is not None

    assert backend.renderPng(rootNode, 40, 40).startswith(b"\x89PNG")
    assert backend.renderPixels(rootNode, 40, 40)[0]
    active["start"] -= 1
    backend.renderPng(rootNode, 40, 40)
    assert backend._viewTransition is None


def test_text_decoration_color_and_style_are_painted() -> None:
    from ruo import Root, Text, View
    from ruo.layout import Size

    backend = SkiaBackend()
    rootNode = backend.createInstance("View", {"style": Style(width=80, height=30)})
    root = Root(backend, rootNode, size=Size(80, 30))

    def rendered(**props: Any) -> bytes:
        root.render(
            View(
                style=Style(width=80, height=30, backgroundColor="#FFFFFF"),
                children=[
                    Text(style=Style(fontSize=20, color="#000000", **props), children=["Hi"])
                ],
            )
        )
        return backend.renderPng(rootNode, 80, 30)

    plain = rendered()
    underlined = rendered(textDecorationLine="underline")
    assert underlined != plain
    assert rendered(textDecorationLine="underline", textDecorationColor="#FF0000") != underlined
    assert rendered(textDecorationLine="underline", textDecorationStyle="wavy") != plain
    assert rendered(textDecorationLine="underline overline", textDecorationStyle="double") != plain


def test_cursor_style_overrides_the_contextual_cursor() -> None:
    from ruo_skia import _cursorFor

    assert _cursorFor(Style(cursor="pointer"), "default") == "pointer"
    assert _cursorFor(Style(cursor="text"), "pointer") == "text"
    assert _cursorFor(Style(), "text") == "text"
    assert _cursorFor(None, "default") == "default"


def test_perspective_property_composes_with_3d_transforms() -> None:
    from ruo import Root, View
    from ruo.layout import Size
    from ruo_skia import _perspectiveMatrix

    backend = SkiaBackend()
    rootNode = backend.createInstance("View", {"style": Style(width=40, height=40)})
    root = Root(backend, rootNode, size=Size(40, 40))

    assert _perspectiveMatrix(Style(), Frame(0, 0, 40, 40)) is None
    matrix = _perspectiveMatrix(
        Style(perspective=100, perspectiveOrigin="50% 50%"), Frame(0, 0, 40, 40)
    )
    assert matrix is not None

    def rendered(perspective: int | None) -> bytes:
        root.render(
            View(
                style=Style(
                    width=40,
                    height=40,
                    perspective=perspective,
                    perspectiveOrigin="50% 50%",
                ),
                children=[
                    View(
                        style=Style(
                            width=10,
                            height=10,
                            backgroundColor="#FF0000",
                            transform="translateZ(50px)",
                        )
                    )
                ],
            )
        )
        return backend.renderPng(rootNode, 40, 40)

    # The parent's perspective now composes with the child's z translation.
    assert rendered(None) != rendered(100)


def test_writing_mode_rotates_text() -> None:
    from ruo import Root, Text, View
    from ruo.layout import Size

    backend = SkiaBackend()
    rootNode = backend.createInstance("View", {"style": Style(width=60, height=60)})
    root = Root(backend, rootNode, size=Size(60, 60))

    def rendered(writingMode: str) -> bytes:
        root.render(
            View(
                style=Style(width=60, height=60, backgroundColor="#FFFFFF"),
                children=[
                    Text(
                        style=Style(fontSize=16, color="#000000", writingMode=writingMode),
                        children=["hello world"],
                    )
                ],
            )
        )
        return backend.renderPng(rootNode, 60, 60)

    assert rendered("horizontal-tb") != rendered("vertical-rl")


def test_animate_layout_generates_a_flip_transform() -> None:
    import time

    backend = SkiaBackend()
    node = backend.createInstance("View", {"style": Style(width=20, height=20)})
    node.frame = Frame(0, 0, 20, 20)
    backend.animateLayout(node, Frame(5, 5, 10, 10), Frame(0, 0, 20, 20))
    assert "transform" in backend._animations[id(node)]
    backend.advanceAnimations(time.monotonic() + 0.1)
    transform = backend._style(node).transform
    assert isinstance(transform, str)
    assert transform.startswith("translate(")
    backend.advanceAnimations(time.monotonic() + 1.0)
    assert backend._style(node).transform is None


def test_drag_handler_picks_the_topmost_drag_node() -> None:
    from ruo_skia import _dragHandler

    backend = SkiaBackend()
    plain = backend.createInstance("View", {})
    draggable = backend.createInstance("View", {"onDrag": lambda dx, dy: None})
    other = backend.createInstance("View", {})
    assert _dragHandler([plain, draggable, other]) is draggable
    assert _dragHandler([plain, other]) is None


def test_drop_target_picks_the_topmost_drop_node() -> None:
    from ruo_skia import _dropTarget

    backend = SkiaBackend()
    plain = backend.createInstance("View", {})
    droppable = backend.createInstance("View", {"onDrop": lambda event: None})
    hoverable = backend.createInstance("View", {"onDragOver": lambda event: None})
    assert _dropTarget([plain, droppable, hoverable]) is hoverable
    assert _dropTarget([plain, droppable]) is droppable
    assert _dropTarget([plain]) is None


def test_gsk_view_transition_draws_a_texture_overlay() -> None:
    pytest.importorskip("gi")
    import gi

    gi.require_version("Gtk", "4.0")
    from gi.repository import Gtk

    backend = SkiaBackend()
    node = backend.createInstance(
        "View", {"style": Style(width=20, height=20, backgroundColor="#FF0000")}
    )
    node.frame = Frame(0, 0, 20, 20)
    png = backend.renderPng(node, 20, 20)
    backend.startViewTransition(png, None, {"duration": 0.5})

    snapshot = Gtk.Snapshot.new()
    assert backend._drawViewTransitionGsk(snapshot, 20, 20) is True
    assert snapshot.to_node() is not None

    second = Gtk.Snapshot.new()
    assert backend._viewTransition is not None
    backend._viewTransition["start"] -= 1
    assert backend._drawViewTransitionGsk(second, 20, 20) is False


def test_view_transition_navigation_auto_triggers_on_root_replacement() -> None:
    from ruo import Root, View
    from ruo.css import stylesheetFromCss
    from ruo.layout import Size

    backend = SkiaBackend()
    rootNode = backend.createInstance("View", {"style": Style(width=20, height=20)})
    sheet = stylesheetFromCss("@view-transition { navigation: auto; }")
    root = Root(backend, rootNode, size=Size(20, 20), styles=sheet)

    root.render(View(key="home", style=Style(width=20, height=20, backgroundColor="#FF0000")))
    assert backend._viewTransition is None
    root.render(View(key="about", style=Style(width=20, height=20, backgroundColor="#0000FF")))
    assert backend._viewTransition is not None

    backend._viewTransition = None
    root.render(View(key="about", style=Style(width=20, height=20, backgroundColor="#00FF00")))
    assert backend._viewTransition is None


def test_view_transition_navigation_auto_requires_the_at_rule() -> None:
    from ruo import Root, View
    from ruo.layout import Size

    backend = SkiaBackend()
    rootNode = backend.createInstance("View", {"style": Style(width=20, height=20)})
    root = Root(backend, rootNode, size=Size(20, 20))
    root.render(View(key="home", style=Style(width=20, height=20)))
    root.render(View(key="about", style=Style(width=20, height=20)))
    assert backend._viewTransition is None


def test_text_shadow_is_painted_by_skia() -> None:
    from ruo import Root, Text, View
    from ruo.layout import Size

    backend = SkiaBackend()
    rootNode = backend.createInstance("View", {"style": Style(width=80, height=30)})
    root = Root(backend, rootNode, size=Size(80, 30))

    def rendered(shadow: str | None) -> bytes:
        root.render(
            View(
                style=Style(width=80, height=30, backgroundColor="#FFFFFF"),
                children=[
                    Text(
                        style=Style(fontSize=20, color="#000000", textShadow=shadow),
                        children=["Hi"],
                    )
                ],
            )
        )
        return backend.renderPng(rootNode, 80, 30)

    assert rendered(None) != rendered("4px 4px 4px #FF0000")


def test_gsk_per_side_border_styles_build_distinct_nodes() -> None:
    pytest.importorskip("gi")
    import gi

    gi.require_version("Gtk", "4.0")
    gi.require_version("Gsk", "4.0")
    from gi.repository import Gsk, Gtk

    from ruo_skia.gsk import Painter

    class FakeWidget:
        def get_scale_factor(self) -> int:
            return 1

    painter = Painter(FakeWidget())

    def renderedType(style: Style) -> object:
        snapshot = Gtk.Snapshot.new()
        painter._borders(snapshot, style, Frame(0, 0, 40, 40))
        rendered = snapshot.to_node()
        assert rendered is not None
        return rendered.get_node_type()

    solid = renderedType(Style(borderWidth=4, borderColor="#FF0000"))
    dashed = renderedType(Style(borderWidth=4, borderColor="#FF0000", borderTopStyle="dashed"))
    assert solid != dashed
    assert dashed == Gsk.RenderNodeType.CONTAINER_NODE


def test_gsk_border_image_builds_textured_regions(tmp_path: object) -> None:
    from pathlib import Path

    pytest.importorskip("gi")
    import gi

    gi.require_version("Gtk", "4.0")
    gi.require_version("Gsk", "4.0")
    from gi.repository import Gsk, Gtk

    from ruo_skia.gsk import Painter

    class FakeWidget:
        def get_scale_factor(self) -> int:
            return 1

    directory = Path(str(tmp_path))
    png = directory / "frame.png"
    surface = skia.Surface(30, 30)
    canvas = surface.getCanvas()
    canvas.clear(skia.ColorWHITE)
    canvas.drawRect(
        skia.Rect.MakeXYWH(0, 0, 30, 30),
        skia.Paint(Color=skia.ColorRED, Style=skia.Paint.kStroke_Style, StrokeWidth=10),
    )
    data = surface.makeImageSnapshot().encodeToData()
    assert data is not None
    png.write_bytes(bytes(data))

    painter = Painter(FakeWidget())
    snapshot = Gtk.Snapshot.new()
    painter._borders(
        snapshot,
        Style(borderWidth=10, borderImage=f"url({png}) 10 / 10px stretch"),
        Frame(0, 0, 40, 40),
    )
    rendered = snapshot.to_node()
    assert rendered is not None
    assert rendered.get_node_type() == Gsk.RenderNodeType.CONTAINER_NODE

    missing = Gtk.Snapshot.new()
    painter._borders(
        missing,
        Style(borderWidth=10, borderImage="url(/definitely/missing.png) 10"),
        Frame(0, 0, 40, 40),
    )
    assert missing.to_node() is None


def test_bidi_text_reordering() -> None:
    from ruo_skia import _bidiText

    assert _bidiText("abc") == "abc"
    assert _bidiText("אבג") == "גבא"
    assert _bidiText("abc אבג") == "abc גבא"
    assert _bidiText("abc אבג", True) == "גבא abc"
    assert _bidiText("שלום hello", True) == "hello םולש"


def test_cairo_text_decoration_color_and_style() -> None:
    pytest.importorskip("cairo")

    backend = SkiaBackend()

    def rendered(color: str, decoration: str) -> bytes:
        node = backend.createInstance(
            "Text",
            {
                "style": Style(
                    width=80,
                    height=30,
                    fontSize=20,
                    textDecorationLine="underline",
                    textDecorationColor=color,
                    textDecorationStyle=decoration,
                )
            },
        )
        node.frame = Frame(0, 0, 80, 30)
        child = backend.createText("Hi")
        backend.appendChild(node, child)
        pixels, _width, _height = backend.renderPixels(node, 80, 30)
        return bytes(pixels)

    assert rendered("#FF0000", "solid") != rendered("#0000FF", "solid")
    assert rendered("#FF0000", "solid") != rendered("#FF0000", "wavy")
    assert rendered("#FF0000", "dashed") != rendered("#FF0000", "dotted")


def test_project_points_through_a_4x4_matrix() -> None:
    from ruo_skia import (
        _mat4Multiply,
        _mat4Perspective,
        _mat4Translate,
        _projectPoint4,
        _projectQuad,
    )

    identity = (
        1.0, 0.0, 0.0, 0.0,
        0.0, 1.0, 0.0, 0.0,
        0.0, 0.0, 1.0, 0.0,
        0.0, 0.0, 0.0, 1.0,
    )  # fmt: skip
    assert _projectPoint4(identity, 3, 4) == (3, 4)

    perspective = _mat4Multiply(_mat4Perspective(100), _mat4Translate(0, 0, 50))
    assert _projectPoint4(perspective, 0, 0) == pytest.approx((0, 0))
    assert _projectPoint4(perspective, 10, 10) == pytest.approx((20, 20))
    quad = _projectQuad(perspective, [(0, 0), (10, 0), (10, 10), (0, 10)])
    assert quad is not None and len(quad) == 4

    atInfinity = _mat4Multiply(_mat4Perspective(100), _mat4Translate(0, 0, 100))
    assert _projectPoint4(atInfinity, 0, 0) is None


def test_affine_approximation_of_a_projected_quad() -> None:
    from ruo_skia import (
        _affineForQuad,
        _applyPoint,
        _mat4Multiply,
        _mat4Perspective,
        _mat4Translate,
        _projectQuad,
    )

    perspective = _mat4Multiply(_mat4Perspective(100), _mat4Translate(0, 0, 50))
    quad = _projectQuad(perspective, [(0, 0), (10, 0), (10, 10), (0, 10)])
    assert quad is not None
    affine = _affineForQuad(quad, 10, 10)
    assert affine is not None
    assert _applyPoint(affine, 0, 0) == pytest.approx(quad[0])
    assert _applyPoint(affine, 10, 0) == pytest.approx(quad[1])
    assert _applyPoint(affine, 0, 10) == pytest.approx(quad[3])
    assert _affineForQuad(quad, 0, 10) is None
    assert _affineForQuad([(0, 0), (0, 0), (0, 0), (0, 0)], 10, 10) is None


def test_cairo_transform_tuple_keeps_2d_and_projects_3d() -> None:
    from ruo_skia import (
        _applyPoint,
        _cairoTransformTuple,
        _parseTransforms,
        _resolveTransforms,
        _transformMatrix,
        _transformOrigin,
    )

    frame = Frame(10, 20, 100, 50)
    for source in (
        "translate(10px, 5px)",
        "rotate(30deg)",
        "scale(2, 0.5)",
        "skewX(10deg)",
    ):
        style = Style(transform=source)
        projected = _cairoTransformTuple(style, frame)
        assert projected is not None
        transforms = _resolveTransforms(_parseTransforms(source), frame)
        centerX, centerY = _transformOrigin(style.transformOrigin, frame)
        expected = _transformMatrix(transforms, centerX, centerY)
        for point in ((0, 0), (10, 20), (110, 70)):
            assert _applyPoint(projected, *point) == pytest.approx(_applyPoint(expected, *point))

    flat = _cairoTransformTuple(Style(transform="rotateX(0deg)"), frame)
    tilted = _cairoTransformTuple(Style(transform="perspective(100px) rotateX(45deg)"), frame)
    assert tilted is not None
    assert tilted != flat


def test_gsk_applies_a_2d_transform_node() -> None:
    pytest.importorskip("gi")
    import gi

    gi.require_version("Gtk", "4.0")
    gi.require_version("Gsk", "4.0")
    from gi.repository import Gsk, Gtk

    from ruo_skia.gsk import Painter

    class FakeWidget:
        def get_scale_factor(self) -> int:
            return 1

    painter = Painter(FakeWidget())
    node = type(
        "Node",
        (),
        {
            "kind": "View",
            "props": {
                "style": Style(
                    width=40,
                    height=40,
                    backgroundColor="#FF0000",
                    transform="rotate(45deg)",
                )
            },
            "children": [
                type(
                    "Child",
                    (),
                    {
                        "kind": "View",
                        "props": {"style": Style(width=10, height=10, backgroundColor="#00FF00")},
                        "children": [],
                        "frame": Frame(0, 0, 10, 10),
                        "scrollX": 0.0,
                        "scrollY": 0.0,
                        "parent": None,
                    },
                )()
            ],
            "frame": Frame(0, 0, 40, 40),
            "scrollX": 0.0,
            "scrollY": 0.0,
            "parent": None,
        },
    )()
    snapshot = Gtk.Snapshot.new()
    painter.paint(snapshot, node)
    rendered = snapshot.to_node()
    assert rendered is not None

    def nodeTypes(current: Any) -> list[Any]:
        found = [current.get_node_type()]
        for child in current.get_children():
            found.extend(nodeTypes(child))
        return found

    assert Gsk.RenderNodeType.TRANSFORM_NODE in nodeTypes(rendered)


def test_cairo_mask_honours_origin_and_clip() -> None:
    pytest.importorskip("cairo")

    backend = SkiaBackend()

    def rendered(**props: Any) -> bytes:
        node = backend.createInstance(
            "View",
            {
                "style": Style(
                    width=40,
                    height=40,
                    backgroundColor="#FF0000",
                    maskImage="linear-gradient(to right, black, transparent)",
                    **props,
                )
            },
        )
        node.frame = Frame(0, 0, 40, 40)
        pixels, _width, _height = backend.renderPixels(node, 40, 40)
        return bytes(pixels)

    base = rendered()
    assert rendered(maskOrigin="content-box", padding=10) != base
    assert rendered(maskClip="content-box", padding=10) != base


def test_gsk_mask_uses_the_skia_mask_texture() -> None:
    pytest.importorskip("gi")
    import gi

    gi.require_version("Gtk", "4.0")
    gi.require_version("Gsk", "4.0")
    from gi.repository import Gsk, Gtk

    from ruo_skia.gsk import Painter

    class FakeWidget:
        def get_scale_factor(self) -> int:
            return 1

        backend = SkiaBackend()

    painter = Painter(FakeWidget())
    node = type(
        "Node",
        (),
        {
            "kind": "View",
            "props": {
                "style": Style(
                    width=40,
                    height=40,
                    backgroundColor="#FF0000",
                    maskImage="linear-gradient(to right, black, transparent)",
                )
            },
            "children": [],
            "frame": Frame(0, 0, 40, 40),
            "scrollX": 0.0,
            "scrollY": 0.0,
            "parent": None,
        },
    )()
    snapshot = Gtk.Snapshot.new()
    painter.paint(snapshot, node)
    rendered = snapshot.to_node()
    assert rendered is not None
    assert rendered.get_node_type() == Gsk.RenderNodeType.MASK_NODE

    def nodeTypes(current: Any) -> list[Any]:
        found = [current.get_node_type()]
        for child in current.get_children():
            found.extend(nodeTypes(child))
        return found

    assert Gsk.RenderNodeType.TEXTURE_NODE in nodeTypes(rendered)


def test_skia_measure_baseline_matches_font_metrics() -> None:
    backend = SkiaBackend()
    style = Style(fontSize=20)
    ascent, descent = backend.measureBaseline("Hg", style, 100)
    metrics = backend._font(style).getMetrics()
    assert ascent == pytest.approx(-metrics.fAscent)
    assert descent == pytest.approx(metrics.fDescent)
    assert ascent > 0
    assert descent >= 0


def test_font_runs_split_by_unicode_range() -> None:
    from pathlib import Path

    fontDirectory = Path("/usr/share/fonts/truetype/liberation")
    serif = fontDirectory / "LiberationSerif-Regular.ttf"
    sans = fontDirectory / "LiberationSans-Regular.ttf"
    if not serif.is_file() or not sans.is_file():
        return
    backend = SkiaBackend()
    backend.defineFontFace('"Probe"', f"url({serif})", {"unicode-range": "U+0000-007F"})
    backend.defineFontFace('"Probe"', f"url({sans})", {"unicode-range": "U+0080-FFFF"})

    style = Style(fontFamily="Probe")
    runs = backend.fontRuns(style, "AéB\u2603\U0001f600")
    assert [run for run, _index in runs] == ["A", "é", "B", "\u2603", "\U0001f600"]
    assert [index for _run, index in runs] == [0, 1, 0, 1, None]
    assert backend.fontRuns(Style(), "abc") == [("abc", None)]


def test_per_side_border_widths_and_colors_render_differently() -> None:
    from ruo import Root, View
    from ruo.layout import Size

    backend = SkiaBackend()
    rootNode = backend.createInstance("View", {"style": Style(width=40, height=40)})
    root = Root(backend, rootNode, size=Size(40, 40))

    def rendered(**props: Any) -> bytes:
        root.render(
            View(
                style=Style(
                    width=40,
                    height=40,
                    backgroundColor="#FFFFFF",
                    borderColor="#000000",
                    **props,
                )
            )
        )
        return backend.renderPng(rootNode, 40, 40)

    uniform = rendered(borderWidth=2)
    assert rendered(borderWidth=2, borderTopWidth=8) != uniform
    assert rendered(borderWidth=2, borderLeftColor="#FF0000") != uniform
    assert rendered(borderWidth=2, borderRightStyle="dashed") != uniform


def test_cairo_per_side_border_styles_render() -> None:
    pytest.importorskip("cairo")

    backend = SkiaBackend()

    def rendered(**props: Any) -> bytes:
        node = backend.createInstance(
            "View",
            {
                "style": Style(
                    width=20,
                    height=20,
                    backgroundColor="#FFFFFF",
                    borderColor="#000000",
                    borderWidth=2,
                    **props,
                )
            },
        )
        node.frame = Frame(0, 0, 20, 20)
        pixels, _width, _height = backend.renderPixels(node, 20, 20)
        return bytes(pixels)

    solid = rendered()
    assert rendered(borderTopStyle="dashed") != solid
    assert rendered(borderRightStyle="dotted") != solid
    assert rendered(borderBottomStyle="double") != solid


def test_cairo_border_image_is_painted(tmp_path: object) -> None:
    pytest.importorskip("cairo")
    from pathlib import Path

    directory = Path(str(tmp_path))
    png = directory / "border.png"
    surface = skia.Surface(30, 30)
    canvas = surface.getCanvas()
    canvas.clear(skia.ColorWHITE)
    canvas.drawRect(
        skia.Rect.MakeXYWH(0, 0, 30, 30),
        skia.Paint(Color=skia.ColorRED, Style=skia.Paint.kStroke_Style, StrokeWidth=10),
    )
    data = surface.makeImageSnapshot().encodeToData()
    assert data is not None
    png.write_bytes(bytes(data))

    backend = SkiaBackend()

    def rendered(borderImage: str | None) -> bytes:
        node = backend.createInstance(
            "View",
            {
                "style": Style(
                    width=20,
                    height=20,
                    backgroundColor="#FFFFFF",
                    borderWidth=4,
                    borderImage=borderImage,
                )
            },
        )
        node.frame = Frame(0, 0, 20, 20)
        pixels, _width, _height = backend.renderPixels(node, 20, 20)
        return bytes(pixels)

    plain = rendered(None)
    assert rendered(f"url({png}) 10 / 4px stretch") != plain


def test_input_widget_types_render_differently() -> None:
    from ruo import Input, Root, View

    backend = SkiaBackend()
    rootNode = backend.createInstance("View", {"style": Style(width=40, height=40)})
    root = Root(backend, rootNode)
    root.setSize(__import__("ruo").layout.Size(40, 40))

    def rendered(**props: Any) -> bytes:
        root.render(
            View(
                style=Style(width=40, height=40, backgroundColor="#FFFFFF"),
                children=[Input(style=Style(width=20, height=20), **props)],
            )
        )
        return backend.renderPng(rootNode, 40, 40)

    assert rendered(type="checkbox") != rendered(type="checkbox", checked=True)
    assert rendered(type="radio") != rendered(type="radio", checked=True)
    assert rendered(type="range", value="0") != rendered(type="range", value="100")
    assert rendered(type="color", value="#FF0000") != rendered(type="color", value="#0000FF")
    assert rendered(type="file", value="a.txt") != rendered(type="file", value="b.txt")
    assert rendered(type="text") != rendered(type="number")
    assert rendered(type="text") != rendered(type="search")
    assert rendered(type="text") != rendered(type="date")
    assert rendered(type="text") != rendered(type="time")
    assert rendered(type="text") != rendered(type="email")
    assert rendered(type="text") != rendered(type="url")
    assert rendered(type="text") != rendered(type="tel")
    for kind in ("number", "search", "date", "time", "email", "url", "tel"):
        assert rendered(type=kind) != rendered(type="text")


def test_key_events_bubble_to_on_key_down() -> None:
    from ruo_skia import _dispatchKey, _keyName

    received: list[str] = []
    backend = SkiaBackend()
    panel = backend.createInstance("View", {"onKeyDown": lambda key: received.append(key)})
    button = backend.createInstance("Button", {})
    backend.appendChild(panel, button)

    assert _dispatchKey(button, "ArrowDown") is True
    assert received == ["ArrowDown"]
    assert _dispatchKey(backend.createInstance("View", {}), "Enter") is False
    assert _keyName(0xFF54) == "ArrowDown"
    assert _keyName(0xFF0D) == "Enter"


def test_top_layer_is_stacked_last() -> None:
    from ruo_skia import _stacked

    backend = SkiaBackend()
    normal = backend.createInstance("View", {"style": Style(zIndex=999)})
    portal = backend.createInstance("View", {"_topLayer": True, "style": Style(zIndex=0)})
    ordered = _stacked([portal, normal], backend._style)
    assert ordered[-1] is portal


def test_input_control_png_is_reusable_by_other_backends() -> None:
    backend = SkiaBackend()
    style = Style(width=16, height=16, backgroundColor="#7C5CFF")
    frame = Frame(0, 0, 16, 16)
    unchecked = backend.renderInputControlPng(style, frame, "checkbox")
    checked = backend.renderInputControlPng(style, frame, "checkbox", {"checked": True})
    assert unchecked is not None
    assert checked is not None
    assert unchecked != checked
    assert (
        backend.renderInputControlPng(
            style, frame, "range", {"value": "50", "min": "0", "max": "100"}
        )
        is not None
    )


def test_cairo_renders_input_widgets() -> None:
    pytest.importorskip("cairo")

    backend = SkiaBackend()

    def rendered(**props: Any) -> bytes:
        node = backend.createInstance(
            "Input",
            {"style": Style(width=16, height=16, backgroundColor="#7C5CFF"), **props},
        )
        node.frame = Frame(0, 0, 16, 16)
        pixels, _width, _height = backend.renderPixels(node, 16, 16)
        return bytes(pixels)

    assert rendered(type="checkbox") != rendered(type="checkbox", checked=True)
    assert rendered(type="range", value="0") != rendered(type="range", value="100")
    assert rendered(type="color", value="#FF0000") != rendered(type="color", value="#0000FF")
    assert rendered(type="file", value="a.txt") != rendered(type="file", value="b.txt")


def test_gsk_renders_input_widgets_as_textures() -> None:
    pytest.importorskip("gi")
    import gi

    gi.require_version("Gtk", "4.0")
    gi.require_version("Gsk", "4.0")
    from gi.repository import Gsk, Gtk

    from ruo_skia.gsk import Painter

    class FakeWidget:
        def get_scale_factor(self) -> int:
            return 1

        backend = SkiaBackend()

    node = type(
        "Node",
        (),
        {
            "kind": "Input",
            "props": {
                "type": "checkbox",
                "checked": True,
                "style": Style(width=16, height=16, backgroundColor="#7C5CFF"),
            },
            "children": [],
            "frame": Frame(0, 0, 16, 16),
            "scrollX": 0.0,
            "scrollY": 0.0,
            "parent": None,
        },
    )()
    snapshot = Gtk.Snapshot.new()
    Painter(FakeWidget()).paint(snapshot, node)
    rendered = snapshot.to_node()
    assert rendered is not None

    def nodeTypes(current: Any) -> list[Any]:
        found = [current.get_node_type()]
        for child in current.get_children():
            found.extend(nodeTypes(child))
        return found

    assert Gsk.RenderNodeType.TEXTURE_NODE in nodeTypes(rendered)
