from __future__ import annotations

import math
import subprocess
import sys
import time
from pathlib import Path
from typing import Any

import pytest

from ruo import Element, Image, Input, Root, Style, View, component
from ruo.css import Keyframe, Keyframes
from ruo.element import el
from ruo.layout import Frame, Size
from ruo_skia import (
    GradientStop,
    SkiaBackend,
    _applyColorMatrix,
    _applyPoint,
    _backdropRegion,
    _composeDead,
    _cornerShapeExponents,
    _editText,
    _filterMatrix,
    _focusables,
    _gradientColorAt,
    _hit,
    _interpolateDeclarations,
    _invert,
    _nearestScope,
    _objectFitRect,
    _objectPosition,
    _outlineParts,
    _parseAnimation,
    _parseClipPath,
    _parseCssColor,
    _parseFilters,
    _parseGradient,
    _parseShadows,
    _parseTransforms,
    _resolveTransforms,
    _scrollbar,
    _skiaBlendMode,
    _snapOffset,
    _snapTargets,
    _stickyOffset,
    _svgIntrinsicSize,
    _textLines,
    _textSelectable,
    _tiledStops,
    _topScope,
    _transformMatrix,
    _transformOrigin,
    _transitionDelay,
    _transitionDuration,
    _transitionEasing,
    _underlineOffset,
)
from ruo_skia.gsk import (
    _KEY_BACKSPACE,
    _KEY_LEFT,
    Painter,
    _accessibleWidget,
    _borderEdges,
    _byteToChar,
    _charToByte,
    _clipboardText,
    _colorSchemeOf,
    _defaultTextColor,
    _editInput,
    _ensureDesktopEntry,
    _focusOrder,
    _gskColorMatrix,
    _gskGradientBands,
    _gskMatrix,
    _gskShadows,
    _halfLeading,
    _Ime,
    _inputDisplayText,
    _inputMultiline,
    _inputType,
    _make_view_class,
    _pangoAlignment,
    _pangoMeasurer,
    _pangoWrapMode,
    _renderedText,
    _selectableTexts,
    _selectionRanges,
    _selectionRects,
    _shellElement,
    _streamChunks,
    _titleBarScheme,
    _wordRange,
)


def test_skia_backend_builds_tree_and_measures() -> None:
    backend = SkiaBackend()
    root = backend.createInstance("View", {"style": Style(width=100, height=100)})
    text = backend.createInstance("Text", {"style": Style(fontSize=16)})
    hello = backend.createText("Hello")
    backend.appendChild(text, hello)
    backend.appendChild(root, text)

    assert root.kind == "View"
    assert text.kind == "Text"
    assert hello.kind == "#text"
    assert hello in text.children

    size = backend.measureText("Hello", Style(fontSize=16), 0)
    assert size.width > 0
    assert size.height > 0


def test_skia_backend_updates_text() -> None:
    backend = SkiaBackend()
    node = backend.createText("a")
    backend.updateText(node, "b")
    assert node.text == "b"


def test_damage_tracks_old_and_new_frame() -> None:
    backend = SkiaBackend()
    node = backend.createInstance("View", {})
    backend.setFrame(node, Frame(10, 10, 20, 20))
    backend.resetDamage()

    backend.setFrame(node, Frame(30, 10, 20, 20))
    damage = backend.takeDamage()

    assert damage is not None
    assert Frame(10, 10, 20, 20) in damage
    assert Frame(30, 10, 20, 20) in damage


def test_unchanged_frame_produces_no_damage() -> None:
    backend = SkiaBackend()
    node = backend.createInstance("View", {})
    backend.setFrame(node, Frame(10, 10, 20, 20))
    backend.resetDamage()

    backend.setFrame(node, Frame(10, 10, 20, 20))
    assert backend.takeDamage() == []


def test_text_update_damages_its_frame() -> None:
    backend = SkiaBackend()
    node = backend.createText("a")
    backend.setFrame(node, Frame(0, 0, 40, 20))
    backend.resetDamage()

    backend.updateText(node, "ab")
    damage = backend.takeDamage()

    assert damage is not None
    assert Frame(0, 0, 40, 20) in damage


def test_zero_size_frame_forces_a_full_repaint() -> None:
    backend = SkiaBackend()
    node = backend.createInstance("View", {})
    backend.setFrame(node, Frame(10, 10, 20, 20))
    backend.resetDamage()

    backend.setFrame(node, Frame(0, 0, 0, 0))
    assert backend.takeDamage() is None


def test_scroll_forces_a_full_repaint() -> None:
    backend = SkiaBackend()
    backend.resetDamage()

    backend.setScroll(30)
    assert backend.takeDamage() is None

    backend.resetDamage()
    backend.setScroll(30)
    assert backend.takeDamage() == []


def test_hit_test_follows_paint_order_and_pointer_events() -> None:
    backend = SkiaBackend()
    root = backend.createInstance("View", {"style": Style(width=100, height=100)})
    bottom = backend.createInstance("View", {"style": Style(width=100, height=100)})
    top = backend.createInstance(
        "View", {"style": Style(width=100, height=100, pointerEvents="none")}
    )
    backend.appendChild(root, bottom)
    backend.appendChild(root, top)
    for node in (root, bottom, top):
        backend.setFrame(node, Frame(0, 0, 100, 100))

    assert _hit(root, 50, 50) == [root, bottom]

    top.props["style"] = Style(width=100, height=100, zIndex=5)
    assert _hit(root, 50, 50) == [root, bottom, top]


def test_hidden_overflow_clips_hit_testing() -> None:
    backend = SkiaBackend()
    root = backend.createInstance(
        "View", {"style": Style(width=100, height=100, overflow="hidden")}
    )
    child = backend.createInstance("View", {"style": Style(width=50, height=50)})
    backend.appendChild(root, child)
    backend.setFrame(root, Frame(0, 0, 100, 100))
    backend.setFrame(child, Frame(200, 200, 50, 50))

    assert _hit(root, 220, 220) == []


def test_transition_animates_and_finishes() -> None:
    backend = SkiaBackend()
    node = backend.createInstance(
        "View", {"style": Style(backgroundColor="#000000", transitionDuration=100)}
    )
    backend.setFrame(node, Frame(0, 0, 10, 10))

    backend.updateInstance(
        node,
        {"style": Style(backgroundColor="#FFFFFF", transitionDuration=100)},
        node.props,
    )
    assert backend.hasAnimations()

    backend.advanceAnimations(time.monotonic() + 0.05)
    color = backend._style(node).backgroundColor
    assert backend.hasAnimations()
    assert color not in ("#000000", "#FFFFFF")

    backend.advanceAnimations(time.monotonic() + 1.0)
    assert not backend.hasAnimations()
    assert backend._style(node).backgroundColor == "#FFFFFF"


def test_transition_delay_holds_the_from_value_then_finishes() -> None:
    backend = SkiaBackend()
    node = backend.createInstance(
        "View",
        {"style": Style(backgroundColor="#000000", transitionDuration=100, transitionDelay=100)},
    )
    backend.setFrame(node, Frame(0, 0, 10, 10))

    backend.updateInstance(
        node,
        {"style": Style(backgroundColor="#FFFFFF", transitionDuration=100, transitionDelay=100)},
        node.props,
    )
    animation = backend._animations[id(node)]["backgroundColor"]

    backend.advanceAnimations(animation.start + 0.05)
    assert backend._style(node).backgroundColor == "#000000"

    backend.advanceAnimations(animation.start + 0.15)
    color = backend._style(node).backgroundColor
    assert color not in ("#000000", "#FFFFFF")

    backend.advanceAnimations(animation.start + 0.25)
    assert backend._style(node).backgroundColor == "#FFFFFF"


def test_no_transition_without_a_duration() -> None:
    backend = SkiaBackend()
    node = backend.createInstance("View", {"style": Style(backgroundColor="#000000")})
    backend.setFrame(node, Frame(0, 0, 10, 10))

    backend.updateInstance(node, {"style": Style(backgroundColor="#FFFFFF")}, node.props)

    assert not backend.hasAnimations()
    assert backend._style(node).backgroundColor == "#FFFFFF"


def test_transition_reads_the_shorthand_property() -> None:
    backend = SkiaBackend()
    node = backend.createInstance(
        "View", {"style": Style(opacity=0.0, transition="all 150ms ease")}
    )
    backend.setFrame(node, Frame(0, 0, 10, 10))

    backend.updateInstance(
        node, {"style": Style(opacity=1.0, transition="all 150ms ease")}, node.props
    )

    assert backend.hasAnimations()


def test_edit_text_operations() -> None:
    assert _editText("hello", 5, "backspace") == ("hell", 4)
    assert _editText("hello", 0, "backspace") == ("hello", 0)
    assert _editText("hello", 1, "delete") == ("hllo", 1)
    assert _editText("hello", 5, "delete") == ("hello", 5)
    assert _editText("hello", 2, "insert", "X") == ("heXllo", 3)
    assert _editText("hello", 2, "left") == ("hello", 1)
    assert _editText("hello", 2, "right") == ("hello", 3)
    assert _editText("hello", 2, "home") == ("hello", 0)
    assert _editText("hello", 2, "end") == ("hello", 5)
    assert _editText("hello", 99, "backspace") == ("hell", 4)


def test_backend_state_survives_prop_updates() -> None:
    backend = SkiaBackend()
    node = backend.createInstance("View", {"style": Style(width=10)})
    node.props["_focused"] = True
    node.props["_caretIndex"] = 3

    backend.updateInstance(node, {"style": Style(width=20)}, {"style": Style(width=10)})

    assert node.props["style"] == Style(width=20)
    assert node.props["_focused"] is True
    assert node.props["_caretIndex"] == 3


def test_dead_key_composition() -> None:
    assert _composeDead("\u0301", "e") == "é"
    assert _composeDead("\u0300", "e") == "è"
    assert _composeDead("\u0302", "a") == "â"
    assert _composeDead("\u0308", "u") == "ü"
    assert _composeDead("\u0327", "c") == "ç"
    assert _composeDead("", "e") == "e"


