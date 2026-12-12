"""Tests for opt-in atomic motion props."""

from __future__ import annotations

from typing import Any

import pytest

from ruo import Root, Style, Text, View
from ruo.css import Keyframes
from ruo.element import el
from ruo_test import HeadlessBackend, Node


def makeRoot(backend: HeadlessBackend | None = None) -> tuple[Root, Node]:
    backend = backend or HeadlessBackend()
    container = backend.createRoot()
    return Root(backend, container), container


class KeyframesBackend(HeadlessBackend):
    """Headless backend that records dynamic keyframes."""

    def __init__(self) -> None:
        super().__init__()
        self.keyframes: dict[str, Keyframes] = {}

    def defineKeyframes(self, name: str, keyframes: Keyframes) -> None:
        self.keyframes[name] = keyframes


def renderedStyle(container: Node) -> Style:
    node = container.children[0]
    assert isinstance(node, Node)
    style = node.props.get("style")
    assert isinstance(style, Style)
    return style


def test_animate_is_opt_in_and_preserves_existing_style() -> None:
    root, container = makeRoot()
    root.render(Text(children=["plain"], style=Style(opacity=0.5)))
    style = renderedStyle(container)
    assert style.opacity == 0.5
    assert style.animation is None

    root.render(Text(children=["plain"], style=Style(opacity=0.5)))
    assert renderedStyle(container).opacity == 0.5


def test_animate_empty_mapping_is_a_noop() -> None:
    root, container = makeRoot()
    root.render(Text(children=["plain"], style=Style(opacity=0.5), animate={}))
    style = renderedStyle(container)
    assert style.opacity == 0.5
    assert style.animation is None


def test_animate_merges_style_targets_without_requiring_keyframes() -> None:
    root, container = makeRoot()
    root.render(
        Text(
            children=["motion"],
            style=Style(opacity=0, color="black"),
            animate={"opacity": 1, "background-color": "#FFFFFF"},
        )
    )
    style = renderedStyle(container)
    assert style.opacity == 1
    assert style.backgroundColor == "#FFFFFF"
    assert style.color == "black"
    assert style.animation is None


def test_animate_generates_keyframes_for_backends_that_support_them() -> None:
    backend = KeyframesBackend()
    root, container = makeRoot(backend)
    root.render(
        Text(
            children=["motion"],
            style=Style(opacity=0),
            animate={"opacity": 1, "backgroundColor": "#FFFFFF"},
            initial={"opacity": 0, "backgroundColor": "#000000"},
        )
    )

    style = renderedStyle(container)
    assert style.opacity == 1
    assert style.backgroundColor == "#FFFFFF"
    assert style.animation is not None
    assert ".2s ease both" in style.animation

    name = style.animation.split(" ", 1)[0]
    keyframes = backend.keyframes[name]
    assert keyframes.name == name
    assert keyframes.frames[0].declarations == {
        "opacity": "0",
        "backgroundColor": "#000000",
    }
    assert keyframes.frames[1].declarations == {
        "opacity": "1",
        "backgroundColor": "#FFFFFF",
    }


def test_animate_names_change_only_when_targets_change() -> None:
    backend = KeyframesBackend()
    root, _ = makeRoot(backend)
    root.render(Text(children=["x"], animate={"opacity": 1}))
    root.render(Text(children=["x"], animate={"opacity": 1}))
    root.render(Text(children=["x"], animate={"opacity": 0}))
    assert len(backend.keyframes) == 2


def test_animate_rejects_unknown_keys_and_bad_values() -> None:
    root, _ = makeRoot()
    with pytest.raises(ValueError, match="unsupported animate key 'definitely-not-a-style'"):
        root.render(Text(children=["x"], animate={"definitely-not-a-style": 1}))
    with pytest.raises(ValueError, match="must be a string or number"):
        root.render(Text(children=["x"], animate={"opacity": None}))
    with pytest.raises(ValueError, match="animate must be a mapping"):
        root.render(Text(children=["x"], animate=True))


def test_animate_works_on_any_host_component_not_only_text() -> None:
    root, container = makeRoot()
    root.render(View(animate={"opacity": 0.5}, children=[Text(children=["x"])]))
    assert renderedStyle(container).opacity == 0.5


def test_developer_component_accepts_and_forwards_animate() -> None:
    def Card(
        animate: dict[str, object] | None = None,
        initial: dict[str, object] | None = None,
        children: list[object] | None = None,
    ) -> object:
        return View(
            animate=animate,
            initial=initial,
            children=children or [],
        )

    root, container = makeRoot()
    root.render(
        el(
            Card,
            animate={"opacity": 1},
            initial={"opacity": 0},
            children=[Text(children=["x"])],
        )
    )
    assert renderedStyle(container).opacity == 1


def test_animate_prop_is_not_forwarded_to_the_backend() -> None:
    root, container = makeRoot()
    root.render(Text(children=["x"], animate={"opacity": 1}))
    node = container.children[0]
    assert isinstance(node, Node)
    forwarded: dict[str, Any] = dict(node.props)
    assert "animate" not in forwarded
