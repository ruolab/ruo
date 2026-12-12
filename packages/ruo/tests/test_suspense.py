"""Tests for Suspense and error boundary rendering."""

from __future__ import annotations

import asyncio
import threading
import time
from collections.abc import Callable

from ruo import Element, ErrorBoundary, Root, Suspense, SuspenseList, Text, View, component
from ruo.element import el
from ruo_test import HeadlessBackend, Node, toDict


def makeRoot() -> tuple[Root, Node]:
    backend = HeadlessBackend()
    container = backend.createRoot()
    return Root(backend, container), container


def test_suspense_supplies_fallback_to_nested_async_components() -> None:
    async def Slow() -> Element:
        await asyncio.sleep(0)
        return Text(children=["ready"])

    root, container = makeRoot()
    posted: list[Callable[[], None]] = []
    root.post = posted.append

    root.render(
        View(
            children=[
                Suspense(
                    fallback=Text(children=["loading"]),
                    children=[el(Slow)],
                )
            ]
        )
    )
    assert repr(toDict(container)).find("loading") >= 0
    assert "ready" not in repr(toDict(container))

    deadline = time.time() + 5
    while not posted and time.time() < deadline:
        time.sleep(0.005)
    assert posted, "async component never resolved"
    while posted:
        posted.pop(0)()
    assert "ready" in repr(toDict(container))


def test_suspense_hides_sync_and_siblings_and_shows_one_fallback() -> None:
    release = threading.Event()

    @component
    async def Slow() -> Element:
        while not release.is_set():
            await asyncio.sleep(0.001)
        return Text(children=["async ready"])

    root, container = makeRoot()
    root.post = lambda callback: None  # keep async pending
    root.render(
        View(
            children=[
                Suspense(
                    fallback=Text(children=["single fallback"]),
                    children=[
                        Text(children=["sync child"]),
                        Slow(),
                        Text(children=["sibling"]),
                    ],
                ),
                Text(children=["outside sibling"]),
            ]
        )
    )
    output = repr(toDict(container))
    assert "single fallback" in output
    assert "sync child" not in output
    assert "sibling" not in output.replace("outside sibling", "")
    assert "async ready" not in output
    assert "outside sibling" in output


def test_suspense_waits_for_all_async_children() -> None:
    release1 = threading.Event()
    release2 = threading.Event()
    posted: list[Callable[[], None]] = []

    @component
    async def First() -> Element:
        while not release1.is_set():
            await asyncio.sleep(0.001)
        return Text(children=["first ready"])

    @component
    async def Second() -> Element:
        while not release2.is_set():
            await asyncio.sleep(0.001)
        return Text(children=["second ready"])

    root, container = makeRoot()
    root.post = posted.append
    root.render(
        Suspense(
            fallback=Text(children=["loading all"]),
            children=[First(), Second()],
        )
    )

    def pump() -> None:
        while posted:
            posted.pop(0)()

    def waitFor(condition: Callable[[], bool]) -> None:
        deadline = time.time() + 5
        while not condition() and time.time() < deadline:
            pump()
            time.sleep(0.005)
        pump()

    output = repr(toDict(container))
    assert "loading all" in output
    release1.set()
    waitFor(lambda: bool(posted))
    pump()
    output = repr(toDict(container))
    assert "loading all" in output, output
    assert "first ready" not in output, output
    release2.set()
    waitFor(lambda: "second ready" in repr(toDict(container)))
    output = repr(toDict(container))
    assert "first ready" in output
    assert "second ready" in output
    assert "loading all" not in output


def test_suspense_mode_on_resolve_on_exit_complete_and_propagate() -> None:
    release = threading.Event()
    posted: list[Callable[[], None]] = []
    events: list[str] = []

    @component
    async def Slow() -> Element:
        while not release.is_set():
            await asyncio.sleep(0.001)
        return Text(children=["done"])

    root, container = makeRoot()
    root.post = posted.append
    root.render(
        Suspense(
            fallback=Text(children=["loading"]),
            children=[Slow()],
            mode="fallback",
            onResolve=lambda: events.append("resolve"),
            onExitComplete=lambda: events.append("exit"),
            propagate=True,
        )
    )
    release.set()
    deadline = time.time() + 5
    while time.time() < deadline and "done" not in repr(toDict(container)):
        while posted:
            posted.pop(0)()
        time.sleep(0.005)
    while posted:
        posted.pop(0)()
    assert events == ["resolve", "exit"]

    # `hidden` removes children while pending without rendering a fallback.
    release.clear()
    root.render(
        Suspense(
            fallback=Text(children=["should not appear"]),
            children=[Slow()],
            mode="hidden",
        )
    )
    assert "should not appear" not in repr(toDict(container))


