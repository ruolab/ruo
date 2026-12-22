"""Performance benchmarks for critical paths.

These benchmarks measure execution time of startup (mount), reconciliation
(re-render with changed props) and navigation (route change). They enforce CI
thresholds so a regression above the budget fails the change, per AGENTS.md
§4.4.

Run with:

    uv run pytest packages/ruo/tests/test_performance.py -m perf

A threshold is expressed in seconds. The values below are budgets for the
headless backend on the development machine; they must be tightened as the
code is optimized, never relaxed without recording the decision.
"""

from __future__ import annotations

import time
from collections.abc import Callable
from typing import Any

import pytest

from ruo import Element, Text, View, component, useState
from ruo.element import el
from ruo.layout import Size
from ruo.runtime import Root
from ruo_router.routes import Route, Segment
from ruo_test import HeadlessBackend, Node

perf = pytest.mark.perf


# ---------------------------------------------------------------------------
# Budgets (seconds). Tighten only after a measured optimization.
# ---------------------------------------------------------------------------

MOUNT_SMALL_TREE_SECONDS = 0.050  # 50 ms for a small initial mount
MOUNT_LARGE_TREE_SECONDS = 0.200  # 200 ms for a 500-node initial mount
RECONCILE_SMALL_SECONDS = 0.030  # 30 ms for a small re-render
RECONCILE_LARGE_SECONDS = 0.100  # 100 ms for a 500-node re-render
NAVIGATE_PUSH_SECONDS = 0.050  # 50 ms for a route push + render
DISPATCH_DEEP_PATH_SECONDS = 0.001  # 1 ms, measured 0.31 ms for 1000 nodes / 100 listeners
DISPATCH_SPARSE_PATH_SECONDS = 0.001  # 1 ms, measured 0.28 ms for 1000 nodes / 1 listener
DISPATCH_HOVER_CROSSING_SECONDS = 0.0001  # 0.1 ms, measured 0.02 ms per boundary crossing


# ---------------------------------------------------------------------------
# Helpers
# ---------------------------------------------------------------------------


def _elapsed(fn: Callable[[], Any]) -> float:
    start = time.perf_counter()
    fn()
    return time.perf_counter() - start


def _makeBackend() -> HeadlessBackend:
    return HeadlessBackend()


def _makeRoot(backend: HeadlessBackend, size: tuple[int, int] = (1024, 800)) -> tuple[Root, Node]:
    container = backend.createRoot()
    root = Root(backend, container, size=Size(*size))
    return root, container


def _smallTree(depth: int = 3, width: int = 5) -> Element:
    """A small static tree: depth levels, width siblings per level."""

    def build(level: int) -> Element:
        if level <= 0:
            return el(View, children=[el(Text, children=["leaf"])])
        return el(View, children=[build(level - 1) for _ in range(width)])

    return build(depth)


def _largeTree(nodeCount: int = 500) -> Element:
    """A flat tree of *nodeCount* View children."""

    return el(
        View,
        children=[el(View, children=[el(Text, children=["x"])]) for _ in range(nodeCount)],
    )


def _dynamicComponent() -> Any:
    @component
    def Counter(params: dict[str, Any]) -> Element:
        count, setCount = useState(int(params.get("count", 0)))

        def increment() -> None:
            setCount(count + 1)

        return el(
            View,
            children=[
                el(Text, children=[f"count: {count}"]),
                el(Text, onPress=increment, children=["+"]),
            ],
        )

    return Counter


# ---------------------------------------------------------------------------
# Mount (startup)
# ---------------------------------------------------------------------------


@perf
def test_mount_small_tree_is_below_budget() -> None:
    backend = _makeBackend()
    root, _container = _makeRoot(backend)
    element = _smallTree(depth=3, width=5)

    seconds = _elapsed(lambda: root.render(element))

    assert seconds < MOUNT_SMALL_TREE_SECONDS, (
        f"small-tree mount took {seconds * 1000:.1f} ms, "
        f"budget {MOUNT_SMALL_TREE_SECONDS * 1000:.0f} ms"
    )


@perf
def test_mount_large_tree_is_below_budget() -> None:
    backend = _makeBackend()
    root, _container = _makeRoot(backend)
    element = _largeTree(nodeCount=500)

    seconds = _elapsed(lambda: root.render(element))

    assert seconds < MOUNT_LARGE_TREE_SECONDS, (
        f"large-tree mount took {seconds * 1000:.1f} ms, "
        f"budget {MOUNT_LARGE_TREE_SECONDS * 1000:.0f} ms"
    )


# ---------------------------------------------------------------------------
# Reconciliation (re-render with changed props)
# ---------------------------------------------------------------------------


