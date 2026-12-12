"""Tests for exit animations and AnimatePresence compatibility."""

from __future__ import annotations

import time
from collections.abc import Callable

from ruo import AnimatePresence, LayoutGroup, Reorder, Style, Text, View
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