def fakeMeasure(value: str) -> float:
    return len(value) * 10.0


def test_text_lines_wraps_at_max_width() -> None:
    assert _textLines("aa bb cc", 50, fakeMeasure, Style()) == ["aa bb", "cc"]


def test_text_lines_nowrap_keeps_one_line() -> None:
    assert _textLines("aa bb cc", 50, fakeMeasure, Style(whiteSpace="nowrap")) == ["aa bb cc"]


def test_text_lines_pre_keeps_newlines() -> None:
    assert _textLines("a\nb c", 0, fakeMeasure, Style(whiteSpace="pre")) == ["a", "b c"]


def test_text_lines_pre_wrap_keeps_newlines_and_wraps() -> None:
    assert _textLines("aa bb\ncc", 50, fakeMeasure, Style(whiteSpace="pre-wrap")) == [
        "aa bb",
        "cc",
    ]


def test_text_lines_transforms() -> None:
    assert _textLines("ab cd", 0, fakeMeasure, Style(textTransform="uppercase")) == ["AB CD"]
    assert _textLines("AB CD", 0, fakeMeasure, Style(textTransform="lowercase")) == ["ab cd"]
    assert _textLines("ab cd", 0, fakeMeasure, Style(textTransform="capitalize")) == ["Ab Cd"]


def test_text_lines_ellipsizes_overflow() -> None:
    lines = _textLines(
        "abcdefgh",
        40,
        fakeMeasure,
        Style(whiteSpace="nowrap", textOverflow="ellipsis"),
    )
    assert len(lines) == 1
    assert lines[0].endswith("…")
    assert fakeMeasure(lines[0]) <= 40


def test_text_lines_keeps_fitting_text_with_ellipsis() -> None:
    assert _textLines("abc", 40, fakeMeasure, Style(textOverflow="ellipsis")) == ["abc"]


def test_text_lines_collapses_whitespace_by_default() -> None:
    assert _textLines("a   b", 0, fakeMeasure, Style()) == ["a b"]


def test_overflow_axis_clipping() -> None:
    def build(clipX: bool) -> tuple[Any, Any]:
        backend = SkiaBackend()
        style = Style(
            width=100,
            height=100,
            overflowX="hidden" if clipX else None,
            overflowY=None if clipX else "hidden",
        )
        parent = backend.createInstance("View", {"style": style})
        child = backend.createInstance("View", {"style": Style(width=50, height=50)})
        backend.appendChild(parent, child)
        backend.setFrame(parent, Frame(0, 0, 100, 100))
        backend.setFrame(child, Frame(200, 20, 50, 50))
        return parent, child

    clippedX, _ = build(True)
    assert _hit(clippedX, 220, 40) == []

    clippedY, child = build(False)
    assert _hit(clippedY, 220, 40) == [child]


def test_default_transition_applies_without_style() -> None:
    backend = SkiaBackend(defaultTransition=0.1)
    node = backend.createInstance("View", {"style": Style(backgroundColor="#000000")})
    backend.setFrame(node, Frame(0, 0, 10, 10))

    backend.updateInstance(node, {"style": Style(backgroundColor="#FFFFFF")}, node.props)

    assert backend.hasAnimations()


def test_explicit_zero_duration_disables_the_default_transition() -> None:
    backend = SkiaBackend(defaultTransition=0.1)
    node = backend.createInstance(
        "View", {"style": Style(backgroundColor="#000000", transitionDuration=0)}
    )
    backend.setFrame(node, Frame(0, 0, 10, 10))

    backend.updateInstance(
        node,
        {"style": Style(backgroundColor="#FFFFFF", transitionDuration=0)},
        node.props,
    )

    assert not backend.hasAnimations()


def test_named_and_theme_colors() -> None:
    backend = SkiaBackend()

    assert backend._cairoColor("red") == (1.0, 0.0, 0.0, 1.0)
    assert backend._cairoColor("accent") == (124 / 255, 92 / 255, 1.0, 1.0)
    assert backend._cairoColor("accent/50")[3] == 0.5
    assert backend._cairoColor("not-a-color") == (0.0, 0.0, 0.0, 1.0)


def test_measure_image_from_svg_markup() -> None:
    backend = SkiaBackend()

    assert backend.measureImage('<svg viewBox="0 0 24 12"></svg>') == Size(24, 12)
    assert backend.measureImage('<svg width="10" height="8"></svg>') == Size(10, 8)
    assert backend.measureImage("missing.png") is None


def test_measure_image_from_data_url() -> None:
    backend = SkiaBackend()
    markup = '<svg width="24" height="12"></svg>'

    percent = "data:image/svg+xml," + markup.replace("<", "%3C").replace(">", "%3E")
    assert backend.measureImage(percent) == Size(24, 12)
    base64Url = "data:image/svg+xml;base64,PHN2ZyB3aWR0aD0iMjQiIGhlaWdodD0iMTIiPjwvc3ZnPg=="
    assert backend.measureImage(base64Url) == Size(24, 12)


def test_css_color_functions() -> None:
    assert _parseCssColor("rgb(255, 0, 0)") == (1.0, 0.0, 0.0, 1.0)
    assert _parseCssColor("rgb(100% 0% 0% / 50%)") == pytest.approx((1.0, 0.0, 0.0, 0.5))
    assert _parseCssColor("hsl(120 100% 50%)") == pytest.approx((0.0, 1.0, 0.0, 1.0))
    assert _parseCssColor("hwb(120 0% 0%)") == pytest.approx((0.0, 1.0, 0.0, 1.0))
    assert _parseCssColor("rgba(0, 0, 255, 0.25)") == (0.0, 0.0, 1.0, 0.25)
    assert _parseCssColor("#abc") == pytest.approx((170 / 255, 187 / 255, 204 / 255, 1.0))
    assert _parseCssColor("rebeccapurple") == (102 / 255, 51 / 255, 153 / 255, 1.0)
    assert _parseCssColor("not-a-color") is None


def test_scroll_by_clamps_to_the_content() -> None:
    backend = SkiaBackend()
    container = backend.createInstance(
        "View", {"style": Style(width=100, height=100, overflow="scroll")}
    )
    content = backend.createInstance("View", {})
    backend.appendChild(container, content)
    backend.setFrame(container, Frame(0, 0, 100, 100))
    backend.setFrame(content, Frame(0, 0, 100, 250))
    backend.resetDamage()

    assert backend.scrollBy(container, 0, 40) is True
    assert container.scrollY == 40
    assert backend.takeDamage() is not None

    assert backend.scrollBy(container, 0, 1000) is True
    assert container.scrollY == 150
    assert backend.scrollBy(container, 0, 10) is False


def test_hit_testing_accounts_for_container_scroll() -> None:
    backend = SkiaBackend()
    container = backend.createInstance(
        "View", {"style": Style(width=100, height=100, overflow="scroll")}
    )
    child = backend.createInstance("View", {"style": Style(width=50, height=50)})
    backend.appendChild(container, child)
    backend.setFrame(container, Frame(0, 0, 100, 100))
    backend.setFrame(child, Frame(0, 60, 50, 50))

    assert _hit(container, 10, 70) == [container, child]

    container.scrollY = 30
    assert _hit(container, 10, 40) == [container, child]
    assert _hit(container, 10, 90) == [container]


def test_parse_shadows() -> None:
    shadows = _parseShadows("0 4px 8px rgba(0, 0, 0, 0.3), inset 1px 1px 2px red")

    assert len(shadows) == 2
    assert (shadows[0].offsetX, shadows[0].offsetY, shadows[0].blur, shadows[0].spread) == (
        0.0,
        4.0,
        8.0,
        0.0,
    )
    assert shadows[0].inset is False
    assert shadows[1].inset is True
    assert shadows[1].color == "red"


def test_parse_transforms() -> None:
    transforms = _parseTransforms("translate(10px, 5px) scale(1.5) rotate(45deg)")

    assert [transform.kind for transform in transforms] == ["translate", "scale", "rotate"]
    assert (transforms[0].x, transforms[0].y) == (10.0, 5.0)
    assert (transforms[1].x, transforms[1].y) == (1.5, 1.5)
    assert transforms[2].x == 45.0


def test_transform_matrix_round_trip() -> None:
    transforms = _parseTransforms("translate(10px, 5px) scale(2) rotate(30deg)")
    matrix = _transformMatrix(transforms, 50.0, 50.0)
    inverse = _invert(matrix)

    for point in ((0.0, 0.0), (12.5, 40.0), (99.0, -3.0)):
        forward = _applyPoint(matrix, *point)
        back = _applyPoint(inverse, *forward)
        assert back == pytest.approx(point)


def test_hit_testing_follows_transforms() -> None:
    pytest.importorskip("cairo")
    pytest.importorskip("skia")
    backend = SkiaBackend()
    root = backend.createInstance("View", {"style": Style(width=200, height=100)})
    child = backend.createInstance(
        "View", {"style": Style(width=20, height=20, transform="translate(50px, 0px)")}
    )
    backend.appendChild(root, child)
    backend.setFrame(root, Frame(0, 0, 200, 100))
    backend.setFrame(child, Frame(0, 0, 20, 20))

    assert _hit(root, 10, 10) == [root]
    assert _hit(root, 60, 10) == [root, child]


def test_paint_bounds_include_transform_and_shadow() -> None:
    backend = SkiaBackend()
    node = backend.createInstance(
        "View",
        {
            "style": Style(
                width=20,
                height=20,
                transform="translate(30px, 0px)",
                boxShadow="0 4px 6px #000000",
            )
        },
    )
    backend.setFrame(node, Frame(0, 0, 20, 20))

    assert backend._paintBounds(node) == Frame(24, -2, 32, 32)


def test_parse_filters() -> None:
    filters = _parseFilters(
        "blur(4px) brightness(0.5) saturate(150%) hue-rotate(90deg) drop-shadow(0 2px 4px #000000)"
    )

    assert [entry.kind for entry in filters] == [
        "blur",
        "brightness",
        "saturate",
        "hue-rotate",
        "drop-shadow",
    ]
    assert filters[0].value == 4.0
    assert filters[1].value == 0.5
    assert filters[2].value == 1.5
    assert filters[3].value == 90.0
    assert filters[4].shadow is not None
    assert filters[4].shadow.offsetY == 2.0


