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

__all__ = ["SourceSync", "mainThreadPost"]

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

    def post(callback: Callable[[], None]) -> None:
        callSoon(callLater, _FRAME, callback)

    return post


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

    def stop(self) -> None:
        """Stop polling (idempotent); a pending reload is dropped."""
        self._stop.set()
        thread, self._thread = self._thread, None
        if thread is not None and thread is not threading.current_thread():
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
