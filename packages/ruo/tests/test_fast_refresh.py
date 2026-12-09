"""Tests for component identity across reloads (fast refresh)."""

from __future__ import annotations

from collections.abc import Callable

import pytest

from ruo import Component, Element, Root, Text, component, useEffect, useState
from ruo_test import HeadlessBackend, Node, toDict


def makeRoot() -> tuple[Root, Node]:
    backend = HeadlessBackend()
    container = backend.createRoot()
    return Root(backend, container), container


def textOf(container: Node) -> str:
    return str(toDict(container)["children"][0]["children"][0])


def makeCounter(
    label: str,
    setters: list[Callable[[int], None]],
    *,
    effect_first: bool = False,
) -> Component:
    def Counter() -> Element:
        if effect_first:
            useEffect(lambda: None)
        count, setCount = useState(0)
        setters.append(setCount)
        return Text(children=[f"{label}: {count}"])

    return component(Counter)


def test_reload_preserves_state() -> None:
    setters: list[Callable[[int], None]] = []
    first = makeCounter("v1", setters)
    root, container = makeRoot()
    root.render(first())
    setters[0](5)
    assert textOf(container) == "v1: 5"

    second = makeCounter("v2", setters)
    root.render(second())
    assert textOf(container) == "v2: 5"


def test_reload_with_a_different_component_remounts() -> None:
    setters: list[Callable[[int], None]] = []
    first = makeCounter("v1", setters)
    root, container = makeRoot()
    root.render(first())
    setters[0](5)

    def Other() -> Element:
        count, setCount = useState(0)
        setters.append(setCount)
        return Text(children=[f"other: {count}"])

    root.render(component(Other)())
    assert textOf(container) == "other: 0"


def test_reload_with_a_different_key_remounts() -> None:
    setters: list[Callable[[int], None]] = []
    root, container = makeRoot()
    root.render(makeCounter("v1", setters)(key="a"))
    setters[0](5)
    root.render(makeCounter("v1", setters)(key="b"))
    assert textOf(container) == "v1: 0"


def test_reload_with_a_changed_hook_order_is_an_error() -> None:
    setters: list[Callable[[int], None]] = []
    root, _ = makeRoot()
    root.render(makeCounter("v1", setters)())
    with pytest.raises(RuntimeError, match="hook order changed"):
        root.render(makeCounter("v1", setters, effect_first=True)())


def test_component_id_is_stable_across_instances() -> None:
    setters: list[Callable[[int], None]] = []
    first = makeCounter("v1", setters)
    second = makeCounter("v2", setters)
    assert first is not second
    assert first.id == second.id
    assert first.id.endswith("makeCounter.<locals>.Counter")
