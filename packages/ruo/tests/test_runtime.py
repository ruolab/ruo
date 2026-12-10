"""Tests for the reconciler, hooks and root scheduler."""

from __future__ import annotations

from collections.abc import Callable
from typing import Any

import pytest

from ruo import (
    Element,
    Root,
    Text,
    View,
    component,
    createSignal,
    useEffect,
    useSignal,
    useState,
)
from ruo_test import HeadlessBackend, Node, toDict


def makeRoot() -> tuple[Root, Node]:
    backend = HeadlessBackend()
    container = backend.createRoot()
    return Root(backend, container), container


def test_mount_update_and_unmount() -> None:
    root, container = makeRoot()
    root.render(View(children=[Text(children=["Hello"])]))
    assert toDict(container) == {
        "kind": "root",
        "props": {},
        "children": [
            {
                "kind": "View",
                "props": {},
                "children": [{"kind": "Text", "props": {}, "children": ["Hello"]}],
            }
        ],
    }

    root.render(View(children=[Text(children=["World"])]))
    assert toDict(container)["children"][0]["children"][0]["children"] == ["World"]

    root.render(Text(children=["done"]))
    assert toDict(container) == {
        "kind": "root",
        "props": {},
        "children": [{"kind": "Text", "props": {}, "children": ["done"]}],
    }


def test_append_and_remove_children() -> None:
    root, container = makeRoot()
    root.render(View(children=[Text(children=["a"])]))
    root.render(View(children=[Text(children=["a"]), Text(children=["b"])]))
    assert toDict(container)["children"][0]["children"] == [
        {"kind": "Text", "props": {}, "children": ["a"]},
        {"kind": "Text", "props": {}, "children": ["b"]},
    ]

    root.render(View(children=[Text(children=["b"])]))
    assert toDict(container)["children"][0]["children"] == [
        {"kind": "Text", "props": {}, "children": ["b"]},
    ]


def test_keyed_reorder() -> None:
    root, container = makeRoot()
    root.render(View(children=[Text(children=["a"], key="a"), Text(children=["b"], key="b")]))
    root.render(View(children=[Text(children=["b"], key="b"), Text(children=["a"], key="a")]))
    texts = [child["children"][0] for child in toDict(container)["children"][0]["children"]]
    assert texts == ["b", "a"]


def test_key_is_not_forwarded_to_the_backend() -> None:
    root, container = makeRoot()
    root.render(View(children=[Text(children=["a"], key="a")]))
    assert toDict(container)["children"][0]["children"][0]["props"] == {}


def test_state_re_renders() -> None:
    setter: list[Callable[[int], None]] = []

    @component
    def Counter() -> Element:
        count, setCount = useState(0)
        setter.append(setCount)
        return Text(children=[f"count: {count}"])

    root, container = makeRoot()
    root.render(Counter())
    assert toDict(container)["children"][0]["children"] == ["count: 0"]

    setter[0](1)
    assert toDict(container)["children"][0]["children"] == ["count: 1"]


def test_state_update_only_re_renders_the_owner() -> None:
    renders = {"a": 0, "b": 0}
    setters: dict[str, Callable[[int], None]] = {}

    @component
    def A() -> Element:
        renders["a"] += 1
        value, setValue = useState(0)
        setters["a"] = setValue
        return Text(children=[f"a: {value}"])

    @component
    def B() -> Element:
        renders["b"] += 1
        value, setValue = useState(0)
        setters["b"] = setValue
        return Text(children=[f"b: {value}"])

    root, _ = makeRoot()
    root.render(View(children=[A(), B()]))
    assert renders == {"a": 1, "b": 1}

    setters["a"](1)
    assert renders == {"a": 2, "b": 1}

    setters["b"](1)
    assert renders == {"a": 2, "b": 2}


def test_batch_coalesces_updates_into_one_render() -> None:
    renders = 0
    setters: list[Callable[[int], None]] = []

    @component
    def Pair() -> Element:
        nonlocal renders
        renders += 1
        first, setFirst = useState(0)
        second, setSecond = useState(0)
        setters.extend([setFirst, setSecond])
        return Text(children=[f"{first}-{second}"])

    root, container = makeRoot()
    root.render(Pair())
    assert renders == 1

    with root.batch():
        setters[0](1)
        setters[1](2)

    assert renders == 2
    assert toDict(container)["children"][0]["children"] == ["1-2"]


def test_setter_after_unmount_is_ignored() -> None:
    setter: list[Callable[[int], None]] = []

    @component
    def Counter() -> Element:
        value, setValue = useState(0)
        setter.append(setValue)
        return Text(children=[str(value)])

    root, container = makeRoot()
    root.render(Counter())
    root.render(Text(children=["gone"]))

    setter[0](1)
    assert toDict(container)["children"][0]["children"] == ["gone"]


def test_signal_only_re_renders_its_readers() -> None:
    renders = {"reader": 0, "other": 0}
    count = createSignal(0)

    @component
    def Reader() -> Element:
        renders["reader"] += 1
        return Text(children=[f"count: {count.value}"])

    @component
    def Other() -> Element:
        renders["other"] += 1
        return Text(children=["other"])

    root, container = makeRoot()
    root.render(View(children=[Reader(), Other()]))
    assert renders == {"reader": 1, "other": 1}

    count.set(1)
    assert renders == {"reader": 2, "other": 1}
    assert toDict(container)["children"][0]["children"][0]["children"] == ["count: 1"]

    count.set(1)
    assert renders == {"reader": 2, "other": 1}


def test_use_signal_persists_across_renders() -> None:
    seen: list[int] = []
    signal: list[Any] = []

    @component
    def Counter() -> Element:
        count = useSignal(0)
        signal.append(count)
        seen.append(count.value)
        return Text(children=[str(count.value)])

    root, container = makeRoot()
    root.render(Counter())
    signal[0].set(1)

    assert signal[0] is signal[1]
    assert seen == [0, 1]
    assert toDict(container)["children"][0]["children"] == ["1"]


def test_effect_runs_after_commit_and_cleans_up() -> None:
    events: list[tuple[str, int]] = []
    setter: list[Callable[[int], None]] = []

    @component
    def App() -> Element:
        count, setCount = useState(0)
        setter.append(setCount)

        def effect() -> Callable[[], None]:
            events.append(("effect", count))

            def cleanup() -> None:
                events.append(("cleanup", count))

            return cleanup

        useEffect(effect, [count])
        return Text(children=[str(count)])

    root, _ = makeRoot()
    root.render(App())
    assert events == [("effect", 0)]

    setter[0](1)
    assert events == [("effect", 0), ("cleanup", 0), ("effect", 1)]

    root.render(Text(children=["other"]))
    assert events[-1] == ("cleanup", 1)


def test_text_must_be_inside_text() -> None:
    root, _ = makeRoot()
    with pytest.raises(TypeError, match="inside <Text>"):
        root.render(View(children=["oops"]))


def test_hooks_require_a_component() -> None:
    with pytest.raises(RuntimeError, match="inside a component"):
        useState(0)
