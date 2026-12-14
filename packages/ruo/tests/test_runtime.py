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
    createSignal,
    useEffect,
    useSignal,
    useState,
)
from ruo.element import el
from ruo.style import Style, StyleSheet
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

    def Counter() -> Element:
        count, setCount = useState(0)
        setter.append(setCount)
        return Text(children=[f"count: {count}"])

    root, container = makeRoot()
    root.render(el(Counter))
    assert toDict(container)["children"][0]["children"] == ["count: 0"]

    setter[0](1)
    assert toDict(container)["children"][0]["children"] == ["count: 1"]


def test_state_update_only_re_renders_the_owner() -> None:
    renders = {"a": 0, "b": 0}
    setters: dict[str, Callable[[int], None]] = {}

    def A() -> Element:
        renders["a"] += 1
        value, setValue = useState(0)
        setters["a"] = setValue
        return Text(children=[f"a: {value}"])

    def B() -> Element:
        renders["b"] += 1
        value, setValue = useState(0)
        setters["b"] = setValue
        return Text(children=[f"b: {value}"])

    root, _ = makeRoot()
    root.render(View(children=[el(A), el(B)]))
    assert renders == {"a": 1, "b": 1}

    setters["a"](1)
    assert renders == {"a": 2, "b": 1}

    setters["b"](1)
    assert renders == {"a": 2, "b": 2}


def test_batch_coalesces_updates_into_one_render() -> None:
    renders = 0
    setters: list[Callable[[int], None]] = []

    def Pair() -> Element:
        nonlocal renders
        renders += 1
        first, setFirst = useState(0)
        second, setSecond = useState(0)
        setters.extend([setFirst, setSecond])
        return Text(children=[f"{first}-{second}"])

    root, container = makeRoot()
    root.render(el(Pair))
    assert renders == 1

    with root.batch():
        setters[0](1)
        setters[1](2)

    assert renders == 2
    assert toDict(container)["children"][0]["children"] == ["1-2"]


def test_setter_after_unmount_is_ignored() -> None:
    setter: list[Callable[[int], None]] = []

    def Counter() -> Element:
        value, setValue = useState(0)
        setter.append(setValue)
        return Text(children=[str(value)])

    root, container = makeRoot()
    root.render(el(Counter))
    root.render(Text(children=["gone"]))

    setter[0](1)
    assert toDict(container)["children"][0]["children"] == ["gone"]


def test_signal_only_re_renders_its_readers() -> None:
    renders = {"reader": 0, "other": 0}
    count = createSignal(0)

    def Reader() -> Element:
        renders["reader"] += 1
        return Text(children=[f"count: {count.value}"])

    def Other() -> Element:
        renders["other"] += 1
        return Text(children=["other"])

    root, container = makeRoot()
    root.render(View(children=[el(Reader), el(Other)]))
    assert renders == {"reader": 1, "other": 1}

    count.set(1)
    assert renders == {"reader": 2, "other": 1}
    assert toDict(container)["children"][0]["children"][0]["children"] == ["count: 1"]

    count.set(1)
    assert renders == {"reader": 2, "other": 1}


def test_use_signal_persists_across_renders() -> None:
    seen: list[int] = []
    signal: list[Any] = []

    def Counter() -> Element:
        count = useSignal(0)
        signal.append(count)
        seen.append(count.value)
        return Text(children=[str(count.value)])

    root, container = makeRoot()
    root.render(el(Counter))
    signal[0].set(1)

    assert signal[0] is signal[1]
    assert seen == [0, 1]
    assert toDict(container)["children"][0]["children"] == ["1"]


def test_effect_runs_after_commit_and_cleans_up() -> None:
    events: list[tuple[str, int]] = []
    setter: list[Callable[[int], None]] = []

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
    root.render(el(App))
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


def test_style_inherits_from_the_parent() -> None:
    root, container = makeRoot()
    root.render(
        View(
            style=Style(color="#FF0000", fontSize=20),
            children=[Text(children=["hi"])],
        )
    )

    page = container.children[0]
    assert isinstance(page, Node)
    text = page.children[0]
    assert isinstance(text, Node)
    style = text.props["style"]
    assert style.color == "#FF0000"
    assert style.fontSize == 20


def test_explicit_child_style_wins_over_inheritance() -> None:
    root, container = makeRoot()
    root.render(
        View(
            style=Style(color="#FF0000"),
            children=[Text(style=Style(color="#00FF00"), children=["hi"])],
        )
    )

    page = container.children[0]
    assert isinstance(page, Node)
    text = page.children[0]
    assert isinstance(text, Node)
    assert text.props["style"].color == "#00FF00"


def test_inheritance_crosses_component_boundaries() -> None:
    def Label() -> Element:
        return Text(children=["hi"])

    root, container = makeRoot()
    root.render(View(style=Style(color="#ABCDEF"), children=[el(Label)]))

    page = container.children[0]
    assert isinstance(page, Node)
    text = page.children[0]
    assert isinstance(text, Node)
    assert text.props["style"].color == "#ABCDEF"


