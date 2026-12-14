"""Tests for custom host components (widget plugins)."""

from __future__ import annotations

from typing import Any

from ruo import Root, registerHostComponent
from ruo.element import el
from ruo.host import hostFactory, unregisterHostComponent
from ruo_test import HeadlessBackend, Node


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