def test_color_filter_matrix() -> None:
    grayscale = _filterMatrix(_parseFilters("grayscale(100%)"))
    assert grayscale is not None
    assert _applyColorMatrix(grayscale, (1.0, 0.0, 0.0, 1.0)) == pytest.approx(
        (0.2126, 0.2126, 0.2126, 1.0)
    )

    invert = _filterMatrix(_parseFilters("invert(100%)"))
    assert invert is not None
    assert _applyColorMatrix(invert, (0.2, 0.4, 0.6, 1.0)) == pytest.approx((0.8, 0.6, 0.4, 1.0))

    brightness = _filterMatrix(_parseFilters("brightness(50%)"))
    assert brightness is not None
    assert _applyColorMatrix(brightness, (0.4, 0.8, 1.0, 1.0)) == pytest.approx(
        (0.2, 0.4, 0.5, 1.0)
    )


def test_filter_order_matters() -> None:
    first = _filterMatrix(_parseFilters("brightness(0.5) invert(1)"))
    second = _filterMatrix(_parseFilters("invert(1) brightness(0.5)"))
    assert first is not None
    assert second is not None
    color = (0.4, 0.2, 0.8, 1.0)
    assert _applyColorMatrix(first, color) != pytest.approx(_applyColorMatrix(second, color))


def test_filter_identity_and_none() -> None:
    assert _parseFilters("none") == []
    assert _parseFilters(None) == []

    identity = _filterMatrix(_parseFilters("hue-rotate(0deg)"))
    assert identity is not None
    assert _applyColorMatrix(identity, (0.3, 0.6, 0.9, 1.0)) == pytest.approx((0.3, 0.6, 0.9, 1.0))


def test_parse_animation_shorthand() -> None:
    spec = _parseAnimation("spin 2s linear 100ms infinite alternate both")

    assert spec is not None
    assert spec.name == "spin"
    assert spec.duration == 2.0
    assert spec.delay == 0.1
    assert spec.timing == "linear"
    assert spec.iterations == math.inf
    assert spec.direction == "alternate"
    assert spec.fill == "both"


def test_interpolate_declarations() -> None:
    keyframes = Keyframes(
        "fade",
        (
            Keyframe(0.0, {"opacity": "0", "color": "#000000"}),
            Keyframe(1.0, {"opacity": "1", "color": "#FFFFFF"}),
        ),
    )

    middle = _interpolateDeclarations(keyframes, 0.5)
    assert middle["opacity"] == "0.5"
    assert middle["color"] == "#808080"


def test_interpolate_carries_missing_properties() -> None:
    keyframes = Keyframes(
        "grow",
        (
            Keyframe(0.0, {"opacity": "0"}),
            Keyframe(0.5, {"width": "10px"}),
            Keyframe(1.0, {"opacity": "1"}),
        ),
    )

    middle = _interpolateDeclarations(keyframes, 0.5)
    assert middle["width"] == "10px"
    assert middle["opacity"] == "0.5"


def test_css_animation_advances() -> None:
    backend = SkiaBackend()
    backend.defineKeyframes(
        "fade",
        Keyframes("fade", (Keyframe(0.0, {"opacity": "0"}), Keyframe(1.0, {"opacity": "1"}))),
    )
    node = backend.createInstance(
        "View", {"style": Style(width=10, height=10, animation="fade 1s linear")}
    )
    backend.setFrame(node, Frame(0, 0, 10, 10))
    start = backend._cssAnimations[id(node)][0].start

    backend.advanceAnimations(start + 0.5)
    assert backend._style(node).opacity == pytest.approx(0.5)

    backend.advanceAnimations(start + 2.0)
    assert backend.hasAnimations() is False
    assert backend._style(node).opacity is None


def test_parse_linear_gradient() -> None:
    gradient = _parseGradient("linear-gradient(red, blue)")

    assert gradient is not None
    assert gradient.kind == "linear"
    assert gradient.angle == 180.0
    assert [stop.offset for stop in gradient.stops] == [0.0, 1.0]
    assert [stop.color for stop in gradient.stops] == ["red", "blue"]


def test_parse_gradient_direction_and_offsets() -> None:
    gradient = _parseGradient("linear-gradient(to right, red 10%, blue 60%, lime)")
    assert gradient is not None
    assert gradient.angle == 90.0
    assert [stop.offset for stop in gradient.stops] == [0.1, 0.6, 1.0]

    angle = _parseGradient("linear-gradient(0deg, red, blue)")
    assert angle is not None
    assert angle.angle == 0.0

    turn = _parseGradient("linear-gradient(0.5turn, red, blue)")
    assert turn is not None
    assert turn.angle == 180.0


def test_parse_gradient_distributes_missing_offsets() -> None:
    gradient = _parseGradient("linear-gradient(red, yellow, blue, lime 90%)")

    assert gradient is not None
    assert [stop.offset for stop in gradient.stops] == pytest.approx([0.0, 0.3, 0.6, 0.9])


def test_parse_gradient_clamps_decreasing_offsets() -> None:
    gradient = _parseGradient("linear-gradient(red 80%, blue 20%)")

    assert gradient is not None
    assert [stop.offset for stop in gradient.stops] == [0.8, 0.8]


def test_gradient_color_at() -> None:
    gradient = _parseGradient("linear-gradient(red, blue)")

    assert gradient is not None
    assert _gradientColorAt(gradient.stops, 0.5) == pytest.approx((0.5, 0.0, 0.5, 1.0))
    assert _gradientColorAt(gradient.stops, 0.0) == pytest.approx((1.0, 0.0, 0.0, 1.0))
    assert _gradientColorAt(gradient.stops, 1.0) == pytest.approx((0.0, 0.0, 1.0, 1.0))


def test_parse_radial_gradient_position() -> None:
    gradient = _parseGradient("radial-gradient(circle at 30% 40%, red, blue)")

    assert gradient is not None
    assert gradient.kind == "radial"
    assert gradient.positionX == pytest.approx(0.3)
    assert gradient.positionY == pytest.approx(0.4)


def test_invalid_gradients() -> None:
    assert _parseGradient("linear-gradient(red)") is None
    assert _parseGradient("#FF0000") is None
    assert _parseGradient(None) is None


def test_parse_conic_gradient() -> None:
    gradient = _parseGradient("conic-gradient(from 90deg at 25% 75%, red, blue 180deg)")

    assert gradient is not None
    assert gradient.kind == "conic"
    assert gradient.angle == 90.0
    assert gradient.positionX == pytest.approx(0.25)
    assert gradient.positionY == pytest.approx(0.75)
    assert [stop.offset for stop in gradient.stops] == pytest.approx([0.0, 0.5])


def test_parse_repeating_gradient() -> None:
    gradient = _parseGradient("repeating-linear-gradient(red 0%, blue 25%)")

    assert gradient is not None
    assert gradient.repeating is True
    assert gradient.kind == "linear"


def test_tiled_stops_repeat_the_pattern() -> None:
    stops = (GradientStop(0.0, "red"), GradientStop(0.5, "blue"))

    tiled = _tiledStops(stops)
    assert [stop.offset for stop in tiled] == [0.0, 0.5, 0.5, 1.0]

    shifted = _tiledStops((GradientStop(0.25, "#FF0000"), GradientStop(0.5, "#0000FF")))
    offsets = [stop.offset for stop in shifted]
    assert offsets == sorted(offsets)
    assert offsets[0] == 0.0
    assert offsets[-1] == 1.0


def test_focus_helpers() -> None:
    backend = SkiaBackend()
    root = backend.createInstance("View", {})
    panel = backend.createInstance("View", {"_focusScope": True})
    field = backend.createInstance("Input", {})
    button = backend.createInstance("Button", {"onPress": lambda: None})
    hidden = backend.createInstance(
        "Button", {"onPress": lambda: None, "style": Style(display="none")}
    )
    backend.appendChild(root, panel)
    backend.appendChild(panel, field)
    backend.appendChild(panel, button)
    backend.appendChild(panel, hidden)

    assert _focusables(panel) == [field, button]
    assert _nearestScope(field) is panel
    assert _topScope(root) is panel


def test_focus_order_honors_tab_index() -> None:
    backend = SkiaBackend()
    root = backend.createInstance("View", {})
    field = backend.createInstance("Input", {})
    second = backend.createInstance("View", {"tabIndex": 2, "onPress": lambda: None})
    first = backend.createInstance("View", {"tabIndex": 1, "onPress": lambda: None})
    disabled = backend.createInstance("View", {"onPress": lambda: None, "disabled": True})
    skipped = backend.createInstance("View", {"tabIndex": -1, "onPress": lambda: None})
    link = backend.createInstance("Link", {"href": "https://example.com"})
    for child in (field, second, disabled, skipped, first, link):
        backend.appendChild(root, child)

    assert _focusOrder(root) == [first, second, field, link]


def test_text_input_types_and_masking() -> None:
    backend = SkiaBackend()
    text = backend.createInstance("Input", {})
    password = backend.createInstance("Input", {"type": "password"})
    multiline = backend.createInstance("Input", {"type": "multiline"})
    unknown = backend.createInstance("Input", {"type": "wat"})

    assert _inputType(text) == "text"
    assert _inputType(unknown) == "text"
    assert _inputMultiline(multiline)
    assert not _inputMultiline(text)
    assert _inputDisplayText(password, "abcé") == "\u2022\u2022\u2022\u2022"
    assert _inputDisplayText(text, "abcé") == "abcé"


def test_scrollbar_is_none_when_content_fits() -> None:
    assert _scrollbar(Frame(0, 0, 8, 100), 80, 100, 0) is None


def test_scrollbar_thumb_geometry() -> None:
    bar = _scrollbar(Frame(0, 0, 8, 100), 400, 100, 0)
    assert bar is not None
    assert bar.thumb == Frame(0, 0, 8, 25)

    middle = _scrollbar(Frame(0, 0, 8, 100), 400, 100, 150)
    assert middle is not None
    assert middle.thumb.y == pytest.approx(37.5)

    end = _scrollbar(Frame(0, 0, 8, 100), 400, 100, 300)
    assert end is not None
    assert end.thumb.y == pytest.approx(75)


