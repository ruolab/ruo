"""Tests for exit animations and AnimatePresence compatibility."""

from __future__ import annotations

import time
from collections.abc import Callable

from ruo import AnimatePresence, Element, LayoutGroup, Reorder, Style, Text, View
from ruo_test import HeadlessBackend, Node, toDict


class PresenceBackend(HeadlessBackend):
    """Headless backend that accepts generated keyframes."""

    def __init__(self) -> None:
        super().__init__()
        self.keyframes: dict[str, object] = {}

    def defineKeyframes(self, name: str, keyframes: object) -> None:
        self.keyframes[name] = keyframes


def makeRoot() -> tuple[object, Node]:
    from ruo import Root

    backend = PresenceBackend()
    container = backend.createRoot()
    return Root(backend, container), container


def test_exit_keeps_the_host_mounted_until_its_timer() -> None:
    posted: list[Callable[[], None]] = []
    root, container = makeRoot()
    root.post = posted.append  # type: ignore[attr-defined]

    root.render(  # type: ignore[attr-defined]
        View(
            style=Style(width=10, height=10),
            animate={"opacity": 1},
            exit={"opacity": 0},
            transition={"duration": 0.05},
        )
    )
    mounted = container.children[0]
    assert isinstance(mounted, Node)
    assert mounted.props["_exitStyle"] is not None
    assert mounted.props["_exitDuration"] == 0.05

    root.render(Text(children=["gone"]))  # type: ignore[attr-defined]
    assert any(isinstance(child, Node) and child.kind == "View" for child in container.children)

    deadline = time.time() + 2
    while not posted and time.time() < deadline:
        time.sleep(0.005)
    assert posted, "exit timer never fired"
    while posted:
        posted.pop(0)()
    assert not any(isinstance(child, Node) and child.kind == "View" for child in container.children)


def test_animate_presence_layout_group_and_reorder_are_pass_through() -> None:
    root, container = makeRoot()
    root.render(  # type: ignore[attr-defined]
        AnimatePresence(
            children=[
                LayoutGroup(
                    children=[
                        Reorder.Group(
                            values=[1, 2],
                            children=[Reorder.Item(children=[Text(children=["a"])])],
                        )
                    ]
                )
            ]
        )
    )
    output = repr(toDict(container))
    assert "a" in output


def test_reorder_group_reorders_on_drag() -> None:
    from ruo import Reorder

    orders: list[list[int]] = []
    root, container = makeRoot()
    root.render(  # type: ignore[attr-defined]
        Reorder.Group(
            values=[1, 2, 3],
            onReorder=orders.append,
            children=[
                Reorder.Item(value=1, children=[Text(children=["a"])]),
                Reorder.Item(value=2, children=[Text(children=["b"])]),
                Reorder.Item(value=3, children=[Text(children=["c"])]),
            ],
        )
    )

    def texts() -> list[str]:
        return [
            toDict(child)["children"][0]["children"][0]
            for child in container.children
            if isinstance(child, Node)
        ]

    assert texts() == ["a", "b", "c"]
    first = container.children[0]
    assert isinstance(first, Node)
    first.props["onDragStart"](0, 0)
    first.props["onDrag"](0, 50)
    assert orders[-1] == [2, 1, 3]
    assert texts() == ["b", "a", "c"]


def test_reorder_moves_across_multiple_items_with_a_custom_item_size() -> None:
    from ruo import Reorder

    orders: list[list[int]] = []
    root, container = makeRoot()
    root.render(  # type: ignore[attr-defined]
        Reorder.Group(
            values=[1, 2, 3],
            itemSize=10,
            onReorder=orders.append,
            children=[
                Reorder.Item(value=1, children=[Text(children=["a"])]),
                Reorder.Item(value=2, children=[Text(children=["b"])]),
                Reorder.Item(value=3, children=[Text(children=["c"])]),
            ],
        )
    )
    first = container.children[0]
    assert isinstance(first, Node)
    first.props["onDragStart"](0, 0)
    # 25 px at 10 px per item crosses two slots in a single drag.
    first.props["onDrag"](0, 25)
    assert orders[-1] == [2, 3, 1]
    texts = [
        toDict(child)["children"][0]["children"][0]
        for child in container.children
        if isinstance(child, Node)
    ]
    assert texts == ["b", "c", "a"]


