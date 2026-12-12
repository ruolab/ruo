"""Tests for stores, context and the performance hooks."""

from __future__ import annotations

from dataclasses import dataclass

import pytest

from ruo import (
    Element,
    Root,
    Text,
    View,
    component,
    createContext,
    createSignal,
    createStore,
    shallowEqual,
    useCallback,
    useContext,
    useMemo,
    useRef,
    useStore,
)
from ruo_test import HeadlessBackend, Node, toDict


def makeRoot() -> tuple[Root, Node]:
    backend = HeadlessBackend()
    container = backend.createRoot()
    return Root(backend, container), container


# -- stores -----------------------------------------------------------------


def test_store_only_re_renders_components_whose_slice_changed() -> None:
    store = createStore({"count": 0, "label": "a"})
    renders = {"count": 0, "label": 0}

    @component
    def Count() -> Element:
        renders["count"] += 1
        value = useStore(store, lambda state: state["count"])
        return Text(children=[f"count: {value}"])

    @component
    def Label() -> Element:
        renders["label"] += 1
        value = useStore(store, lambda state: state["label"])
        return Text(children=[f"label: {value}"])

    root, container = makeRoot()
    root.render(View(children=[Count(), Label()]))
    assert renders == {"count": 1, "label": 1}

    store.patch(count=1)
    assert renders == {"count": 2, "label": 1}
    assert toDict(container)["children"][0]["children"][0]["children"] == ["count: 1"]

    store.patch(label="b")
    assert renders == {"count": 2, "label": 2}


def test_store_equality_prevents_re_render() -> None:
    store = createStore({"items": [1, 2]})
    renders = 0

    @component
    def Items() -> Element:
        nonlocal renders
        renders += 1
        items = useStore(store, lambda state: state["items"], shallowEqual)
        return Text(children=[",".join(str(item) for item in items)])

    root, _ = makeRoot()
    root.render(Items())
    store.set({"items": [1, 2]})
    assert renders == 1

    store.set({"items": [1, 2, 3]})
    assert renders == 2


def test_store_update_and_subscribe() -> None:
    store = createStore({"count": 0})
    seen: list[tuple[dict[str, int], dict[str, int]]] = []

    unsubscribe = store.subscribe(lambda state, previous: seen.append((state, previous)))
    store.update(lambda state: {"count": state["count"] + 1})
    store.update(lambda state: {"count": state["count"]})
    unsubscribe()
    store.update(lambda state: {"count": state["count"] + 1})

    assert store.get() == {"count": 2}
    assert seen == [({"count": 1}, {"count": 0})]


def test_store_patch_requires_a_mapping() -> None:
    store = createStore(1)
    with pytest.raises(TypeError, match="mapping"):
        store.patch(value=2)


def test_store_unsubscribes_on_unmount() -> None:
    store = createStore({"count": 0})
    renders = 0

    @component
    def Count() -> Element:
        nonlocal renders
        renders += 1
        useStore(store, lambda state: state["count"])
        return Text(children=["count"])

    root, _ = makeRoot()
    root.render(Count())
    assert len(store._subscriptions) == 1

    root.render(Text(children=["gone"]))
    assert store._subscriptions == []

    store.patch(count=1)
    assert renders == 1


# -- context ----------------------------------------------------------------


def test_use_context_falls_back_to_default() -> None:
    theme = createContext("light")

    @component
    def Consumer() -> Element:
        return Text(children=[useContext(theme)])

    root, container = makeRoot()
    root.render(Consumer())
    assert toDict(container)["children"][0]["children"] == ["light"]


def test_provider_exposes_value_to_its_subtree() -> None:
    theme = createContext("light")

    @component
    def Consumer() -> Element:
        return Text(children=[useContext(theme)])

    root, container = makeRoot()
    root.render(theme.provider(value="dark", children=[Consumer()]))
    assert toDict(container)["children"][0]["children"] == ["dark"]


def test_nested_providers_override() -> None:
    theme = createContext("light")

    @component
    def Consumer() -> Element:
        return Text(children=[useContext(theme)])

    root, container = makeRoot()
    root.render(
        theme.provider(
            value="dark",
            children=[
                Consumer(),
                theme.provider(value="solar", children=[Consumer()]),
            ],
        )
    )
    children = toDict(container)["children"]
    assert [child["children"][0] for child in children] == ["dark", "solar"]


