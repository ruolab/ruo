"""Memory-stability stress test: mount/unmount cycles must not leak.

Repeatedly mounting and unmounting a large app must leave the reconciler's
tracked maps and the process memory bounded. This is the automated version
of the long-running-app question: a cycle that retains anything accumulates
until the app dies.

The test asserts three things after many cycles:

1. the root's tracked maps are bounded (sent frames, layout boxes, dirty
   components) and the measure cache stays under its hard cap;
2. unmounted host nodes are actually freed (weak references are dead);
3. process memory does not grow: ``tracemalloc`` everywhere, RSS where the
   platform reports it.

Run with:

    uv run pytest packages/ruo/tests/test_memory_stability.py
"""

from __future__ import annotations

import gc
import tracemalloc
import weakref
from typing import Any

from ruo import Text, View
from ruo.element import el
from ruo.layout import Size
from ruo.runtime import Root
from ruo.style import Style
from ruo_test import HeadlessBackend

CYCLES = 100
WARMUP = 10

# A cycle mounts ~250 nodes. The bounded identity caches oscillate up to
# their caps (a few MB), so the budgets allow that oscillation but stay
# far below a real per-cycle leak (the fixed one was ~740 KB per cycle,
# ~74 MB over 100 cycles).
MAX_TRACED_GROWTH = 16 * 1024 * 1024  # 16 MB
MAX_RSS_GROWTH = 32 * 1024 * 1024  # 32 MB

#: Hard cap of ``Root._measureCache`` (it clears itself past this size).
MEASURE_CACHE_CAP = 512


def bigApp(tick: int) -> Any:
    """A large app: 20 text rows plus 10 cards of 5 texts, changing per tick."""
    return el(
        View,
        style=Style(padding=8, gap=4),
        children=[
            el(
                View,
                style=Style(flexDirection="row", gap=2),
                children=[el(Text, children=[f"row {i} / {tick}"]) for i in range(20)],
            ),
            el(
                View,
                children=[
                    el(View, children=[el(Text, children=[f"card {j}"]) for j in range(5)])
                    for _ in range(10)
                ],
            ),
        ],
    )


def _rssBytes() -> int | None:
    """Current resident set size in bytes, or None where unavailable."""
    try:
        with open("/proc/self/status") as status:
            for line in status:
                if line.startswith("VmRSS:"):
                    return int(line.split()[1]) * 1024
    except OSError:
        return None
    return None


def _mount() -> tuple[HeadlessBackend, Root, Any]:
    backend = HeadlessBackend()
    container = backend.createRoot()
    root = Root(backend, container, size=Size(800, 600))
    return backend, root, container


def _cycles(root: Root, container: Any, start: int, count: int, refs: list[Any]) -> None:
    for cycle in range(start, start + count):
        root.render(bigApp(cycle))
        # A nested node, not the root View: the reconciler reuses the root
        # host instance across renders, while the subtree below it is
        # unmounted and must be freed.
        refs.append(weakref.ref(container.children[0].children[0]))
        root.render(View(children=[]))


def test_mount_unmount_cycles_keep_tracked_maps_bounded() -> None:
    """The root's maps stay bounded and unmounted host nodes are freed."""
    _backend, root, container = _mount()
    refs: list[weakref.ref[Any]] = []

    _cycles(root, container, 0, 1, refs)
    # Baseline after one cycle: a leak would grow each of these per cycle.
    sentFrames = len(root._sentFrames)
    boxes = len(root._boxByInstance)

    _cycles(root, container, 1, WARMUP + CYCLES, refs)
    gc.collect()

    assert len(root._sentFrames) <= sentFrames
    assert len(root._boxByInstance) <= boxes
    assert len(root._dirtyComponents) == 0
    assert len(root._measureCache) <= MEASURE_CACHE_CAP
    assert len(container.children) <= 1

    alive = [reference for reference in refs if reference() is not None]
    assert not alive, f"{len(alive)} of {len(refs)} unmounted subtrees are still alive"


def test_mount_unmount_cycles_do_not_grow_memory() -> None:
    """Process memory stays bounded across many mount/unmount cycles."""
    _backend, root, container = _mount()
    refs: list[weakref.ref[Any]] = []

    # Warmup: let the allocator reach its steady state before measuring.
    _cycles(root, container, 0, WARMUP, refs)
    gc.collect()

    rssBefore = _rssBytes()
    tracemalloc.start()
    try:
        _cycles(root, container, WARMUP, CYCLES, refs)
        gc.collect()
        traced = tracemalloc.get_traced_memory()[0]
    finally:
        tracemalloc.stop()

    assert traced < MAX_TRACED_GROWTH, f"traced memory grew by {traced} bytes"

    rssAfter = _rssBytes()
    if rssBefore is not None and rssAfter is not None:
        assert rssAfter - rssBefore < MAX_RSS_GROWTH, (
            f"RSS grew by {(rssAfter - rssBefore) // 1024} KB"
        )
