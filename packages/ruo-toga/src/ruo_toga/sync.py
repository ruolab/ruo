"""Hot reload for Ruo Go's native runtime.

The phone runs the project from a copy of its sources. ``SourceSync`` polls
the dev server's ``/source.zip`` with ``If-None-Match`` off the UI thread
(a 304 costs one tiny round-trip), and hands every new archive to the UI
thread, which swaps the files, purges the project modules and re-renders in
the same ``Root``: component state survives, like Fast Refresh.
"""

from __future__ import annotations

import functools
import importlib
import io
import threading
import traceback
import urllib.error
import urllib.request
import zipfile
from collections.abc import Callable
from pathlib import Path, PurePosixPath
from typing import Any

from ruo import Element

__all__ = ["SourceSync", "mainThreadPost", "projectApp"]

# Same cap as the server's export: a bigger answer is not a project.
_ARCHIVE_LIMIT = 64 * 1024 * 1024
_FRAME = 1 / 60

Post = Callable[[Callable[[], None]], None]


def mainThreadPost(loop: object) -> Post:
    """A ``Root.post`` running callbacks on *loop*'s thread at the next frame.

    Thread-safe: timers, async components and springs call it from any
    thread; UIKit and GTK only accept changes from the UI thread. The frame
    delay keeps a spring's steps on screen instead of in one burst.
    """
    callSoon = getattr(loop, "call_soon_threadsafe")  # noqa: B009
    callLater = getattr(loop, "call_later")  # noqa: B009
    wake = _runLoopWake(loop)

    def post(callback: Callable[[], None]) -> None:
        callSoon(callLater, _FRAME, callback)
        if wake is not None:
            wake()

    return post


def _runLoopWake(loop: object) -> Callable[[], None] | None:
    """Wake rubicon's CFRunLoop (iOS, macOS) after a cross-thread post.

    Its call_soon_threadsafe adds a CF timer from the calling thread; the
    explicit wake-up makes the sleeping main run loop see it right away.
    """
    cfloop = getattr(loop, "_cfrunloop", None)
    if cfloop is None:
        return None
    try:
        from ctypes import c_void_p

        from rubicon.objc import eventloop  # type: ignore[import-not-found]

        libcf = eventloop.libcf
        libcf.CFRunLoopWakeUp.argtypes = [c_void_p]
        libcf.CFRunLoopWakeUp.restype = None
    except Exception:
        return None
    return lambda: libcf.CFRunLoopWakeUp(cfloop)


def projectApp(project: Path) -> Callable[[], Element]:
    """The project's root element, rebuilt on each call (after a reload).

    ``main.py`` or ``app.py`` exporting ``app`` (an element or a function
    returning one), else file routes under ``src/app`` or ``app``. The
    router is created once: the current route survives a hot reload.
    """
    for name in ("main", "app"):
        if (project / f"{name}.py").is_file():
            return functools.partial(_entryApp, name)

    from ruo.element import el
    from ruo_router import Router, RouterView, scanApp

    appdir = project / "src" / "app"
    if not appdir.is_dir():
        appdir = project / "app"
    if not appdir.is_dir():
        raise RuntimeError("no entry: main.py/app.py with app, or app/ routes")
    scanned = scanApp(appdir)
    router = Router(scanned.routes, notFound=scanned.notfound, errors=scanned.errors)

    def routes() -> Element:
        scanned = scanApp(appdir)
        router.routes = scanned.routes
        router.notFound = scanned.notfound
        router.errors = scanned.errors
        return el(RouterView, router=router)

    return routes


def _entryApp(entry: str) -> Element:
    module = importlib.import_module(entry)
    value: Any = getattr(module, "app", None)
    if value is None:
        raise RuntimeError(f"{entry}.py has no app")
    return value if isinstance(value, Element) else value()


class SourceSync:
    """Keep *project* in step with the dev server's ``/source.zip``."""

    def __init__(
        self,
        url: str,
        project: Path,
        *,
        tag: str | None = None,
        timeout: float = 5.0,
    ) -> None:
        self.url = url
        self.project = project
        self.tag = tag or None
        self.timeout = timeout
        self._stop = threading.Event()
        self._thread: threading.Thread | None = None
        self._lastError: str | None = None

    # -- network (any thread) -------------------------------------------------

    def fetch(self) -> bytes | None:
        """The new archive, or None when the sources did not change."""
        headers = {"If-None-Match": self.tag} if self.tag else {}
        request = urllib.request.Request(self.url, headers=headers)
        try:
            with urllib.request.urlopen(request, timeout=self.timeout) as response:
                payload: bytes = response.read(_ARCHIVE_LIMIT + 1)
                tag = response.headers.get("ETag")
        except urllib.error.HTTPError as error:
            if error.code == 304:
                return None
            raise
        if len(payload) > _ARCHIVE_LIMIT:
            raise ValueError("the source archive is too large")
        if tag is not None and tag == self.tag:
            return None
        self.tag = tag
        return payload

    # -- files (UI thread) ----------------------------------------------------

    def apply(self, payload: bytes) -> None:
        """Swap the project files for *payload*'s and forget their modules."""
        with zipfile.ZipFile(io.BytesIO(payload)) as archive:
            names = {
                PurePosixPath(name).as_posix() for name in archive.namelist() if name[-1:] != "/"
            }
            # extractall drops absolute paths and ".." parts (no zip slip).
            archive.extractall(self.project)
        root = self.project.resolve()
        for path in sorted(root.rglob("*"), reverse=True):
            relative = path.relative_to(root).as_posix()
            if path.is_file() and relative not in names:
                # A file deleted on the computer goes away here too, and so
                # does bytecode: zip times are coarse, a same-size edit
                # could otherwise import a stale .pyc.
                path.unlink(missing_ok=True)
        _purgeProject(root)
        importlib.invalidate_caches()

    # -- loop -----------------------------------------------------------------

    def start(
        self,
        post: Post,
        reload: Callable[[], None],
        report: Callable[[str], None],
        *,
        interval: float = 1.0,
    ) -> None:
        """Poll every *interval* seconds until ``stop()``.

        *reload* runs on the UI thread after new files are in place; any
        error (network, archive, or raised by *reload*) goes to *report*,
        once per distinct message so a lasting error does not flood it.
        """
        if self._thread is not None:
            return

        def changed(payload: bytes) -> None:
            if self._stop.is_set():
                return
            try:
                self.apply(payload)
                reload()
            except Exception:
                self._report(report, traceback.format_exc())
            else:
                self._lastError = None

        def loop() -> None:
            while not self._stop.wait(interval):
                try:
                    payload = self.fetch()
                except Exception as error:
                    self._report(report, f"Ruo Go cannot reach {self.url}: {error}")
                    continue
                if payload is not None:
                    post(functools.partial(changed, payload))

        self._thread = threading.Thread(target=loop, name="ruo-go-sync", daemon=True)
        self._thread.start()

    def stop(self, *, wait: bool = False) -> None:
        """Stop polling (idempotent); a pending reload is dropped.

        Does not block by default: the UI thread calls it, and the poller
        notices within one request timeout.
        """
        self._stop.set()
        thread, self._thread = self._thread, None
        if wait and thread is not None and thread is not threading.current_thread():
            thread.join(timeout=self.timeout + 1)

    def _report(self, report: Callable[[str], None], message: str) -> None:
        if message == self._lastError:
            return
        self._lastError = message
        try:
            report(message)
        except Exception:
            traceback.print_exc()


def _purgeProject(root: Path) -> None:
    from ruo_toga import _purgeModules

    _purgeModules(root)
