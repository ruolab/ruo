"""The `ruo start` dev server: mount the app and reload it on file changes."""

from __future__ import annotations

import hashlib
import importlib
import importlib.util
import json
import os
import signal
import sys
import time
import traceback
from collections.abc import Callable, Mapping
from pathlib import Path
from typing import Any

from ruo import element
from ruo.config import AppConfig, loadConfig
from ruo.net import localAddress
from ruo.pairing import PairingStore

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


# Router per project root, kept across reloads.
_routers: dict[str, Any] = {}


def _appDirectory(root: Path) -> Path:
    """The router directory: ``src/app`` in new projects, ``app`` otherwise."""
    for candidate in (root / "src" / "app", root / "app"):
        if candidate.is_dir():
            return candidate
    return root / "app"


def _appElement(root: Path, config: AppConfig) -> Any:
    """The element to run: the config's app, or the router over ``app/``."""
    if config.app is not None:
        return config.app
    from ruo.element import el
    from ruo_router import Router, RouterView, scanApp

    scanned = scanApp(_appDirectory(root))
    # One router for the app's lifetime: a reload re-scans the routes but must
    # keep the navigation stack, or back() has nothing to pop.
    router = _routers.get(str(root))
    if router is None:
        router = Router(scanned.routes, notFound=scanned.notfound, errors=scanned.errors)
        _routers[str(root)] = router
    else:
        router.routes = scanned.routes
        router.notFound = scanned.notfound
        router.errors = scanned.errors
    return el(RouterView, router=router)


def _runGsk(root: Path, config: AppConfig, *, reload: bool = True, go: bool = True) -> int:
    try:
        from ruo_skia.gsk import run
    except ImportError:
        print("ruo start: the GSK backend needs ruo-skia", file=sys.stderr)
        return 1
    if config.app is None and not _appDirectory(root).is_dir():
        print(f"no app/ directory in {root}: run `ruo new` first", file=sys.stderr)
        return 1
    _installHook(root)
    _stopPreviousInstance(root)
    try:
        run(
            # A callable, so every reload re-scans and re-imports the routes:
            # the watched modules were purged, an already-built element would
            # keep the old components.
            lambda: _appElement(root, config),
            # One GApplication per project, so starting the demo does not
            # just re-activate another project's window.
            appId="dev.ruo.gsk.p" + hashlib.md5(str(root.resolve()).encode()).hexdigest()[:8],
            title=config.title,
            size=config.size,
            watch=root if reload else None,
            styles=config.styles,
            initial=config.initial,
            decorated=config.decorated,
            icon=(root / config.icon)
            if config.icon and not Path(config.icon).is_absolute()
            else config.icon,
            # r / d re-read ruoconfig.py, so styles and title follow the file.
            reloadConfig=lambda: loadConfig(root),
            go=go,
        )
    finally:
        _releaseInstanceFile(root)
    return 0


def _instanceFile(root: Path) -> Path:
    return root / ".ruo" / "dev.pid"


def _stopPreviousInstance(root: Path) -> None:
    """Terminate the previous dev instance of this project.

    Ruo is single-instance: a relaunch would otherwise only re-activate the
    old window, whose process keeps its memory. Only the PID recorded by a
    previous ``ruo start`` of this project is signalled.
    """
    pidFile = _instanceFile(root)
    pidFile.parent.mkdir(parents=True, exist_ok=True)
    try:
        pid = int(pidFile.read_text().strip())
    except (OSError, ValueError):
        pid = 0
    if pid and pid != os.getpid():
        try:
            os.kill(pid, signal.SIGTERM)
            for _ in range(100):
                time.sleep(0.02)
                os.kill(pid, 0)
        except (ProcessLookupError, PermissionError):
            pass
    pidFile.write_text(str(os.getpid()))


def _releaseInstanceFile(root: Path) -> None:
    pidFile = _instanceFile(root)
    try:
        if pidFile.is_file() and pidFile.read_text().strip() == str(os.getpid()):
            pidFile.unlink()
    except OSError:
        pass


