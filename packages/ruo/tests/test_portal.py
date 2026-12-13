"""Tests for the portal / top-layer abstraction."""

from __future__ import annotations

from ruo import Portal, Root, Text, View
from ruo_test import HeadlessBackend, Node


def test_portal_renders_an_absolute_top_layer() -> None:
    backend = HeadlessBackend()
    container = backend.createRoot()
    root = Root(backend, container)
    root.render(View(children=[Portal(children=[Text(children=["overlay"])])]))
    outer = container.children[0]
    assert isinstance(outer, Node)
    portal = outer.children[0]
    assert isinstance(portal, Node)
    assert portal.props["_topLayer"] is True
    assert portal.props["style"].position == "absolute"
    assert "overlay" in repr(portal)


def test_portal_can_be_anchored_to_a_frame() -> None:
    from ruo.layout import Frame

    backend = HeadlessBackend()
    container = backend.createRoot()
    root = Root(backend, container)
    root.render(
        View(
            style=__import__("ruo").Style(width=100, height=100),
            children=[
                Portal(
                    anchor=Frame(10, 20, 30, 40),
                    children=[Text(children=["anchored"])],
                )
            ],
        )
    )
    outer = container.children[0]
    assert isinstance(outer, Node)
    portal = outer.children[0]
    assert isinstance(portal, Node)
    style = portal.props["style"]
    assert (style.left, style.top) == (10, 20)
    assert (style.width, style.height) == (30, 40)