@perf
def test_reconcile_small_tree_is_below_budget() -> None:
    Counter = _dynamicComponent()
    backend = _makeBackend()
    root, _container = _makeRoot(backend)

    root.render(el(Counter, params={"count": 0}))
    # Warm the tree so this measures reconciliation, not the initial mount.
    root.render(el(Counter, params={"count": 0}))

    seconds = _elapsed(lambda: root.render(el(Counter, params={"count": 1})))

    assert seconds < RECONCILE_SMALL_SECONDS, (
        f"small reconcile took {seconds * 1000:.1f} ms, "
        f"budget {RECONCILE_SMALL_SECONDS * 1000:.0f} ms"
    )


@perf
def test_reconcile_large_tree_is_below_budget() -> None:
    backend = _makeBackend()
    root, _container = _makeRoot(backend)
    element = _largeTree(nodeCount=500)

    root.render(element)
    root.render(element)  # warm

    seconds = _elapsed(lambda: root.render(element))

    assert seconds < RECONCILE_LARGE_SECONDS, (
        f"large reconcile took {seconds * 1000:.1f} ms, "
        f"budget {RECONCILE_LARGE_SECONDS * 1000:.0f} ms"
    )


# ---------------------------------------------------------------------------
# Navigation (route change)
# ---------------------------------------------------------------------------


@perf
def test_navigation_push_is_below_budget() -> None:
    try:
        from ruo_router import Router, RouterView
    except ImportError:  # pragma: no cover - ruo-router optional in this env
        pytest.skip("ruo-router not installed")

    router = Router(())
    backend = _makeBackend()
    root, _container = _makeRoot(backend)

    def home(params: dict[str, Any] | None = None) -> Element:
        return el(View, children=[el(Text, children=["home"])])

    def about(params: dict[str, Any] | None = None) -> Element:
        return el(View, children=[el(Text, children=["about"])])

    router.routes = (
        Route(segments=(), component=home),
        Route(segments=(Segment(kind="static", value="about"),), component=about),
    )

    def app() -> Element:
        return el(RouterView, router=router)

    root.render(app())
    root.render(app())  # warm

    router.push("/about")
    seconds = _elapsed(lambda: root.render(app()))

    assert seconds < NAVIGATE_PUSH_SECONDS, (
        f"navigation push took {seconds * 1000:.1f} ms, "
        f"budget {NAVIGATE_PUSH_SECONDS * 1000:.0f} ms"
    )


# ---------------------------------------------------------------------------
# Event dispatch
# ---------------------------------------------------------------------------


def _dispatchPath(pathLen: int, listenerEvery: int) -> tuple[Any, list[str], Any]:
    from ruo.events import Event, Listeners

    path = [str(index) for index in range(pathLen)]
    listeners: Listeners = {
        str(index): {"press": lambda event: None} for index in range(0, pathLen, listenerEvery)
    }
    return Event("press"), path, listeners


@perf
def test_dispatch_deep_path_is_below_budget() -> None:
    """Dispatch on a 1000-node path with 100 listeners."""
    from ruo.events import dispatch

    event, path, listeners = _dispatchPath(1000, 10)

    def run() -> None:
        event.propagation_stopped = False
        event.immediate_stopped = False
        dispatch(event, path, listeners)

    seconds = _elapsed(run)

    assert seconds < DISPATCH_DEEP_PATH_SECONDS, (
        f"deep dispatch took {seconds * 1000:.3f} ms, "
        f"budget {DISPATCH_DEEP_PATH_SECONDS * 1000:.1f} ms"
    )


@perf
def test_dispatch_sparse_path_is_below_budget() -> None:
    """Dispatch on a 1000-node path with a single listener (walk-dominated)."""
    from ruo.events import dispatch

    event, path, listeners = _dispatchPath(1000, 1000)

    def run() -> None:
        event.propagation_stopped = False
        event.immediate_stopped = False
        dispatch(event, path, listeners)

    seconds = _elapsed(run)

    assert seconds < DISPATCH_SPARSE_PATH_SECONDS, (
        f"sparse dispatch took {seconds * 1000:.3f} ms, "
        f"budget {DISPATCH_SPARSE_PATH_SECONDS * 1000:.1f} ms"
    )


@perf
def test_hover_crossing_is_below_budget() -> None:
    """The over/out/enter/leave events fired when the pointer crosses a boundary."""
    from ruo.events import PointerEvent, hoverEvents

    event = PointerEvent("pointermove", x=1, y=2)

    seconds = _elapsed(
        lambda: hoverEvents(event, ["old", "shared", "root"], ["new", "shared", "root"])
    )

    assert seconds < DISPATCH_HOVER_CROSSING_SECONDS, (
        f"hover crossing took {seconds * 1000:.3f} ms, "
        f"budget {DISPATCH_HOVER_CROSSING_SECONDS * 1000:.1f} ms"
    )