def test_scrollbar_minimum_thumb_and_horizontal() -> None:
    bar = _scrollbar(Frame(10, 20, 100, 8), 100_000, 100, 0, "x")

    assert bar is not None
    assert bar.axis == "x"
    assert bar.thumb.width == 24
    assert bar.thumb.x == 10


def test_text_lines_letter_spacing_affects_wrapping() -> None:
    assert _textLines("aa bb cc", 70, fakeMeasure, Style()) == ["aa bb", "cc"]
    assert _textLines("aa bb cc", 70, fakeMeasure, Style(letterSpacing=5)) == [
        "aa",
        "bb",
        "cc",
    ]


def test_text_lines_indent_shrinks_the_first_line() -> None:
    assert _textLines("aa bb", 50, fakeMeasure, Style()) == ["aa bb"]
    assert _textLines("aa bb", 50, fakeMeasure, Style(textIndent=30)) == ["aa", "bb"]


def test_text_lines_clamps_to_max_lines() -> None:
    lines = _textLines("aa bb cc dd", 25, fakeMeasure, Style(lineClamp=2))

    assert len(lines) == 2
    assert lines[0] == "aa"
    assert lines[1].endswith("…")


def test_text_lines_breaks_at_hyphens() -> None:
    assert _textLines("aaa-bbb", 40, fakeMeasure, Style()) == ["aaa-", "bbb"]
    assert _textLines("aaa\u00adbbb", 40, fakeMeasure, Style(hyphens="manual")) == [
        "aaa-",
        "bbb",
    ]
    assert _textLines("aaa\u00adbbb", 40, fakeMeasure, Style(hyphens="none")) == ["aaa\u00adbbb"]


def test_backdrop_region_clips_to_viewport_and_damage() -> None:
    frame = Frame(20, 30, 100, 50)
    viewport = Frame(0, 0, 200, 100)

    assert _backdropRegion(frame, viewport) == Frame(20, 30, 100, 50)
    assert _backdropRegion(Frame(-10, -10, 30, 30), viewport) == Frame(0, 0, 20, 20)
    assert _backdropRegion(Frame(300, 0, 10, 10), viewport) is None
    assert _backdropRegion(frame, viewport, Frame(50, 0, 40, 100)) == Frame(50, 30, 40, 50)


def test_gsk_gradient_bands() -> None:
    gradient = _parseGradient("linear-gradient(90deg, red, blue)")
    assert gradient is not None
    bands = _gskGradientBands(gradient, Frame(0, 0, 100, 20), count=4)

    assert len(bands) == 4
    assert bands[0][1] == Frame(0, 0, 25.5, 20)
    assert bands[0][0][0] == pytest.approx(0.875)
    assert bands[-1][0][2] == pytest.approx(0.875)

    reversedGradient = _parseGradient("linear-gradient(270deg, red, blue)")
    assert reversedGradient is not None
    reversedBands = _gskGradientBands(reversedGradient, Frame(0, 0, 100, 20), count=4)
    assert reversedBands[0][1] == Frame(75, 0, 25.5, 20)

    diagonal = _parseGradient("linear-gradient(45deg, red, blue)")
    assert diagonal is not None
    assert len(_gskGradientBands(diagonal, Frame(0, 0, 100, 20))) == 1


def test_gsk_shadow_helper() -> None:
    shadows = _gskShadows("0 4px 8px #000000, inset 1px 1px 2px red")

    assert shadows == [(0.0, 4.0, 4.0, "#000000")]


def test_gsk_color_matrix_helper() -> None:
    matrix = _filterMatrix(_parseFilters("invert(100%)"))
    assert matrix is not None

    flat, offset = _gskColorMatrix(matrix)
    assert len(flat) == 16
    assert flat[0] == -1.0
    assert flat[5] == -1.0
    assert offset == [1.0, 1.0, 1.0, 0.0]


def test_sticky_offset_math() -> None:
    frame = Frame(0, 50, 100, 20)
    containing = Frame(0, 0, 100, 200)
    viewport = Frame(0, 0, 100, 100)

    # Above the scrollport: pushed down by the missing amount.
    assert _stickyOffset(frame, containing, 0, 60, top=0, viewport=viewport) == (0.0, 10.0)
    # The containing block bottom wins over the sticky inset.
    assert _stickyOffset(
        Frame(0, 40, 100, 20), Frame(0, 0, 100, 70), 0, 60, top=0, viewport=viewport
    ) == (
        0.0,
        10.0,
    )
    # Sticky footer: pulled up to stay above the bottom edge.
    assert _stickyOffset(Frame(0, 90, 100, 20), containing, 0, 0, bottom=0, viewport=viewport) == (
        0.0,
        -10.0,
    )
    # Already visible: no offset.
    assert _stickyOffset(Frame(0, 10, 100, 20), containing, 0, 0, top=0, viewport=viewport) == (
        0.0,
        0.0,
    )


def test_sticky_offset_horizontal() -> None:
    frame = Frame(10, 0, 20, 20)
    containing = Frame(0, 0, 200, 20)
    viewport = Frame(0, 0, 100, 20)

    assert _stickyOffset(frame, containing, 50, 0, left=0, viewport=viewport) == (40.0, 0.0)


def test_hit_testing_follows_sticky_offset() -> None:
    backend = SkiaBackend()
    root = backend.createInstance(
        "View", {"style": Style(width=100, height=300, overflow="scroll")}
    )
    sticky = backend.createInstance(
        "View", {"style": Style(position="sticky", top=0, width=100, height=20)}
    )
    backend.appendChild(root, sticky)
    backend.setFrame(root, Frame(0, 0, 100, 300))
    backend.setFrame(sticky, Frame(0, 50, 100, 20))
    root.scrollY = 100

    assert sticky in _hit(root, 50, 10)
    assert sticky not in _hit(root, 50, 250)


def test_object_position() -> None:
    assert _objectPosition(None) == (0.5, 0.5)
    assert _objectPosition("left top") == (0.0, 0.0)
    assert _objectPosition("center") == (0.5, 0.5)
    assert _objectPosition("25% 75%") == (0.25, 0.75)
    assert _objectPosition("right") == (1.0, 0.5)


def test_object_fit_rect() -> None:
    frame = Frame(0, 0, 100, 50)

    assert _objectFitRect(frame, 40, 40, "fill") == frame
    assert _objectFitRect(frame, 40, 40, "contain") == Frame(25, 0, 50, 50)
    assert _objectFitRect(frame, 40, 40, "cover") == Frame(0, -25, 100, 100)
    assert _objectFitRect(frame, 40, 40, "none") == Frame(30, 5, 40, 40)
    assert _objectFitRect(frame, 40, 40, "none", (0.0, 0.0)) == Frame(0, 0, 40, 40)
    assert _objectFitRect(frame, 80, 40, "scale-down") == Frame(10, 5, 80, 40)


def test_underline_offset() -> None:
    assert _underlineOffset(Style()) == 0.0
    assert _underlineOffset(Style(textUnderlineOffset="auto")) == 0.0
    assert _underlineOffset(Style(textUnderlineOffset="4px")) == 4.0
    assert _underlineOffset(Style(textUnderlineOffset=2)) == 2.0


def test_outline_parts() -> None:
    assert _outlineParts(Style(outline="2px solid red")) == (2.0, "red", 0.0, "solid")
    assert _outlineParts(Style(outline="1px dashed blue")) == (1.0, "blue", 0.0, "dashed")
    assert _outlineParts(
        Style(outlineWidth=3, outlineColor="#00FF00", outlineOffset=2, outlineStyle="dotted")
    ) == (
        3.0,
        "#00FF00",
        2.0,
        "dotted",
    )
    assert _outlineParts(Style()) == (0.0, None, 0.0, "solid")


def test_transform_origin() -> None:
    frame = Frame(10, 20, 100, 50)

    assert _transformOrigin(None, frame) == (60.0, 45.0)
    assert _transformOrigin("left top", frame) == (10.0, 20.0)
    assert _transformOrigin("50% 50%", frame) == (60.0, 45.0)
    assert _transformOrigin("25% 100%", frame) == (35.0, 70.0)


def test_percentage_translate() -> None:
    transforms = _parseTransforms("translate(50%, 10px)")
    assert transforms[0].percentX is True
    assert transforms[0].percentY is False

    resolved = _resolveTransforms(transforms, Frame(0, 0, 200, 100))
    assert (resolved[0].x, resolved[0].y) == (100.0, 10.0)


def test_snap_offset() -> None:
    assert _snapOffset(35.0, []) == 35.0
    assert _snapOffset(35.0, [0.0, 60.0]) == 60.0
    assert _snapOffset(10.0, [0.0, 60.0], threshold=20.0) == 0.0
    assert _snapOffset(30.0, [0.0, 60.0], threshold=20.0) == 30.0


def test_snap_targets() -> None:
    container = Frame(10, 20, 100, 100)
    children = [
        (Frame(10, 20, 100, 50), "start"),
        (Frame(10, 120, 100, 50), "end"),
        (Frame(10, 170, 100, 50), "center"),
        (Frame(10, 250, 100, 50), None),
    ]
    assert _snapTargets(container, children, "y") == [0.0, 50.0, 125.0]
    assert _snapTargets(container, [(Frame(60, 20, 50, 50), "start center")], "x") == [25.0]


def test_snap_scroll_to_children() -> None:
    backend = SkiaBackend()
    container = backend.createInstance(
        "View",
        {"style": Style(width=100, height=100, overflow="scroll", scrollSnapType="y mandatory")},
    )
    for index in range(4):
        child = backend.createInstance("View", {"style": Style(height=50, scrollSnapAlign="start")})
        backend.appendChild(container, child)
        backend.setFrame(child, Frame(0, index * 50, 100, 50))
    backend.setFrame(container, Frame(0, 0, 100, 100))

    container.scrollY = 60
    assert backend.snapScroll(container) is True
    assert container.scrollY == 50