def test_context_value_change_re_renders_consumers() -> None:
    theme = createContext("light")
    current = createSignal("light")

    @component
    def Consumer() -> Element:
        return Text(children=[useContext(theme)])

    @component
    def App() -> Element:
        return theme.provider(value=current.value, children=[Consumer()])

    root, container = makeRoot()
    root.render(App())
    assert toDict(container)["children"][0]["children"] == ["light"]

    current.set("dark")
    assert toDict(container)["children"][0]["children"] == ["dark"]


def test_context_survives_a_targeted_re_render() -> None:
    theme = createContext("light")
    count = createStore({"value": 0})

    @component
    def Consumer() -> Element:
        value = useStore(count, lambda state: state["value"])
        return Text(children=[f"{useContext(theme)}:{value}"])

    root, container = makeRoot()
    root.render(theme.provider(value="dark", children=[Consumer()]))

    count.patch(value=3)
    assert toDict(container)["children"][0]["children"] == ["dark:3"]


def test_context_does_not_leak_between_roots() -> None:
    theme = createContext("light")

    @component
    def Consumer() -> Element:
        return Text(children=[useContext(theme)])

    first, firstContainer = makeRoot()
    second, secondContainer = makeRoot()
    first.render(theme.provider(value="dark", children=[Consumer()]))
    second.render(Consumer())

    assert toDict(firstContainer)["children"][0]["children"] == ["dark"]
    assert toDict(secondContainer)["children"][0]["children"] == ["light"]


# -- performance hooks ------------------------------------------------------


def test_use_memo_recomputes_only_when_deps_change() -> None:
    source = createSignal(1)
    computes = 0

    @component
    def Doubled() -> Element:
        nonlocal computes

        def factory() -> int:
            nonlocal computes
            computes += 1
            return source.value * 2

        return Text(children=[str(useMemo(factory, [source.value]))])

    root, container = makeRoot()
    root.render(Doubled())
    assert computes == 1

    source.set(2)
    assert computes == 2
    assert toDict(container)["children"][0]["children"] == ["4"]


def test_use_memo_without_deps_runs_every_render() -> None:
    source = createSignal(0)
    computes = 0

    @component
    def Value() -> Element:
        nonlocal computes

        def factory() -> int:
            nonlocal computes
            computes += 1
            return source.value

        useMemo(factory)
        return Text(children=[str(source.value)])

    root, _ = makeRoot()
    root.render(Value())
    source.set(1)
    assert computes == 2


def test_use_callback_keeps_identity_until_deps_change() -> None:
    source = createSignal(0)
    other = createSignal(0)
    callbacks: list[object] = []

    @component
    def Handler() -> Element:
        def callback() -> None:
            pass

        callbacks.append(useCallback(callback, [source.value]))
        return Text(children=[f"{source.value}:{other.value}"])

    root, _ = makeRoot()
    root.render(Handler())
    other.set(1)
    assert callbacks[0] is callbacks[1]

    source.set(1)
    assert callbacks[1] is not callbacks[2]


def test_use_ref_keeps_identity_and_mutations() -> None:
    source = createSignal(0)
    refs: list[object] = []

    @component
    def Counter() -> Element:
        ref = useRef(0)
        refs.append(ref)
        ref.current += 1
        return Text(children=[str(source.value)])

    root, _ = makeRoot()
    root.render(Counter())
    source.set(1)

    assert refs[0] is refs[1]
    assert refs[0].current == 2  # type: ignore[attr-defined]


def test_shallow_equal_compares_mappings_dataclasses_and_sequences() -> None:
    @dataclass
    class Point:
        x: int
        y: int

    assert shallowEqual({"a": 1}, {"a": 1})
    assert not shallowEqual({"a": 1}, {"a": 2})
    assert not shallowEqual({"a": 1}, {"b": 1})
    assert shallowEqual(Point(1, 2), Point(1, 2))
    assert not shallowEqual(Point(1, 2), Point(2, 2))
    assert shallowEqual([1, 2], [1, 2])
    assert not shallowEqual([1, 2], [1, 2, 3])
    assert shallowEqual(3, 3)
    assert not shallowEqual(3, 4)