def test_host_scheduler_defers_updates_until_flush() -> None:
    renders = 0
    setters: list[Callable[[int], None]] = []

    def Counter() -> Element:
        nonlocal renders
        renders += 1
        value, setValue = useState(0)
        setters.append(setValue)
        return Text(children=[str(value)])

    root, container = makeRoot()
    root.render(el(Counter))
    scheduled: list[int] = []
    root.onUpdate = lambda: scheduled.append(1)

    setters[0](1)
    setters[0](2)

    assert scheduled == [1]
    assert toDict(container)["children"][0]["children"] == ["0"]

    root.flush()
    assert toDict(container)["children"][0]["children"] == ["2"]
    assert renders == 2


def test_inheritance_uses_the_class_name_style() -> None:
    backend = HeadlessBackend()
    container = backend.createRoot()
    root = Root(backend, container, styles=StyleSheet({"page": Style(color="#123456")}))
    root.render(View(className="page", children=[Text(children=["hi"])]))

    page = container.children[0]
    assert isinstance(page, Node)
    text = page.children[0]
    assert isinstance(text, Node)
    assert text.props["style"].color == "#123456"


def test_child_class_wins_over_inherited_color() -> None:
    backend = HeadlessBackend()
    container = backend.createRoot()
    root = Root(
        backend,
        container,
        styles=StyleSheet({"page": Style(color="#111111"), "label": Style(color="#222222")}),
    )
    root.render(View(className="page", children=[Text(className="label", children=["hi"])]))

    page = container.children[0]
    assert isinstance(page, Node)
    text = page.children[0]
    assert isinstance(text, Node)
    assert text.props["style"].color == "#222222"


def test_css_shorthand_strings_expand() -> None:
    root, container = makeRoot()
    root.render(
        View(
            style={"margin": "8px 16px", "padding": "2px 4px 6px 8px"},
            children=[Text(children=["x"])],
        )
    )

    view = container.children[0]
    assert isinstance(view, Node)
    style = view.props["style"]
    assert (style.marginTop, style.marginRight, style.marginBottom, style.marginLeft) == (
        "8px",
        "16px",
        "8px",
        "16px",
    )
    assert (style.paddingTop, style.paddingRight, style.paddingBottom, style.paddingLeft) == (
        "2px",
        "4px",
        "6px",
        "8px",
    )


def test_async_component_resolves_through_post() -> None:
    import asyncio
    import time

    async def Slow() -> Element:
        await asyncio.sleep(0)
        return Text(children=["ready"])

    root, container = makeRoot()
    posted: list[Callable[[], None]] = []
    root.post = posted.append

    root.render(View(children=[el(Slow, fallback=Text(children=["loading"]))]))
    # Pending: the declared fallback is mounted as the skeleton.
    assert toDict(container)["children"][0]["children"][0]["children"] == ["loading"]
    deadline = time.time() + 5
    while not posted and time.time() < deadline:
        time.sleep(0.005)
    assert posted, "async component never resolved"
    while posted:
        posted.pop(0)()
    # Resolved: the skeleton is replaced by the real output.
    assert toDict(container)["children"][0]["children"][0]["children"] == ["ready"]


def test_async_component_resolves_inline_without_post() -> None:
    async def Immediate() -> Element:
        return Text(children=["now"])

    root, container = makeRoot()
    root.render(View(children=[el(Immediate)]))
    assert toDict(container)["children"][0]["children"][0]["children"] == ["now"]


def test_shorthand_with_calc_expression() -> None:
    root, container = makeRoot()
    root.render(View(style={"margin": "calc(10px + 5px) 0px"}))

    view = container.children[0]
    assert isinstance(view, Node)
    assert view.frame is not None
    assert view.frame.y == 15
    assert view.frame.x == 0


def test_root_min_width_like_min_height_without_overwriting_explicit_settings() -> None:
    root, _container = makeRoot()
    root.render(
        View(
            style=Style(
                minWidth="500px",
                minHeight="200px",
                overflow="hidden",
                overflowX="auto",
                overflowY="scroll",
            )
        )
    )

    assert root.contentSize.width >= 500
    assert root._rootBox is not None
    top = root._rootBox.children[0]
    assert top.style.minWidth == "500px"
    assert top.style.minHeight == "200px"
    assert top.style.overflowX == "auto"
    assert top.style.overflowY == "scroll"


def test_root_min_width_dvw_and_min_height_dvh() -> None:
    root, _container = makeRoot()
    root.render(View(style=Style(minWidth="50dvw", minHeight="50dvh")))

    assert root.contentSize.width >= root.size.width / 2
    assert root.contentSize.height >= root.size.height / 2
    assert root._rootBox is not None
    top = root._rootBox.children[0]
    assert top.style.minWidth == "50dvw"
    assert top.style.minHeight == "50dvh"