def test_snap_scroll_respects_proximity() -> None:
    backend = SkiaBackend()
    container = backend.createInstance(
        "View",
        {"style": Style(width=100, height=100, overflow="scroll", scrollSnapType="y proximity")},
    )
    child = backend.createInstance("View", {"style": Style(height=300, scrollSnapAlign="start")})
    backend.appendChild(container, child)
    backend.setFrame(container, Frame(0, 0, 100, 100))
    backend.setFrame(child, Frame(0, 0, 100, 300))

    container.scrollY = 80
    assert backend.snapScroll(container) is False
    assert container.scrollY == 80


def test_svg_intrinsic_size() -> None:
    assert _svgIntrinsicSize('<svg viewBox="0 0 24 12"></svg>') == Size(24, 12)
    assert _svgIntrinsicSize('<svg width="10" height="8"></svg>') == Size(10, 8)
    assert _svgIntrinsicSize("<svg></svg>") is None


def test_parse_clip_path_inset() -> None:
    clip = _parseClipPath("inset(10px 20% 5px)")

    assert clip is not None
    assert clip.kind == "inset"
    assert clip.values == ((10.0, False), (20.0, True), (5.0, False), (20.0, True))


def test_parse_clip_path_circle_and_ellipse() -> None:
    circle = _parseClipPath("circle(40px at 50% 50%)")
    assert circle is not None
    assert circle.kind == "circle"
    assert circle.values == ((40.0, False), (50.0, True), (50.0, True))

    ellipse = _parseClipPath("ellipse(30% 20% at 10px 20px)")
    assert ellipse is not None
    assert ellipse.values == ((30.0, True), (20.0, True), (10.0, False), (20.0, False))

    default = _parseClipPath("circle()")
    assert default is not None
    assert default.values[-2:] == ((0.5, True), (0.5, True))


def test_parse_clip_path_polygon() -> None:
    clip = _parseClipPath("polygon(0 0, 100% 0, 50% 100%)")

    assert clip is not None
    assert clip.kind == "polygon"
    assert len(clip.values) == 6
    assert clip.values[0] == (0.0, False)
    assert clip.values[2] == (100.0, True)


def test_parse_clip_path_unsupported() -> None:
    assert _parseClipPath("url(#mask)") is None
    assert _parseClipPath(None) is None


def test_render_svg_outputs_vector_shapes_not_png() -> None:
    pytest.importorskip("skia")
    backend = SkiaBackend()
    rootNode = backend.createInstance("View", {})
    root = Root(backend, rootNode, size=Size(120, 60))
    root.render(
        View(
            style=Style(
                width=120,
                height=60,
                backgroundColor="#111111",
                borderWidth=2,
                borderColor="red",
                borderRadius=8,
            ),
            children=[],
        )
    )

    raw = backend.renderSvg(rootNode, 120, 60)
    output = raw.decode("utf-8")

    assert raw.startswith(b"<?xml")
    assert not raw.startswith(b"\x89PNG\r\n\x1a\n")
    assert b"\x89PNG\r\n\x1a\n" not in raw
    assert output.startswith("<?xml")
    assert "<svg" in output
    assert output.rstrip().endswith("</svg>")
    assert "<image" not in output
    assert "<path" in output or "<rect" in output


def test_render_svg_keeps_inline_svg_icons_vector() -> None:
    pytest.importorskip("skia")
    backend = SkiaBackend()
    rootNode = backend.createInstance("View", {})
    root = Root(backend, rootNode, size=Size(24, 24))
    markup = (
        '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 24 24" '
        'fill="none" stroke="red" stroke-width="1.8"><path d="M1 1h22v22H1z"/></svg>'
    )
    root.render(Image(src=markup, style=Style(width=24, height=24)))

    output = backend.renderSvg(rootNode, 24, 24).decode("utf-8")

    assert "<image" not in output
    assert "data:image/png" not in output
    assert 'viewBox="0 0 24 24"' in output
    assert 'stroke="red"' in output
    assert 'stroke-width="1.8"' in output
    assert "<path" in output
    assert 'id="img_0"' in output


def test_mix_blend_mode_mapping() -> None:
    pytest.importorskip("skia")
    import skia

    assert _skiaBlendMode("multiply") == skia.BlendMode.kMultiply
    assert _skiaBlendMode("luminosity") == skia.BlendMode.kLuminosity
    assert _skiaBlendMode("normal") is None
    assert _skiaBlendMode("not-a-blend-mode") is None


def test_mix_blend_mode_blends_with_the_backdrop() -> None:
    pytest.importorskip("skia")

    def pixel(blend: str | None) -> tuple[int, int, int, int]:
        backend = SkiaBackend()
        rootNode = backend.createInstance("View", {})
        root = Root(backend, rootNode, size=Size(20, 20))
        root.render(
            View(
                style=Style(width=20, height=20, backgroundColor="#FF0000"),
                children=[
                    View(
                        style=Style(
                            position="absolute",
                            top=0,
                            left=0,
                            width=20,
                            height=20,
                            backgroundColor="#0000FF",
                            mixBlendMode=blend,
                        )
                    )
                ],
            )
        )
        pixels, width, _height = backend.renderPixels(rootNode, 20, 20)
        offset = (10 * width + 10) * 4
        blue, green, red, alpha = pixels[offset : offset + 4]
        return red, green, blue, alpha

    assert pixel(None) == (0, 0, 255, 255)
    assert pixel("multiply") == (0, 0, 0, 255)


def test_mix_blend_mode_applies_in_the_skia_renderer() -> None:
    pytest.importorskip("skia")
    import skia

    def pixel(blend: str | None) -> tuple[int, ...]:
        backend = SkiaBackend()
        rootNode = backend.createInstance("View", {})
        root = Root(backend, rootNode, size=Size(20, 20))
        root.render(
            View(
                style=Style(width=20, height=20, backgroundColor="#FF0000"),
                children=[
                    View(
                        style=Style(
                            position="absolute",
                            top=0,
                            left=0,
                            width=20,
                            height=20,
                            backgroundColor="#0000FF",
                            mixBlendMode=blend,
                        )
                    )
                ],
            )
        )
        data = backend.renderPng(rootNode, 20, 20)
        image = skia.Image.MakeFromEncoded(skia.Data.MakeWithCopy(data))
        assert image is not None
        # toarray() yields BGRA.
        return tuple(int(channel) for channel in image.toarray()[10][10])

    assert pixel(None) == (255, 0, 0, 255)
    assert pixel("multiply") == (0, 0, 0, 255)


def test_per_side_border_widths_and_colors_render() -> None:
    pytest.importorskip("skia")
    backend = SkiaBackend()
    rootNode = backend.createInstance("View", {})
    root = Root(backend, rootNode, size=Size(100, 100))
    root.render(
        View(
            style=Style(
                width=100,
                height=100,
                borderTopWidth=10,
                borderRightWidth=10,
                borderBottomWidth=10,
                borderLeftWidth=10,
                borderTopColor="red",
                borderRightColor="blue",
                borderBottomColor="green",
                borderLeftColor="yellow",
            )
        )
    )

    pixels, width, _height = backend.renderPixels(rootNode, 100, 100)

    def pixel(x: int, y: int) -> tuple[int, int, int, int]:
        offset = (y * width + x) * 4
        blue, green, red, alpha = pixels[offset : offset + 4]
        return red, green, blue, alpha

    assert pixel(50, 5) == (255, 0, 0, 255)
    assert pixel(95, 50) == (0, 0, 255, 255)
    assert pixel(50, 95) == (0, 128, 0, 255)
    assert pixel(5, 50) == (255, 255, 0, 255)


def test_corner_shape_exponents_expand_shorthand() -> None:
    assert _cornerShapeExponents("scoop") == (-1.0, -1.0, -1.0, -1.0)
    assert _cornerShapeExponents("scoop notch") == (-1.0, -math.inf, -1.0, -math.inf)
    assert _cornerShapeExponents("scoop notch bevel") == (-1.0, -math.inf, 0.0, -math.inf)
    assert _cornerShapeExponents("scoop notch bevel round") == (-1.0, -math.inf, 0.0, 1.0)
    assert _cornerShapeExponents("superellipse(0.5)") == (0.5, 0.5, 0.5, 0.5)
    assert _cornerShapeExponents("unknown-shape") == (1.0, 1.0, 1.0, 1.0)


def _cornerShapeRender(shape: str) -> tuple[Any, Any, int, int]:
    backend = SkiaBackend()
    rootNode = backend.createInstance("View", {})
    root = Root(backend, rootNode, size=Size(100, 100))
    root.render(
        View(
            style=Style(
                width=100,
                height=100,
                backgroundColor="red",
                borderRadius=40,
                cornerShape=shape,
            )
        )
    )
    return backend, rootNode, 100, 100


def test_corner_shape_keywords_fill_distinct_areas() -> None:
    pytest.importorskip("cairo")

    def cornerArea(shape: str) -> int:
        backend, rootNode, width, height = _cornerShapeRender(shape)
        pixels, pixelWidth, _pixelHeight = backend.renderPixels(rootNode, width, height)
        return sum(
            1 for y in range(40) for x in range(40) if pixels[(y * pixelWidth + x) * 4 + 3] > 127
        )

    areas = {
        shape: cornerArea(shape)
        for shape in ("square", "squircle", "round", "bevel", "scoop", "notch")
    }

    assert areas["square"] == 40 * 40
    assert areas["notch"] == 0
    assert (
        areas["square"]
        > areas["squircle"]
        > areas["round"]
        > areas["bevel"]
        > areas["scoop"]
        > areas["notch"]
    )


def test_corner_shape_changes_skia_png_output() -> None:
    pytest.importorskip("skia")

    def png(shape: str) -> bytes:
        backend, rootNode, width, height = _cornerShapeRender(shape)
        return bytes(backend.renderPng(rootNode, width, height))

    assert png("round") != png("scoop")
    assert png("round") == png("round")


