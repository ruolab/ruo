"""Pointer, mouse, wheel and context-menu events through the runtime."""

from __future__ import annotations

from ruo import Root, View
from ruo.events import Event, PointerEvent
from ruo_test import HeadlessBackend, Node


def makeRoot() -> tuple[Root, HeadlessBackend, Node]:
    backend = HeadlessBackend()
    container = backend.createRoot()
    return Root(backend, container), backend, container


def child(node: Node, index: int = 0) -> Node:
    found = node.children[index]
    assert isinstance(found, Node)
    return found


def test_pointerdown_captures_move_and_up() -> None:
    root, backend, container = makeRoot()
    calls: list[tuple[str, float, float]] = []

    def down(event: Event) -> None:
        assert isinstance(event, PointerEvent)
        calls.append(("down", event.x, event.y))

    def move(event: Event) -> None:
        assert isinstance(event, PointerEvent)
        calls.append(("move", event.x, event.y))

    def up(event: Event) -> None:
        assert isinstance(event, PointerEvent)
        calls.append(("up", event.x, event.y))

    root.render(
        View(
            children=[
                View(
                    key="captured",
                    onPointerDown=down,
                    onPointerMove=move,
                    onPointerUp=up,
                ),
                View(key="outside"),
            ],
        )
    )
    top = child(container)
    captured = child(top, 0)
    outside = child(top, 1)

    backend.pointer(captured, "pointerdown", x=1, y=2)
    # The move and the release happen over another node: implicit capture
    # still routes them to the pressed node.
    backend.pointer(outside, "pointermove", x=3, y=4)
    backend.pointer(outside, "pointerup", x=5, y=6)

    assert calls == [("down", 1, 2), ("move", 3, 4), ("up", 5, 6)]
    assert backend.capture.paths == {}

    # Once released, a move over the outside node no longer reaches the
    # captured handlers.
    backend.pointer(outside, "pointermove", x=7, y=8)
    assert calls[-1] == ("up", 5, 6)


def test_pointer_cancel_releases_capture() -> None:
    root, backend, container = makeRoot()
    cancels: list[str] = []
    root.render(View(onPointerCancel=lambda event: cancels.append(event.type)))
    node = child(container)

    backend.pointer(node, "pointerdown", pointer_id=7)
    backend.pointer(node, "pointercancel", pointer_id=7)

    assert cancels == ["pointercancel"]
    assert backend.capture.paths == {}


def test_mouse_events_reach_handlers() -> None:
    root, backend, container = makeRoot()
    calls: list[str] = []
    root.render(
        View(
            onMouseDown=lambda event: calls.append(f"down {event.button}"),
            onMouseUp=lambda event: calls.append("up"),
            onMouseMove=lambda event: calls.append("move"),
        )
    )
    node = child(container)

    backend.pointer(node, "mousedown", x=1, y=2, button=0, buttons=1)
    backend.pointer(node, "mousemove", x=2, y=3)
    backend.pointer(node, "mouseup", x=2, y=3, button=0, buttons=0)

    assert calls == ["down 0", "move", "up"]


def test_dblclick_and_contextmenu_payloads() -> None:
    root, backend, container = makeRoot()
    seen: list[tuple[str, int, int]] = []
    root.render(
        View(
            onDblClick=lambda event: seen.append((event.type, event.detail, event.button)),
            onContextMenu=lambda event: seen.append((event.type, event.detail, event.button)),
        )
    )
    node = child(container)

    backend.pointer(node, "dblclick", detail=2)
    backend.pointer(node, "contextmenu", button=2)

    assert seen == [("dblclick", 2, 0), ("contextmenu", 0, 2)]


def test_wheel_keeps_local_coordinates_and_deltas() -> None:
    root, backend, container = makeRoot()
    seen: list[tuple[float, float, float, float]] = []
    root.render(
        View(onWheel=lambda event: seen.append((event.x, event.y, event.delta_x, event.delta_y)))
    )
    node = child(container)

    backend.pointer(node, "wheel", x=3, y=4, delta_x=1.5, delta_y=-2)

    assert seen == [(3, 4, 1.5, -2)]


def test_capture_listener_runs_before_target_and_unmount_cleans_registry() -> None:
    root, _backend, container = makeRoot()
    calls: list[str] = []
    root.render(
        View(
            onPointerDownCapture=lambda event: calls.append("capture"),
            children=[View(onPointerDown=lambda event: calls.append("target"))],
        )
    )
    outer = child(container)
    inner = child(outer)
    path = [str(id(inner)), str(id(outer)), str(id(container))]

    root.dispatch(PointerEvent("pointerdown", x=1, y=2), path)
    assert calls == ["capture", "target"]

    root.render(View())
    root.dispatch(PointerEvent("pointerdown", x=1, y=2), path)
    assert calls == ["capture", "target"]