def test_animate_presence_reports_when_all_exits_complete() -> None:
    posted: list[Callable[[], None]] = []
    root, container = makeRoot()
    root.post = posted.append  # type: ignore[attr-defined]
    completed: list[int] = []

    def render(children: list[object]) -> None:
        root.render(  # type: ignore[attr-defined]
            AnimatePresence(
                onExitComplete=lambda: completed.append(1),
                children=children,
            )
        )

    render(
        [
            View(
                style=Style(width=5, height=5),
                exit={"opacity": 0},
                transition={"duration": 0.05},
            )
        ]
    )
    assert any(isinstance(child, Node) and child.kind == "View" for child in container.children)

    render([])
    assert any(isinstance(child, Node) and child.kind == "View" for child in container.children)

    deadline = time.time() + 2
    while not posted and time.time() < deadline:
        time.sleep(0.005)
    assert posted, "exit timer never fired"
    while posted:
        posted.pop(0)()

    assert completed == [1]
    assert not any(isinstance(child, Node) and child.kind == "View" for child in container.children)


def test_exit_tracker_waits_for_multiple_children() -> None:
    posted: list[Callable[[], None]] = []
    root, container = makeRoot()
    root.post = posted.append  # type: ignore[attr-defined]
    completed: list[int] = []

    def render(children: list[object]) -> None:
        root.render(  # type: ignore[attr-defined]
            AnimatePresence(
                onExitComplete=lambda: completed.append(1),
                children=children,
            )
        )

    def item() -> Element:
        return View(
            style=Style(width=5, height=5),
            exit={"opacity": 0},
            transition={"duration": 0.05},
        )

    render([item(), item()])
    render([])
    mounted = [
        child for child in container.children if isinstance(child, Node) and child.kind == "View"
    ]
    assert len(mounted) == 2

    deadline = time.time() + 2
    while len(posted) < 2 and time.time() < deadline:
        time.sleep(0.005)
    assert len(posted) >= 2, "both exit timers should fire"
    posted.pop(0)()
    assert completed == []
    while posted:
        posted.pop(0)()
    assert completed == [1]


def test_animate_presence_wait_mode_defers_new_children() -> None:
    posted: list[Callable[[], None]] = []
    root, container = makeRoot()
    root.post = posted.append  # type: ignore[attr-defined]
    completed: list[int] = []

    def child(label: str) -> object:
        return View(
            style=Style(width=5, height=5),
            exit={"opacity": 0},
            transition={"duration": 0.05},
            children=[Text(children=[label])],
        )

    def render(children: list[object]) -> None:
        root.render(  # type: ignore[attr-defined]
            AnimatePresence(
                mode="wait",
                onExitComplete=lambda: completed.append(1),
                children=children,
            )
        )

    render([child("a")])
    assert "'a'" in repr(toDict(container))
    render([child("b")])
    output = repr(toDict(container))
    assert "'a'" in output
    assert "'b'" not in output

    deadline = time.time() + 2
    while not posted and time.time() < deadline:
        time.sleep(0.005)
    assert posted, "exit timer never fired"
    while posted:
        posted.pop(0)()

    assert completed == [1]
    output = repr(toDict(container))
    assert "'b'" in output
    assert "'a'" not in output


def test_wait_mode_honours_deep_exit_on_custom_components() -> None:
    from ruo import component

    posted: list[Callable[[], None]] = []
    root, container = makeRoot()
    root.post = posted.append  # type: ignore[attr-defined]
    completed: list[int] = []

    @component
    def Card(children: list[object] | None = None) -> object:
        return View(style=Style(width=5, height=5), children=children or [])

    def render(children: list[object]) -> None:
        root.render(  # type: ignore[attr-defined]
            AnimatePresence(
                mode="wait",
                onExitComplete=lambda: completed.append(1),
                children=children,
            )
        )

    render(
        [
            Card(
                exit={"opacity": 0},
                transition={"duration": 0.05},
                children=[Text(children=["a"])],
            )
        ]
    )
    render([Card(children=[Text(children=["b"])])])
    output = repr(toDict(container))
    assert "'a'" in output
    assert "'b'" not in output

    deadline = time.time() + 2
    while not posted and time.time() < deadline:
        time.sleep(0.005)
    assert posted, "exit timer never fired"
    while posted:
        posted.pop(0)()

    assert completed == [1]
    output = repr(toDict(container))
    assert "'b'" in output
    assert "'a'" not in output


def test_pop_layout_mounts_new_children_immediately() -> None:
    posted: list[Callable[[], None]] = []
    root, container = makeRoot()
    root.post = posted.append  # type: ignore[attr-defined]

    def render(label: str) -> None:
        root.render(  # type: ignore[attr-defined]
            AnimatePresence(
                mode="popLayout",
                children=[
                    View(
                        key=label,
                        style=Style(width=5, height=5),
                        exit={"opacity": 0},
                        transition={"duration": 0.05},
                        children=[Text(children=[label])],
                    )
                ],
            )
        )

    render("a")
    render("b")
    output = repr(toDict(container))
    assert "'b'" in output
    assert "'a'" in output  # still exiting in the background
