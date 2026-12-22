"""Tests for custom host components (widget plugins) and the conformance kit."""

from __future__ import annotations

from collections.abc import Mapping
from typing import Any

from ruo import Root, Text, View, registerHostComponent
from ruo.element import el
from ruo.host import hostFactory, unregisterHostComponent
from ruo_test import (
    HeadlessBackend,
    Node,
    assertHostWidget,
    collectText,
    renderTree,
)


def makeRoot() -> tuple[Root, Node]:
    backend = HeadlessBackend()
    container = backend.createRoot()
    return Root(backend, container), container


def test_custom_host_component_mounts_and_updates() -> None:
    seen: list[dict[str, Any]] = []

    def chartFactory(props: dict[str, Any]) -> Node:
        seen.append(props)
        return Node("Chart", props)

    registerHostComponent("Chart", chartFactory)  # type: ignore[arg-type]
    try:
        root, container = makeRoot()
        root.render(el("Chart", value=1, label="visits"))
        node = container.children[0]
        assert isinstance(node, Node)
        assert node.kind == "Chart"
        assert node.props == {"value": 1, "label": "visits"}

        # A re-render updates the same custom node.
        root.render(el("Chart", value=2, label="visits"))
        updated = container.children[0]
        assert updated is node
        assert updated.props == {"value": 2, "label": "visits"}
    finally:
        unregisterHostComponent("Chart")


def test_unregistered_kind_uses_the_backend_default() -> None:
    assert hostFactory("Chart") is None
    backend = HeadlessBackend()
    node = backend.createInstance("View", {"className": "card"})
    assert isinstance(node, Node)
    assert node.kind == "View"


def test_registering_again_replaces_the_factory() -> None:
    registerHostComponent("Chart", lambda props: Node("First", dict(props)))
    registerHostComponent("Chart", lambda props: Node("Second", dict(props)))
    try:
        backend = HeadlessBackend()
        node = backend.createInstance("Chart", {})
        assert isinstance(node, Node)
        assert node.kind == "Second"
    finally:
        unregisterHostComponent("Chart")


# -- conformance kit ---------------------------------------------------------


def test_assert_host_widget_passes_for_a_valid_plugin() -> None:
    def chartFactory(props: Mapping[str, Any]) -> Node:
        return Node("Chart", dict(props))

    assertHostWidget("Chart", chartFactory, {"value": 1})
    # The registry is restored after the check.
    assert hostFactory("Chart") is None


def test_assert_host_widget_restores_the_registry_on_failure() -> None:
    def brokenFactory(props: Mapping[str, Any]) -> Node:
        raise ValueError("broken plugin")

    try:
        assertHostWidget("Chart", brokenFactory)
    except ValueError:
        pass
    else:  # pragma: no cover - the factory must have raised
        raise AssertionError("assertHostWidget did not propagate the factory error")
    assert hostFactory("Chart") is None


def test_render_tree_mounts_an_element() -> None:
    container = renderTree(el(View, children=[el(Text, children=["hello"])]))
    assert container.kind == "root"
    assert collectText(container) == "hello"


def test_render_tree_honors_the_size() -> None:
    container = renderTree(el(View, children=[el(Text, children=["hi"])]), size=(390, 844))
    assert container.kind == "root"
    child = container.children[0]
    assert isinstance(child, Node)
    assert child.frame is not None
    assert child.frame.width <= 390


def test_collect_text_is_depth_first() -> None:
    container = renderTree(
        el(
            View,
            children=[
                el(Text, children=["a"]),
                el(View, children=[el(Text, children=["b"]), el(Text, children=["c"])]),
            ],
        )
    )
    assert collectText(container) == "abc"