def test_raw_text_only_allowed_in_text_button_and_link() -> None:
    root, _container = makeRoot()
    with pytest.raises(TypeError, match="text children"):
        root.render(View(children=["raw text"]))

    from ruo import Button, Link

    root, container = makeRoot()
    root.render(View(children=[Button(children=["Save"]), Link(children=["Docs"])]))
    view = container.children[0]
    assert isinstance(view, Node)
    assert [getattr(child, "kind", None) for child in view.children] == ["Button", "Link"]


def test_plain_function_is_a_component_without_decorator() -> None:
    root, container = makeRoot()

    def Greeting(name: str) -> Element:
        return Text(children=[f"hi {name}"])

    root.render(View(children=[Greeting(name="ruo")]))
    assert toDict(container)["children"][0]["children"][0]["children"] == ["hi ruo"]


def test_plain_function_component_keeps_hooks() -> None:
    from ruo.element import el

    root, container = makeRoot()

    def Counter() -> Element:
        value, _setValue = useState(7)
        return Text(children=[str(value)])

    # el() defers the call like <Counter/> does, so hooks run in context.
    root.render(View(children=[el(Counter)]))
    assert toDict(container)["children"][0]["children"][0]["children"] == ["7"]


def test_el_builds_elements_without_calling_components() -> None:
    from ruo.element import el

    calls: list[str] = []

    def Lazy() -> Element:
        calls.append("called")
        return Text(children=["lazy"])

    element = el(Lazy, label="x")
    assert calls == []
    assert element.type is Lazy
    assert element.props == {"label": "x"}

    host = el(View, children=["text"])
    assert host.type == "View"
    assert host.children == ("text",)


def test_rendering_a_similar_tree_reuses_host_nodes() -> None:
    root, container = makeRoot()
    root.render(View(children=[Text(children=["loading"])]))
    first = container.children[0]
    root.render(View(children=[Text(children=["ready"])]))
    second = container.children[0]
    # Hydration-like update: the host node is matched and reused in place.
    assert second is first
    assert toDict(container)["children"][0]["children"][0]["children"] == ["ready"]


def test_text_inherits_the_parent_cursor() -> None:
    root, container = makeRoot()
    root.render(View(style=Style(cursor="pointer"), children=[Text(children=["x"])]))

    view = container.children[0]
    assert isinstance(view, Node)
    text = view.children[0]
    assert isinstance(text, Node)
    assert text.props["style"].cursor == "pointer"


def test_unchanged_host_props_skip_the_host_update() -> None:
    from ruo.element import el
    from ruo.layout import Size
    from ruo.runtime import Root
    from ruo.style import Style
    from ruo_test import HeadlessBackend

    backend = HeadlessBackend()
    updates: list[str] = []
    original = backend.updateInstance

    def spy(node: Any, props: Any, previous: Any) -> None:
        updates.append(str(props.get("id")))
        original(node, props, previous)

    backend.updateInstance = spy  # type: ignore[method-assign]
    root = Root(backend, backend.createRoot(), size=Size(100, 100))

    def tree(color: str) -> object:
        return el(
            "View",
            id="outer",
            style=Style(width=50),
            children=[el("View", id="inner", style=Style(backgroundColor=color))],
        )

    root.render(tree("#000"))  # type: ignore[arg-type]
    updates.clear()
    root.render(tree("#000"))  # type: ignore[arg-type]
    assert updates == []
    root.render(tree("#fff"))  # type: ignore[arg-type]
    assert updates == ["inner"]


def test_unchanged_frames_are_not_sent_again() -> None:
    from ruo.element import el
    from ruo.layout import Size
    from ruo.runtime import Root
    from ruo.style import Style
    from ruo_test import HeadlessBackend

    backend = HeadlessBackend()
    sent: list[str] = []
    original = backend.setFrame

    def spy(node: Any, frame: Any) -> None:
        sent.append(str(node.props.get("id")))
        original(node, frame)

    backend.setFrame = spy  # type: ignore[method-assign]
    root = Root(backend, backend.createRoot(), size=Size(100, 100))

    def tree(height: int) -> Any:
        return el(
            "View",
            id="outer",
            children=[
                el("View", id="top", style=Style(height=height)),
                el("View", id="fixed", style=Style(height=10)),
            ],
        )

    root.render(tree(10))
    assert set(sent) == {"outer", "top", "fixed"}
    sent.clear()
    root.render(tree(10))
    assert sent == []
    root.render(tree(30))
    assert "top" in sent and "fixed" in sent


def test_fast_match_node_equals_the_dataclass_init() -> None:
    from ruo.css import MatchNode
    from ruo.runtime import _newMatchNode

    values: dict[str, Any] = {
        "kind": "View",
        "classes": frozenset({"a"}),
        "pseudo": frozenset({"hover"}),
        "siblingCount": 3,
        "empty": False,
    }
    fast = _newMatchNode(**values)
    slow = MatchNode(**values)
    assert fast == slow
    assert fast.attributes == {} and fast.attributes is not _newMatchNode().attributes