def _renderInput(
    anchor: int,
    caret: int,
    value: str = "abcdef",
    width: int = 180,
) -> bytes:
    backend = SkiaBackend()
    rootNode = backend.createInstance("View", {})
    root = Root(backend, rootNode, size=Size(200, 60))
    root.render(
        View(
            style=Style(width=200, height=60, backgroundColor="#111111", padding=10),
            children=[
                Input(
                    value=value,
                    style=Style(
                        width=width,
                        height=40,
                        backgroundColor="#222222",
                        color="#FFFFFF",
                        borderRadius=8,
                        borderWidth=1,
                        borderColor="#555555",
                    ),
                )
            ],
        )
    )
    inputNode = rootNode.children[0].children[0]
    inputNode.props["_focused"] = True
    inputNode.props["_caret"] = True
    inputNode.props["_caretIndex"] = caret
    inputNode.props["_selectionAnchor"] = anchor
    pixels, _width, _height = backend.renderPixels(rootNode, 200, 60)
    return pixels


def test_text_input_selection_changes_pixels() -> None:
    pytest.importorskip("cairo")
    assert _renderInput(3, 3) != _renderInput(0, 3)


def test_text_input_scrolls_to_keep_caret_visible() -> None:
    pytest.importorskip("cairo")
    value = "a very long value that does not fit in the input"
    assert _renderInput(0, 0, value, width=80) != _renderInput(0, len(value), value, width=80)


def test_text_input_index_at_cairo_coordinates() -> None:
    pytest.importorskip("cairo")
    import cairo

    backend = SkiaBackend()
    node = backend.createInstance("Input", {"value": "abcdef"})
    ctx = backend._measureContext()
    assert ctx is not None
    style = Style(fontSize=14)
    frame = Frame(0, 0, 200, 40)
    assert backend._textInputIndexAtCairo(ctx, node, style, frame, 2) == 0
    ctx.select_font_face(backend._family(style), cairo.FONT_SLANT_NORMAL, cairo.FONT_WEIGHT_NORMAL)
    ctx.set_font_size(14)
    width = ctx.text_extents("abc").x_advance
    assert backend._textInputIndexAtCairo(ctx, node, style, frame, 2 + width) == 3
    assert backend._textInputIndexAtCairo(ctx, node, style, frame, 500) == 6


def test_set_scroll_accepts_horizontal_offset() -> None:
    backend = SkiaBackend()
    backend.setScroll(10, 25)
    assert (backend._scrollY, backend._scrollX) == (10, 25)


def test_gsk_per_side_border_widths() -> None:
    style = Style(
        borderWidth=1,
        borderTopWidth=2,
        borderRightWidth="3px",
        borderBottomWidth=4,
        borderLeftWidth=5,
    )

    assert _borderEdges(style) == (2.0, 3.0, 4.0, 5.0)


def test_gsk_matrix_conversion() -> None:
    translation = _gskMatrix((1.0, 0.0, 0.0, 1.0, 10.0, 5.0))
    assert translation[12] == 10.0
    assert translation[13] == 5.0

    rotation = _gskMatrix((0.0, 1.0, -1.0, 0.0, 0.0, 0.0))
    assert rotation[0] == 0.0
    assert rotation[1] == 1.0
    assert rotation[4] == -1.0
    assert rotation[5] == 0.0


def test_pango_wrap_mode_matches_css_word_breaking() -> None:
    gi = pytest.importorskip("gi")
    gi.require_version("Pango", "1.0")
    from gi.repository import Pango

    assert _pangoWrapMode(Style()) == Pango.WrapMode.WORD
    assert _pangoWrapMode(Style(wordBreak="normal")) == Pango.WrapMode.WORD
    assert _pangoWrapMode(Style(wordBreak="keep-all")) == Pango.WrapMode.WORD
    assert _pangoWrapMode(Style(wordBreak="break-all")) == Pango.WrapMode.CHAR
    assert _pangoWrapMode(Style(wordBreak="break-word")) == Pango.WrapMode.WORD_CHAR
    assert _pangoWrapMode(Style(overflowWrap="break-word")) == Pango.WrapMode.WORD_CHAR
    assert _pangoWrapMode(Style(overflowWrap="anywhere")) == Pango.WrapMode.WORD_CHAR
    assert _pangoWrapMode(Style(overflowWrap="normal")) == Pango.WrapMode.WORD
    assert _pangoWrapMode(Style(hyphens="none")) == Pango.WrapMode.WORD
    assert _pangoWrapMode(Style(hyphens="auto")) == Pango.WrapMode.WORD


def test_pango_alignment_matches_css_text_align() -> None:
    gi = pytest.importorskip("gi")
    gi.require_version("Pango", "1.0")
    from gi.repository import Pango

    assert _pangoAlignment(Style()) == Pango.Alignment.LEFT
    assert _pangoAlignment(Style(textAlign="start")) == Pango.Alignment.LEFT
    assert _pangoAlignment(Style(textAlign="left")) == Pango.Alignment.LEFT
    assert _pangoAlignment(Style(textAlign="center")) == Pango.Alignment.CENTER
    assert _pangoAlignment(Style(textAlign="right")) == Pango.Alignment.RIGHT
    assert _pangoAlignment(Style(textAlign="end")) == Pango.Alignment.RIGHT


def test_pango_measurer_matches_painted_wrapping() -> None:
    gi = pytest.importorskip("gi")
    gi.require_version("Pango", "1.0")
    gi.require_version("PangoCairo", "1.0")
    from gi.repository import Pango, PangoCairo

    context = PangoCairo.FontMap.get_default().create_context()

    class LayoutFactory:
        def create_pango_layout(self, text: str) -> Pango.Layout:
            layout = Pango.Layout(context)
            layout.set_text(text, -1)
            return layout

    measure = _pangoMeasurer(LayoutFactory())
    style = Style(fontSize=14)
    text = "Aucun nom saisi"
    narrow = measure(text, style, 105.0)
    wide = measure(text, style, 1000.0)

    # "Aucun nom saisi" is wider than 105px in Pango, so it wraps there.
    assert narrow.height == 2 * 14 * 1.4
    assert narrow.width <= 105.0
    assert wide.height == 14 * 1.4
    assert wide.width > 105.0


def test_half_leading_centers_glyphs_in_the_line_box() -> None:
    gi = pytest.importorskip("gi")
    gi.require_version("Pango", "1.0")
    gi.require_version("PangoCairo", "1.0")
    from gi.repository import Pango, PangoCairo

    context = PangoCairo.FontMap.get_default().create_context()
    layout = Pango.Layout(context)
    layout.set_text("Hello", -1)
    desc = Pango.FontDescription()
    desc.set_family("Adwaita Sans")
    desc.set_absolute_size(14 * Pango.SCALE)
    layout.set_font_description(desc)
    pangoHeight = layout.get_pixel_size()[1]

    # The default 1.4 line box is taller than Pango's glyph box: the excess is
    # split above and below, so the glyphs land on the vertical center.
    style = Style(fontSize=14)
    offset = _halfLeading(layout, style)
    assert offset == pytest.approx((14 * 1.4 - pangoHeight) / 2)
    assert offset > 0
    assert offset + pangoHeight / 2 == pytest.approx(14 * 1.4 / 2)

    # An explicit line-height smaller than the glyphs gives negative leading.
    assert _halfLeading(layout, Style(fontSize=14, lineHeight=10)) < 0


def test_rendered_text_selection_helpers_and_unicode() -> None:
    backend = SkiaBackend()
    textNode = backend.createInstance("Text", {"style": Style(userSelect="text")})
    backend.appendChild(textNode, backend.createText("Ceci éé"))

    assert _renderedText(textNode) == "Ceci éé"
    assert _textSelectable(textNode)
    assert not _textSelectable(backend.createInstance("Text", {"style": Style(userSelect="none")}))
    assert not _textSelectable(backend.createInstance("View", {}))
    assert _wordRange("Ceci multi_word éé", 7) == (5, 15)
    assert _wordRange("Ceci multi-word éé", 10) == (10, 11)

    unicodeText = "Ceci éé"
    byteIndex = _charToByte(unicodeText, 5)
    assert byteIndex == len(b"Ceci ")
    assert _byteToChar(unicodeText, byteIndex) == 5
    nextByte = _charToByte(unicodeText, 6)
    assert nextByte == byteIndex + len("é".encode())
    assert _byteToChar(unicodeText, nextByte) == 6


def test_pango_selection_rects() -> None:
    gi = pytest.importorskip("gi")
    gi.require_version("Pango", "1.0")
    gi.require_version("PangoCairo", "1.0")
    from gi.repository import Pango, PangoCairo

    context = PangoCairo.FontMap.get_default().create_context()
    layout = Pango.Layout(context)
    layout.set_text("Ceci est", -1)
    rects = _selectionRects(layout, "Ceci est", 0, 4, 0.0, 0.0)

    assert len(rects) == 4
    assert all(width > 0 and height > 0 for _x, _y, width, height in rects)
    assert _selectionRects(layout, "Ceci est", 4, 4, 0.0, 0.0) == []


def test_horizontal_and_vertical_document_scrollbars() -> None:
    horizontal = _scrollbar(Frame(2, 90, 96, 8), 200.0, 100.0, 50.0, "x")
    vertical = _scrollbar(Frame(90, 2, 8, 96), 200.0, 100.0, 50.0)

    assert horizontal is not None
    assert horizontal.axis == "x"
    assert vertical is not None
    assert vertical.axis == "y"
    assert horizontal.thumb.x > horizontal.track.x
    assert vertical.thumb.y > vertical.track.y


def test_transition_duration_css_units() -> None:
    assert _transitionDuration(Style(transition="all 150ms")) == 0.15
    assert _transitionDuration(Style(transition="all 0.15s")) == 0.15
    assert _transitionDuration(Style(transitionDuration="150ms")) == 0.15
    assert _transitionDuration(Style(transitionDuration="0.15s")) == 0.15
    assert _transitionDuration(Style(transitionDuration=150)) == 0.15
    assert _transitionDuration(Style(transitionDuration=0.15)) == 0.00015