def _runWeb(root: Path, config: AppConfig, *, go: bool = True) -> int:
    try:
        from ruo_web.server import serve
    except ImportError:
        print("ruo start: the web backend needs ruo-web", file=sys.stderr)
        return 1
    if config.app is None and not _appDirectory(root).is_dir():
        print(f"no app/ directory in {root}: run `ruo new` first", file=sys.stderr)
        return 1
    _installHook(root)
    port = int(os.environ.get("PORT", "8000"))

    def announce(url: str) -> None:
        # The pairing QR code and its menu are printed by the server itself.
        print(f"[ruo] web: {url.replace('0.0.0.0', localAddress())}", file=sys.stderr, flush=True)

    try:
        serve(
            # A callable so a reload re-scans and re-imports the routes.
            lambda: _appElement(root, config),
            styles=config.styles,
            # Ruo Go needs the LAN address of this machine; without it the web
            # preview stays on the loopback interface.
            host="0.0.0.0" if go else "127.0.0.1",
            port=port,
            size=config.size,
            watch=root,
            public=root / "public",
            pairing=PairingStore() if go else None,
            onReady=announce,
        )
    except OSError as error:
        # The common case: another `ruo start` already owns the port.
        print(
            f"[ruo] cannot serve on port {port}: {error.strerror or error}. "
            f"Is another `ruo start` running? Stop it or set PORT.",
            file=sys.stderr,
        )
        return 1
    return 0


def _installHook(root: Path) -> None:
    """Load JSX files and make the project importable.

    Both the project root and its ``src`` directory are on ``sys.path``, so
    app code can write ``from components.Card import Card``.
    """
    for entry in (root / "src", root):
        if entry.is_dir() and str(entry) not in sys.path:
            sys.path.insert(0, str(entry))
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
        self.router.routes = self.routerModule.scanRoutes(_appDirectory(self.root))
        self.mounted.render(element.el(self.routerModule.RouterView, router=self.router))
        return self.testModule.toDict(self.container)


def _runToga(root: Path) -> int:
    _installHook(root)
    routerModule = _routerModule()
    router = routerModule.Router(routerModule.scanRoutes(_appDirectory(root)))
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


def _hasGsk() -> bool:
    """Whether the window backend can run here: GTK bindings and ruo-skia."""
    return (
        importlib.util.find_spec("gi") is not None
        and importlib.util.find_spec("ruo_skia") is not None
    )


def start(
    root: Path,
    *,
    once: bool = False,
    reload: bool = True,
    interval: float | None = None,
    backend: str | None = None,
    go: bool = True,
    out: Callable[[str], None] = print,
) -> int:
    """Run the app from ``ruoconfig.py``, reloading after every file change."""
    # Development keeps every bytecode cache under .ruo/ instead of the
    # __pycache__ directories next to the sources.
    sys.pycache_prefix = str(Path(root).resolve() / ".ruo" / "pycache")
    config = loadConfig(root)
    backend = backend or config.backend
    if backend in ("auto", "default", ""):
        # Like Expo: no backend to configure; use the platform at hand.
        # A one-shot render is never interactive, so it stays headless.
        # Without the GTK bindings the browser is the only interactive option.
        hasDisplay = bool(os.environ.get("DISPLAY") or os.environ.get("WAYLAND_DISPLAY"))
        if once:
            backend = "headless"
        elif hasDisplay and _hasGsk():
            backend = "gsk"
        else:
            if hasDisplay:
                # A display exists but the window backend cannot run: say so,
                # or the missing `d` key in the web menu looks like a regression.
                print(
                    "[ruo] desktop window unavailable (missing gi or ruo-skia in this "
                    "environment): using the web backend. Install pygobject + GTK4 to "
                    "get the window back.",
                    file=sys.stderr,
                )
            backend = "web"
    reload = reload and config.reload
    if interval is None:
        interval = config.interval
    if backend in {"gsk", "gtk", "window"}:
        return _runGsk(root, config, reload=reload, go=go)
    if backend == "web":
        return _runWeb(root, config, go=go)
    if backend == "toga":
        return _runToga(root)
    if not _appDirectory(root).is_dir():
        print(f"no app/ directory in {root}: run `ruo new` first", file=sys.stderr)
        return 1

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
