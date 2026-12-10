from __future__ import annotations

import time

from ruo import Style
from ruo.layout import Frame
from ruo_skia import SkiaBackend, _composeDead, _editText, _hit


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