def test_hidden_child_re_render_does_not_leak_through_fallback() -> None:
    from ruo import createSignal

    release = threading.Event()
    trigger = createSignal(0)

    @component
    async def Slow() -> Element:
        while not release.is_set():
            await asyncio.sleep(0.001)
        return Text(children=["async ready"])

    @component
    def Child() -> Element:
        _ = trigger.value
        return Text(children=["child output"])

    root, container = makeRoot()
    root.post = lambda callback: None
    root.render(
        Suspense(
            fallback=Text(children=["loading"]),
            children=[Child(), el(Slow)],
        )
    )
    assert "loading" in repr(toDict(container))
    assert "child output" not in repr(toDict(container))

    trigger.set(1)
    output = repr(toDict(container))
    assert "loading" in output
    assert "child output" not in output


def test_suspense_retained_mode_keeps_previous_output_while_pending() -> None:
    @component
    async def Slow() -> Element:
        await asyncio.sleep(0)
        return Text(children=["new ready"])

    root, container = makeRoot()
    root.post = lambda callback: None
    root.render(
        Suspense(
            children=[Text(children=["retained output"]), Slow()],
            fallback=Text(children=["loading"]),
            mode="retained",
        )
    )
    output = repr(toDict(container))
    assert "retained output" in output
    assert "loading" not in output


def test_suspense_list_is_exported_and_shares_suspense_boundary() -> None:
    root, container = makeRoot()
    root.render(
        SuspenseList(
            fallback=Text(children=["loading list"]),
            revealOrder="together",
            tail="hidden",
            children=[Text(children=["ready list"])],
        )
    )
    assert "ready list" in repr(toDict(container))


def test_error_boundary_catches_sync_render_errors_and_reset() -> None:
    @component
    def Broken() -> Element:
        raise ValueError("boom")

    root, container = makeRoot()
    errors: list[object] = []
    resets: list[str] = []
    resetter: list[Callable[[], None]] = []

    def fallback(error: Exception, reset: Callable[[], None]) -> Element:
        errors.append(error)
        resetter.append(reset)
        return Text(children=[f"fallback: {error}"])

    root.render(
        ErrorBoundary(
            fallback=fallback,
            children=[Broken(), Text(children=["sibling"])],
            onError=lambda error, info: errors.append(info),
            onReset=lambda: resets.append("reset"),
        )
    )
    output = repr(toDict(container))
    assert "fallback: boom" in output
    assert "sibling" not in output
    assert isinstance(errors[1], ValueError)
    assert "componentStack" in repr(errors[0])

    resetter[0]()
    assert resets == ["reset"]
    # Broken still raises, so it returns to the error fallback.
    assert "fallback: boom" in repr(toDict(container))


def test_error_boundary_reset_keys_and_recovery() -> None:
    failed = threading.Event()
    failed.set()

    @component
    def Broken() -> Element:
        if failed.is_set():
            raise ValueError("boom")
        return Text(children=["recovered"])

    root, container = makeRoot()
    root.render(
        ErrorBoundary(fallback=Text(children=["failed"]), children=[Broken()], resetKeys=[1])
    )
    assert "failed" in repr(toDict(container))
    failed.clear()
    root.render(
        ErrorBoundary(fallback=Text(children=["failed"]), children=[Broken()], resetKeys=[2])
    )
    assert "recovered" in repr(toDict(container))


def test_suspense_propagate_registers_pending_with_outer_boundary() -> None:
    release = threading.Event()
    posted: list[Callable[[], None]] = []

    @component
    async def Slow() -> Element:
        while not release.is_set():
            await asyncio.sleep(0.001)
        return Text(children=["inner ready"])

    root, container = makeRoot()
    root.post = posted.append
    root.render(
        Suspense(
            fallback=Text(children=["outer fallback"]),
            children=[
                Suspense(
                    fallback=Text(children=["inner fallback"]),
                    children=[Slow()],
                    propagate=True,
                )
            ],
        )
    )
    output = repr(toDict(container))
    assert "outer fallback" in output
    assert "inner fallback" not in output

    release.set()
    deadline = time.time() + 5
    while time.time() < deadline and "inner ready" not in repr(toDict(container)):
        while posted:
            posted.pop(0)()
        time.sleep(0.005)
    while posted:
        posted.pop(0)()
    assert "inner ready" in repr(toDict(container))


def test_error_boundary_catches_async_errors_inside_suspense() -> None:
    @component
    async def Bad() -> Element:
        await asyncio.sleep(0)
        raise ValueError("async boom")

    root, container = makeRoot()
    posted: list[Callable[[], None]] = []
    root.post = posted.append
    root.render(
        ErrorBoundary(
            fallback=lambda error, reset: Text(children=[f"caught: {error}"]),
            children=[Suspense(fallback=Text(children=["loading"]), children=[Bad()])],
        )
    )
    assert "loading" in repr(toDict(container))
    deadline = time.time() + 5
    while time.time() < deadline and not posted:
        time.sleep(0.005)
    while posted:
        posted.pop(0)()
    output = repr(toDict(container))
    assert "caught: async boom" in output
    assert "loading" not in output