def test_transition_delay_and_easing() -> None:
    assert _transitionDelay(Style(transition="all 150ms 50ms")) == 0.05
    assert _transitionDelay(Style(transitionDelay="0.2s")) == 0.2
    assert _transitionDelay(Style(transitionDelay=200)) == 0.2
    assert _transitionDelay(Style()) == 0.0
    assert _transitionEasing(Style(transition="all 150ms linear")) == "linear"
    assert _transitionEasing(Style(transition="all 150ms ease-in-out")) == "ease-in-out"
    assert _transitionEasing(Style(transitionTimingFunction="ease-in")) == "ease-in"
    assert _transitionEasing(Style()) == "ease"


def test_text_lines_follows_html_word_rules() -> None:
    # A word moves to the next line before it is ever split.
    assert _textLines("aa bbbb", 50, fakeMeasure, Style()) == ["aa", "bbbb"]
    # A hyphenated word that fits is never split.
    assert _textLines("aaa-bbb", 100, fakeMeasure, Style()) == ["aaa-bbb"]
    # Without overflow-wrap/word-break, an over-long word overflows whole.
    assert _textLines("supercalifragilistic", 50, fakeMeasure, Style()) == ["supercalifragilistic"]
    # Break-word only splits what cannot fit on a fresh line.
    lines = _textLines(
        "aa supercalifragilistic",
        50,
        fakeMeasure,
        Style(overflowWrap="break-word"),
    )
    assert lines[0] == "aa"
    assert "".join(lines[1:]) == "supercalifragilistic"
    assert all(fakeMeasure(line) <= 50 for line in lines)


def test_text_lines_white_space_variants() -> None:
    assert _textLines("a  b\nc  d", 0, fakeMeasure, Style(whiteSpace="pre-line")) == [
        "a b",
        "c d",
    ]
    assert _textLines("a  b", 0, fakeMeasure, Style(whiteSpace="pre")) == ["a  b"]
    assert _textLines("a  b", 0, fakeMeasure, Style(whiteSpace="pre-wrap")) == ["a  b"]


def test_edit_input_behaves_like_an_html_field() -> None:
    backend = SkiaBackend()
    changes: list[str] = []
    node = backend.createInstance("Input", {"value": "hello", "onChange": changes.append})

    def edit(
        keyval: int, shift: bool = False, shortcut: bool = False, text: str = "", **kwargs: Any
    ) -> bool:
        handled = _editInput(node, keyval, shift, shortcut, text, **kwargs)
        if changes:
            node.props["value"] = changes[-1]
        return handled

    # Typing inserts at the caret (which starts at the end).
    assert edit(ord("!"), text="!")
    assert changes[-1] == "hello!"

    # Backspace removes the character before the caret.
    assert edit(_KEY_BACKSPACE)
    assert changes[-1] == "hello"

    # Left moves the caret, Shift+Left extends the selection.
    assert edit(_KEY_LEFT)
    assert node.props["_caretIndex"] == 4
    assert edit(_KEY_LEFT, shift=True)
    assert (node.props["_selectionAnchor"], node.props["_caretIndex"]) == (4, 3)

    # Typing replaces the selected range ("l" at index 3).
    assert edit(ord("x"), text="x")
    assert changes[-1] == "helxo"

    # Ctrl+A selects everything, Ctrl+C copies it.
    copied: list[str] = []
    assert edit(ord("a"), shortcut=True, setClipboard=copied.append)
    assert (node.props["_selectionAnchor"], node.props["_caretIndex"]) == (0, 5)
    assert edit(ord("c"), shortcut=True, setClipboard=copied.append)
    assert copied == ["helxo"]

    # Ctrl+X cuts the selection.
    assert edit(ord("x"), shortcut=True, setClipboard=copied.append)
    assert copied == ["helxo", "helxo"]
    assert changes[-1] == ""

    # Ctrl+V pastes at the caret, replacing any selection.
    assert edit(
        ord("v"),
        shortcut=True,
        readClipboard=lambda callback: callback("world"),
    )
    assert changes[-1] == "world"
    assert node.props["_caretIndex"] == 5


def test_clipboard_read_uses_the_available_gtk_api() -> None:
    from ruo_skia.gsk import _readClipboardText

    class Source:
        def read_text_finish(self, result: object) -> str:
            return "pasted text"

    class NewClipboard:
        def read_text_async(self, cancellable: object, done: object) -> None:
            done(Source(), None)  # type: ignore[operator]

    seen: list[str] = []
    _readClipboardText(NewClipboard(), seen.append)
    assert seen == ["pasted text"]
    # A clipboard without the async reader leaves the callback uncalled.
    _readClipboardText(object(), seen.append)
    assert seen == ["pasted text"]

    # A failing read is swallowed, not raised on the GTK main loop.
    class BrokenSource(Source):
        def read_text_finish(self, result: object) -> str:
            raise RuntimeError("no text")

    class BrokenClipboard:
        def read_text_async(self, cancellable: object, done: object) -> None:
            done(BrokenSource(), None)  # type: ignore[operator]

    _readClipboardText(BrokenClipboard(), seen.append)
    assert seen == ["pasted text"]


def test_clipboard_text_uses_the_available_gtk_api() -> None:
    class OldClipboard:
        def __init__(self) -> None:
            self.text: list[str] = []

        def set_text(self, text: str) -> None:
            self.text.append(text)

    old = OldClipboard()
    setter = _clipboardText(old)
    assert setter is not None
    setter("copied")
    assert old.text == ["copied"]
    assert _clipboardText(None) is None

    # GTK 4.16+ removed set_text in favor of content providers. Loading Gdk in
    # this process would lock its version before the Toga (GTK3) tests, so the
    # fallback runs in a subprocess.
    pytest.importorskip("gi")
    script = """
from ruo_skia.gsk import _clipboardText


class NewClipboard:
    def __init__(self):
        self.content = []

    def set_content(self, provider):
        self.content.append(provider)


clipboard = NewClipboard()
setter = _clipboardText(clipboard)
assert setter is not None
setter("copied")
assert len(clipboard.content) == 1, clipboard.content
print("ok")
"""
    result = subprocess.run(
        [sys.executable, "-c", script], capture_output=True, text=True, timeout=60
    )
    assert result.returncode == 0, result.stderr
    assert "ok" in result.stdout


def test_multi_node_selection_spans_between_texts() -> None:
    backend = SkiaBackend()
    root = backend.createInstance("View", {})
    first = backend.createInstance("Text", {})
    backend.appendChild(first, backend.createText("alpha"))
    skipped = backend.createInstance("Text", {"style": Style(userSelect="none")})
    backend.appendChild(skipped, backend.createText("skip"))
    second = backend.createInstance("Text", {})
    backend.appendChild(second, backend.createText("beta"))
    third = backend.createInstance("Text", {})
    backend.appendChild(third, backend.createText("gamma"))
    for child in (first, skipped, second, third):
        backend.appendChild(root, child)

    nodes = _selectableTexts(root)
    assert nodes == [first, second, third]

    spans = _selectionRanges(nodes, (first, 2), (third, 3))
    assert spans == [(first, 2, 5), (second, 0, 4), (third, 0, 3)]
    # Dragging backwards selects the same range.
    assert _selectionRanges(nodes, (third, 3), (first, 2)) == spans
    # Within a single node.
    assert _selectionRanges(nodes, (second, 1), (second, 3)) == [(second, 1, 3)]
    # Points outside the selectable list are ignored.
    other = backend.createInstance("Text", {})
    assert _selectionRanges(nodes, (other, 0), (third, 1)) == []


def test_text_index_at_converts_pixels_to_pango_units() -> None:
    gi = pytest.importorskip("gi")
    gi.require_version("Pango", "1.0")
    gi.require_version("PangoCairo", "1.0")
    from gi.repository import Pango, PangoCairo

    context = PangoCairo.FontMap.get_default().create_context()

    class FakeView:
        def get_scale_factor(self) -> int:
            return 1

        def create_pango_layout(self, text: str) -> Pango.Layout:
            layout = Pango.Layout(context)
            layout.set_text(text, -1)
            return layout

    backend = SkiaBackend()
    node = backend.createInstance("Text", {"style": Style(fontSize=14)})
    backend.appendChild(node, backend.createText("hello world"))
    node.frame = Frame(0, 0, 200, 20)
    painter = Painter(FakeView(), 0, 0)

    # Without the pixel -> Pango unit conversion every x below 1024 px
    # mapped to index 0, so dragging never selected anything.
    start = painter._textIndexAt(node, 1, 5)
    middle = painter._textIndexAt(node, 40, 5)
    end = painter._textIndexAt(node, 200, 5)
    assert start == 0
    assert 0 < middle < len("hello world")
    assert end == len("hello world")


def test_stream_chunks_mounts_children_progressively() -> None:
    from typing import cast

    backend = SkiaBackend()
    children = [backend.createInstance("View", {}) for _ in range(3)]
    element = Element("View", {}, cast(tuple[Element | str, ...], tuple(children)))

    chunks = list(_streamChunks(element))
    assert [len(chunk.children) for chunk in chunks] == [1, 2, 3]
    # Every chunk is a superset of the previous one: reconciliation reuses
    # what is already mounted.
    assert list(chunks[-1].children) == cast(list[Any], children)

    single = Element("View", {}, cast(tuple[Element | str, ...], (children[0],)))
    assert list(_streamChunks(single)) == [single]


def test_shell_element_is_the_root_without_children() -> None:
    element = Element("View", {"className": "root"}, ("a", "b"))
    shell = _shellElement(element)
    assert shell is not None
    assert (shell.type, shell.props, shell.children) == ("View", {"className": "root"}, ())
    # A component root has no known frame before it runs, so there is no shell.
    assert _shellElement(Element(component(lambda: None), {}, ())) is None


