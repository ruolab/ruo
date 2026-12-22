"""Stability tests for the event system.

Covers what the basic tests in ``test_events.py`` do not: stop semantics,
pointer capture isolation, hover transitions, listener cleanup after unmount,
and hostile dispatch inputs. Events are the shared core of every Ruo target
(web, desktop, mobile, embedded), so these invariants matter on all of them.
"""

from __future__ import annotations

from typing import Any

import pytest

from ruo import Root, Text, View
from ruo.events import (
    DispatchResult,
    Event,
    Listeners,
    PointerCapture,
    PointerEvent,
    dispatch,
    hoverEvents,
)
from ruo.layout import Size
from ruo_test import HeadlessBackend, Node


def _call(seen: list[str], name: str) -> Any:
    def handler(event: Event) -> None:
        seen.append(name)

    return handler


# -- propagation semantics ---------------------------------------------------


def test_stop_propagation_in_bubble_stops_later_nodes() -> None:
    seen: list[str] = []

    def stop(event: Event) -> None:
        seen.append("target")
        event.stopPropagation()

    listeners: Listeners = {
        "target": {"press": stop},
        "middle": {"press": _call(seen, "middle")},
        "root": {"press": _call(seen, "root")},
    }
    result = dispatch(Event("press"), ["target", "middle", "root"], listeners)

    assert seen == ["target"], "stopPropagation must stop the bubble"
    assert result.calls == 1


def test_stop_immediate_propagation_skips_the_same_node() -> None:
    seen: list[str] = []

    def stop(event: Event) -> None:
        seen.append("capture")
        event.stopImmediatePropagation()

    listeners: Listeners = {
        "target": {"capture:press": stop, "press": _call(seen, "bubble")},
    }
    dispatch(Event("press"), ["target"], listeners)

    assert seen == ["capture"], "stopImmediatePropagation must skip the same node's next listener"


def test_stop_propagation_in_capture_never_reaches_target() -> None:
    seen: list[str] = []

    def stop(event: Event) -> None:
        seen.append("root-capture")
        event.stopPropagation()

    listeners: Listeners = {
        "root": {"capture:press": stop},
        "target": {"press": _call(seen, "target")},
    }
    dispatch(Event("press"), ["target", "root"], listeners)

    assert seen == ["root-capture"]


def test_prevent_default_on_non_cancelable_is_ignored() -> None:
    event = Event("press", cancelable=False)
    event.preventDefault()
    assert event.default_prevented is False

    cancelable = Event("press", cancelable=True)
    cancelable.preventDefault()
    assert cancelable.default_prevented is True


def test_handler_exception_propagates() -> None:
    """A raising handler propagates: the backend decides how to report it."""

    def boom(event: Event) -> None:
        raise ValueError("handler failed")

    with pytest.raises(ValueError, match="handler failed"):
        dispatch(Event("press"), ["target"], {"target": {"press": boom}})


# -- hostile dispatch inputs -------------------------------------------------


@pytest.mark.parametrize(
    "path",
    [
        [],
        ["unknown-node"],
        ["a", "a", "a"],  # duplicated node
        [str(index) for index in range(10000)],  # very deep path
    ],
)
def test_hostile_paths_do_not_crash(path: list[str]) -> None:
    listeners: Listeners = {"a": {"press": lambda event: None}}
    result = dispatch(Event("press"), path, listeners)
    assert isinstance(result, DispatchResult)


def test_unknown_event_type_dispatches_nothing() -> None:
    called: list[str] = []
    listeners: Listeners = {"a": {"press": _call(called, "press")}}
    result = dispatch(Event("teleport"), ["a"], listeners)
    assert called == []
    assert result.calls == 0


# -- pointer capture ---------------------------------------------------------


def test_pointer_capture_isolated_per_pointer() -> None:
    capture = PointerCapture()
    capture.press(1, ["a", "root"])
    capture.press(2, ["b", "root"])

    assert capture.route(1, ["elsewhere"]) == ["a", "root"]
    assert capture.route(2, ["elsewhere"]) == ["b", "root"]

    capture.release(1)
    assert capture.route(1, ["elsewhere"]) == ["elsewhere"]
    assert capture.route(2, ["elsewhere"]) == ["b", "root"]

    capture.release(2)
    assert capture.paths == {}


def test_pointer_capture_release_unknown_pointer_is_a_no_op() -> None:
    capture = PointerCapture()
    capture.release(99)  # must not raise
    assert capture.paths == {}


# -- hover transitions -------------------------------------------------------


def test_hover_events_are_empty_when_the_target_is_unchanged() -> None:
    event = PointerEvent("pointermove")
    assert hoverEvents(event, ["a", "root"], ["a", "root"]) == []


def test_hover_events_follow_dom_order() -> None:
    event = PointerEvent("pointermove")
    pairs = hoverEvents(event, ["old", "root"], ["new", "root"])
    kinds = [pair[0].type for pair in pairs]

    assert kinds == [
        "pointerout",
        "pointerleave",
        "mouseout",
        "mouseleave",
        "pointerover",
        "pointerenter",
        "mouseover",
        "mouseenter",
    ], kinds
    # Enter/leave reach only the changed nodes; over/out reach the full path.
    assert [pair[1] for pair in pairs[:4]] == [["old", "root"]] * 4
    assert [pair[1] for pair in pairs[4:]] == [["new", "root"]] * 4


def test_hover_events_keep_shared_ancestors_out_of_enter_leave() -> None:
    event = PointerEvent("pointermove")
    pairs = hoverEvents(event, ["old", "shared", "root"], ["new", "shared", "root"])
    enters = [pair[1] for pair in pairs if pair[0].type == "pointerenter"]
    leaves = [pair[1] for pair in pairs if pair[0].type == "pointerleave"]

    assert enters == [["new", "shared", "root"]]
    assert leaves == [["old", "shared", "root"]]


# -- listener memory ---------------------------------------------------------


def test_listeners_are_released_on_unmount() -> None:
    """The Root's listener map must not keep unmounted nodes."""
    backend = HeadlessBackend()
    container = backend.createRoot()
    root = Root(backend, container, size=Size(400, 300))

    root.render(
        View(children=[View(onPointerDown=lambda event: None, children=[Text(children=["a"])])])
    )
    assert root._listeners, "the mounted listener must be recorded"

    root.render(View(children=[]))
    assert root._listeners == {}, f"listeners leaked after unmount: {root._listeners}"


def test_listener_is_replaced_not_accumulated() -> None:
    """Re-rendering with a new handler replaces the old one."""
    backend = HeadlessBackend()
    container = backend.createRoot()
    root = Root(backend, container, size=Size(400, 300))

    seen: list[str] = []
    root.render(View(onPointerDown=_call(seen, "first")))
    root.render(View(onPointerDown=_call(seen, "second")))

    node = container.children[0]
    assert isinstance(node, Node)
    backend.dispatch(node, Event("pointerdown"))
    assert seen == ["second"], "the stale handler must not run"
