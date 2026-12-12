"""Tests for form state, field wiring and submission."""

from __future__ import annotations

from collections.abc import Mapping
from typing import Any

from ruo import Button, Root, Text, TextInput, View
from ruo.element import el
from ruo.forms import Form, FormState, _requestTarget
from ruo_test import HeadlessBackend, Node


def makeRoot() -> tuple[Root, Node]:
    backend = HeadlessBackend()
    container = backend.createRoot()
    return Root(backend, container), container


def nodes(container: Node) -> list[Node]:
    found: list[Node] = []

    def walk(node: Any) -> None:
        if isinstance(node, Node):
            found.append(node)
        for child in getattr(node, "children", []):
            walk(child)

    walk(container)
    return found


def test_form_collects_named_fields_and_submits() -> None:
    seen: list[dict[str, str]] = []
    states: list[FormState] = []

    def render(status: FormState) -> Any:
        states.append(status)
        return (
            TextInput(name="email", value=""),
            Button(type="submit", children=[Text(children=["Send"])]),
        )

    def action(data: Mapping[str, str]) -> str:
        seen.append(dict(data))
        return "ok"

    root, container = makeRoot()
    root.render(el(Form, action=action, render=render))

    email = next(node for node in nodes(container) if node.kind == "TextInput")
    assert callable(email.props["onSubmit"])
    email.props["onChange"]("a@b.c")

    button = next(node for node in nodes(container) if node.kind == "Button")
    button.props["onPress"]()

    assert seen == [{"email": "a@b.c"}]
    assert states[-1].result == "ok"
    assert states[-1].error is None
    assert states[-1].pending is False
    assert states[-1].data == {"email": "a@b.c"}


def test_form_surfaces_errors_to_children() -> None:
    states: list[FormState] = []

    def explode(data: dict[str, str]) -> None:
        raise ValueError("boom")

    def render(status: FormState) -> Any:
        states.append(status)
        return (Button(type="submit", children=[Text(children=["Send"])]),)

    root, container = makeRoot()
    root.render(el(Form, action=explode, render=render))

    button = next(node for node in nodes(container) if node.kind == "Button")
    button.props["onPress"]()

    assert states[-1].error == "boom"
    assert states[-1].pending is False


def test_form_static_children_are_wired() -> None:
    root, container = makeRoot()
    root.render(
        el(
            Form,
            action=lambda data: data,
            children=View(children=[TextInput(name="name"), Button(type="submit")]),
        )
    )

    field = next(node for node in nodes(container) if node.kind == "TextInput")
    assert callable(field.props["onChange"])
    assert callable(field.props["onSubmit"])
    button = next(node for node in nodes(container) if node.kind == "Button")
    assert callable(button.props["onPress"])


def test_request_target_builds_get_and_post() -> None:
    url, body = _requestTarget("https://example.com/api", "GET", {"q": "a b"})
    assert url == "https://example.com/api?q=a+b"
    assert body is None

    url, body = _requestTarget("https://example.com/api?x=1", "GET", {"q": "a"})
    assert url == "https://example.com/api?x=1&q=a"

    url, body = _requestTarget("https://example.com/api", "POST", {"q": "a b"})
    assert url == "https://example.com/api"
    assert body == b"q=a+b"