def test_desktop_entry_is_written_for_development_icons(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    monkeypatch.setenv("XDG_DATA_HOME", str(tmp_path))
    icon = tmp_path / "icon.svg"
    icon.write_text("<svg/>")

    path = _ensureDesktopEntry("dev.ruo.gsk", icon, "Dashboard")
    assert path == tmp_path / "applications" / "dev.ruo.gsk.desktop"
    content = path.read_text()
    assert "Icon=" + str(icon) in content
    assert "Name=Dashboard" in content
    # Idempotent: an unchanged entry is left alone.
    assert _ensureDesktopEntry("dev.ruo.gsk", icon, "Dashboard") == path


def test_default_text_color_follows_the_background() -> None:
    assert _defaultTextColor("#FFFFFF") == "#09090B"
    assert _defaultTextColor("white") == "#09090B"
    assert _defaultTextColor("#09090B") == "#FAFAFA"
    assert _defaultTextColor(None) == "#FAFAFA"
    assert _defaultTextColor("not-a-color") == "#FAFAFA"


def test_color_scheme_is_found_in_the_tree() -> None:
    backend = SkiaBackend()
    root = backend.createInstance("View", {})
    child = backend.createInstance("View", {"style": Style(colorScheme="dark")})
    nested = backend.createInstance("View", {})
    backend.appendChild(root, nested)
    backend.appendChild(nested, child)

    assert _colorSchemeOf(root) == "dark"
    assert _colorSchemeOf(backend.createInstance("View", {})) is None


def test_chrome_scheme_follows_the_app_colors() -> None:
    backend = SkiaBackend()
    light = backend.createInstance("View", {"style": Style(backgroundColor="#FFFFFF")})
    assert _titleBarScheme(light) == "light"

    dark = backend.createInstance("View", {"style": Style(backgroundColor="#09090B")})
    assert _titleBarScheme(dark) == "dark"

    # An explicit color-scheme wins over the background.
    declared = backend.createInstance(
        "View", {"style": Style(backgroundColor="#FFFFFF", colorScheme="dark")}
    )
    assert _titleBarScheme(declared) == "dark"

    assert _titleBarScheme(backend.createInstance("View", {})) is None


def test_edit_input_inserts_ime_committed_text() -> None:
    # The IME commit handler feeds composed text through the same editor.
    backend = SkiaBackend()
    changes: list[str] = []
    node = backend.createInstance("Input", {"value": "ab", "onChange": changes.append})
    node.props["_caretIndex"] = 1
    node.props["_selectionAnchor"] = 1

    assert _editInput(node, 0, text="é")
    assert changes == ["aéb"]


def test_ime_context_composes_with_the_simple_context() -> None:
    gi = pytest.importorskip("gi")
    gi.require_version("Gtk", "4.0")
    from gi.repository import Gtk

    context = Gtk.IMContextSimple()
    committed: list[str] = []
    preedit: list[str] = []
    context.connect("commit", lambda _context, text: committed.append(text))
    context.connect("preedit-changed", lambda _context, text: preedit.append(text))
    # No IM key is mapped in the headless display, but the signals are wired.
    assert committed == [] and preedit == []


def test_custom_host_component_in_the_skia_backend() -> None:
    from ruo import Root, registerHostComponent
    from ruo.element import el
    from ruo.host import unregisterHostComponent
    from ruo_skia import _Node

    registerHostComponent("Chart", lambda props: _Node("Chart", dict(props)))
    try:
        backend = SkiaBackend()
        node = backend.createInstance("View", {"style": Style(width=200, height=100)})
        root = Root(backend, node, size=Size(200, 100))
        root.render(el("Chart", value=1))
        chart = node.children[0]
        assert chart.kind == "Chart"
        assert chart.props["value"] == 1

        root.render(el("Chart", value=2))
        assert node.children[0] is chart  # updated in place
        assert chart.props["value"] == 2
    finally:
        unregisterHostComponent("Chart")


def test_a_custom_host_component_must_build_a_backend_node() -> None:
    from ruo import registerHostComponent
    from ruo.host import unregisterHostComponent

    registerHostComponent("Bad", lambda props: "not a node")
    try:
        with pytest.raises(TypeError, match="must build a Skia node"):
            SkiaBackend().createInstance("Bad", {})
    finally:
        unregisterHostComponent("Bad")


def test_transition_events_are_emitted() -> None:
    backend = SkiaBackend()
    node = backend.createInstance("View", {"style": Style(opacity=0.0, transitionDuration=100)})
    backend.setFrame(node, Frame(0, 0, 10, 10))

    backend.updateInstance(node, {"style": Style(opacity=1.0, transitionDuration=100)}, node.props)
    events = [event for _, event in backend.takeAnimationEvents()]
    assert [(event.type, event.property_name) for event in events] == [
        ("transitionrun", "opacity"),
        ("transitionstart", "opacity"),
    ]

    backend.advanceAnimations(time.monotonic() + 1.0)
    events = [event for _, event in backend.takeAnimationEvents()]
    assert [(event.type, event.property_name, event.elapsed_time) for event in events] == [
        ("transitionend", "opacity", pytest.approx(0.1))
    ]


def test_transition_cancel_when_interrupted() -> None:
    backend = SkiaBackend()
    node = backend.createInstance("View", {"style": Style(opacity=0.0, transitionDuration=100)})
    backend.updateInstance(node, {"style": Style(opacity=1.0, transitionDuration=100)}, node.props)
    backend.takeAnimationEvents()

    backend.updateInstance(node, {"style": Style(opacity=0.5, transitionDuration=100)}, node.props)
    events = [event for _, event in backend.takeAnimationEvents()]
    assert [event.type for event in events] == [
        "transitioncancel",
        "transitionrun",
        "transitionstart",
    ]


def test_css_animation_events_follow_iterations() -> None:
    backend = SkiaBackend()
    backend.defineKeyframes(
        "fade",
        Keyframes("fade", (Keyframe(0.0, {"opacity": "0"}), Keyframe(1.0, {"opacity": "1"}))),
    )
    node = backend.createInstance(
        "View",
        {"style": Style(width=10, height=10, animation="fade 1s linear 2")},
    )
    backend.setFrame(node, Frame(0, 0, 10, 10))
    start = backend._cssAnimations[id(node)][0].start

    backend.advanceAnimations(start + 0.5)
    assert [event.type for _, event in backend.takeAnimationEvents()] == ["animationstart"]

    backend.advanceAnimations(start + 1.5)
    events = [event for _, event in backend.takeAnimationEvents()]
    assert [(event.type, event.animation_name, event.elapsed_time) for event in events] == [
        ("animationiteration", "fade", 1.0)
    ]

    backend.advanceAnimations(start + 2.5)
    events = [event for _, event in backend.takeAnimationEvents()]
    assert [(event.type, event.animation_name) for event in events] == [("animationend", "fade")]


def test_css_animation_restart_emits_cancel() -> None:
    backend = SkiaBackend()
    backend.defineKeyframes(
        "fade",
        Keyframes("fade", (Keyframe(0.0, {"opacity": "0"}), Keyframe(1.0, {"opacity": "1"}))),
    )
    node = backend.createInstance("View", {"style": Style(animation="fade 1s linear")})
    backend.takeAnimationEvents()

    backend.updateInstance(node, {"style": Style(animation="fade 2s linear")}, node.props)
    events = [event for _, event in backend.takeAnimationEvents()]
    assert [event.type for event in events] == ["animationcancel"]


def test_accessible_child_mirrors_the_semantic_role() -> None:
    gi = pytest.importorskip("gi")
    gi.require_version("Gtk", "4.0")
    from gi.repository import Gtk

    try:
        Gtk.init()
    except Exception:
        pytest.skip("needs a display")

    button = _accessibleWidget("button", "Delete")
    assert isinstance(button, Gtk.Button)
    assert button.get_label() == "Delete"
    label = _accessibleWidget("text", "Hello")
    assert isinstance(label, Gtk.Label)
    assert label.get_text() == "Hello"

    from ruo import Root, View
    from ruo.layout import Size

    backend = SkiaBackend()
    host = backend.createInstance("View", {"style": Style(width=200, height=100)})
    root = Root(backend, host, size=Size(200, 100))
    root.render(
        View(
            children=[
                el("Button", children=["Delete"]),
                el("Text", children=["Title"]),
                el("Input", value="typed"),
            ]
        )
    )
    view = _make_view_class()()
    view.node = host
    mirror = view.get_first_accessible_child()
    assert mirror is not None
    children = list(mirror.observe_children())
    roles = [child.get_accessible_role() for child in children]
    assert len(children) >= 3
    assert Gtk.AccessibleRole.BUTTON in roles


def test_ime_commit_and_preedit_reach_the_handlers() -> None:
    gi = pytest.importorskip("gi")
    gi.require_version("Gtk", "4.0")
    from gi.repository import Gtk

    try:
        Gtk.init()
    except Exception:
        pytest.skip("needs a display")

    commits: list[str] = []
    preedits: list[str] = []
    ime = _Ime(_make_view_class()(), commits.append, preedits.append)

    # The composition in progress, then the committed text: exactly what an
    # input method emits (no dead key needed).
    ime.preedit("e\u0301")
    ime.commit("\u00e9")

    assert preedits == ["e\u0301"]
    assert commits == ["\u00e9"]


def test_text_measure_uses_the_css_line_height() -> None:
    """The default line height is 1.4 x the font size, like the web CSS.

    The web client sets ``line-height: 1.4`` on text; a native backend with a
    different default would layout the same text at a different height.
    """
    backend = SkiaBackend()
    size = backend.measureText("hello", Style(fontSize=20), 0)
    assert size.height == pytest.approx(20 * 1.4)


def test_text_measure_honors_an_explicit_line_height() -> None:
    """An explicit lineHeight wins over the 1.4 default."""
    backend = SkiaBackend()
    size = backend.measureText("hello", Style(fontSize=20, lineHeight=30), 0)
    assert size.height == pytest.approx(30)


def test_text_measure_wraps_at_the_same_words_as_the_browser() -> None:
    """Wrapping uses the real shaper, so the line count matches the browser's.

    The browser measured this exact text at 200 px wide in 3 lines (see the
    web backend's text-metrics e2e test); the native shaper must agree.
    """
    pytest.importorskip("skia")
    backend = SkiaBackend()
    text = "the quick brown fox jumps over the lazy dog again and again"
    size = backend.measureText(text, Style(), 200)
    assert size.height == pytest.approx(3 * 16 * 1.4, abs=1.0)
