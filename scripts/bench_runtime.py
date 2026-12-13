"""Benchmark the reconciler + style + layout path on a large headless tree.

Usage: ``uv run python scripts/bench_runtime.py [rows] [updates] [--profile]``.
Every update changes the text of every row, the worst case for diffing.
"""

from __future__ import annotations

import cProfile
import pstats
import resource
import sys
import time
from collections.abc import Callable

from ruo import useState
from ruo.element import Element, el
from ruo.layout import Size
from ruo.runtime import Root
from ruo.style import Style
from ruo_test import HeadlessBackend


def main(argv: list[str]) -> None:
    args = [arg for arg in argv if not arg.startswith("-")]
    rows = int(args[0]) if args else 1000
    updates = int(args[1]) if len(args) > 1 else 10
    setter: list[Callable[[int], None]] = []

    def Row(index: int, tick: int) -> Element:
        return el(
            "View",
            style=Style(flexDirection="row", gap=4, padding=2),
            children=[
                el("Text", style=Style(fontSize=12), children=[f"row {index} / {tick}"]),
                el("View", style=Style(width=10, height=10, backgroundColor="#f00")),
            ],
        )

    def App() -> Element:
        tick, setTick = useState(0)
        setter[:] = [setTick]
        return el(
            "View",
            style=Style(flexDirection="column"),
            children=[Row(index, tick) for index in range(rows)],
        )

    backend = HeadlessBackend()
    root = Root(backend, backend.createRoot(), size=Size(800, 600))
    start = time.perf_counter()
    root.render(el(App))
    mounted = time.perf_counter() - start

    def update() -> None:
        for tick in range(updates):
            setter[0](tick + 1)
            root.flush()

    profiler = cProfile.Profile() if "--profile" in argv else None
    start = time.perf_counter()
    if profiler is not None:
        profiler.runcall(update)
    else:
        update()
    updated = (time.perf_counter() - start) / updates
    peak = resource.getrusage(resource.RUSAGE_SELF).ru_maxrss / 1024
    print(
        f"rows={rows} mount={mounted * 1000:.0f}ms update={updated * 1000:.0f}ms "
        f"peak_rss={peak:.0f}MiB"
    )
    if profiler is not None:
        pstats.Stats(profiler).sort_stats("tottime").print_stats(25)


if __name__ == "__main__":
    main(sys.argv[1:])
