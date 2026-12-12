"""The `ruo start` dev server: mount the app and reload it on file changes."""

from __future__ import annotations

import importlib
import json
import sys
import time
import traceback
from collections.abc import Callable, Mapping
from pathlib import Path
from typing import Any

from ruo import element

__all__ = [
    "changedFiles",
    "purgeModules",
    "renderOnce",
    "snapshot",
    "start",
]

_IGNORED = {
    ".git",
    ".mypy_cache",
    ".ruff_cache",
    ".venv",
    "__pycache__",
    "node_modules",
    "tmp",
}


def snapshot(root: Path) -> dict[Path, int]:
    """Record the modification time of every Python file of the project."""
    files: dict[Path, int] = {}
    for path in sorted(root.rglob("*.py")):
        if any(part in _IGNORED for part in path.relative_to(root).parts):
            continue
        try:
            files[path] = path.stat().st_mtime_ns
        except OSError:
            continue
    return files


def changedFiles(before: Mapping[Path, int], after: Mapping[Path, int]) -> list[Path]:
    """Return the files added, removed or modified between two snapshots."""
    return sorted(path for path in set(before) | set(after) if before.get(path) != after.get(path))


def purgeModules(root: Path) -> None:
    """Forget every module loaded from *root* so the next run re-executes it."""
    resolved = root.resolve()
    for name, module in list(sys.modules.items()):
        origin = getattr(module, "__file__", None)
        if origin is None:
            continue
        if Path(origin).resolve().is_relative_to(resolved):
            del sys.modules[name]


def _installHook(root: Path) -> None:
    try:
        hook = importlib.import_module("ruo_lang.import_hook")
    except ImportError:
        print("ruo-lang is not installed: JSX files will not load", file=sys.stderr)
        return
    hook.install([root])


def _routerModule() -> Any:
    return importlib.import_module("ruo_router")


def _headless(element: Any) -> Any:
    testModule = importlib.import_module("ruo_test")
    ruo = importlib.import_module("ruo")
    size = importlib.import_module("ruo.layout").Size(390, 844)
    backend = testModule.HeadlessBackend()
    container = backend.createRoot()
    mounted = ruo.Root(backend, container, size=size)
    mounted.render(element)
    return testModule.toDict(container)


class _Preview:
    """A live headless tree that survives reloads, preserving component state."""

    def __init__(self, root: Path) -> None:
        _installHook(root)
        self.root = root
        self.testModule = importlib.import_module("ruo_test")
        self.ruo = importlib.import_module("ruo")
        self.routerModule = _routerModule()
        size = importlib.import_module("ruo.layout").Size(390, 844)
        self.backend = self.testModule.HeadlessBackend()
        self.container = self.backend.createRoot()
        self.mounted = self.ruo.Root(self.backend, self.container, size=size)
        self.router = self.routerModule.Router(())

    def render(self) -> Any:
        purgeModules(self.root)
        self.router.routes = self.routerModule.scanRoutes(self.root / "app")
        self.mounted.render(element.el(self.routerModule.RouterView, router=self.router))
        return self.testModule.toDict(self.container)


def _runToga(root: Path) -> int:
    _installHook(root)
    routerModule = _routerModule()
    router = routerModule.Router(routerModule.scanRoutes(root / "app"))
    try:
        importlib.import_module("ruo_toga").run(element.el(routerModule.RouterView, router=router))
    except Exception:
        print(traceback.format_exc())
        return 1
    return 0


def renderOnce(root: Path, *, backend: str = "headless") -> Any:
    """Mount the app once and return its tree when the backend is headless."""
    if backend == "toga":
        _runToga(root)
        return None
    return _Preview(root).render()


def _render(preview: _Preview, out: Callable[[str], None]) -> int:
    try:
        tree = preview.render()
    except Exception:
        out(traceback.format_exc())
        return 1
    out(json.dumps(tree, indent=2, default=str))
    return 0


def start(
    root: Path,
    *,
    once: bool = False,
    reload: bool = True,
    interval: float = 0.5,
    backend: str = "headless",
    out: Callable[[str], None] = print,
) -> int:
    """Render the app once, then again after every file change."""
    if not (root / "app").is_dir():
        print(f"no app/ directory in {root}: run `ruo create` first", file=sys.stderr)
        return 1
    if backend == "toga":
        return _runToga(root)

    preview = _Preview(root)
    state = snapshot(root)
    code = _render(preview, out)
    if once or not reload:
        return code
    print(f"watching {root} for changes (Ctrl+C to stop)", file=sys.stderr)
    try:
        while True:
            time.sleep(interval)
            current = snapshot(root)
            if changedFiles(state, current):
                state = current
                code = _render(preview, out)
    except KeyboardInterrupt:
        return code
