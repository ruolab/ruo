"""Tests for Ruo Go's hot reload (SourceSync) against the real dev server."""

from __future__ import annotations

import asyncio
import io
import sys
import threading
import time
import zipfile
from collections.abc import Callable, Iterator
from http.server import ThreadingHTTPServer
from pathlib import Path
from typing import ClassVar

import pytest

pytest.importorskip("toga")

from ruo_toga.sync import SourceSync, mainThreadPost

webServer = pytest.importorskip("ruo_web.server")


@pytest.fixture
def served(tmp_path: Path) -> Iterator[tuple[str, Path]]:
    source = tmp_path / "computer"
    source.mkdir()
    (source / "screen.py").write_text("VALUE = 1\n")
    webApp = webServer.WebApp(lambda: None)  # type: ignore[arg-type]
    webApp.sourceRoot = source
    httpd = ThreadingHTTPServer(("127.0.0.1", 0), webServer._makeHandler(webApp, None))
    thread = threading.Thread(target=httpd.serve_forever, daemon=True)
    thread.start()
    try:
        yield f"http://127.0.0.1:{httpd.server_address[1]}/source.zip", source
    finally:
        httpd.shutdown()
        httpd.server_close()
        thread.join(timeout=5)


def test_fetch_uses_the_tag_and_skips_unchanged_sources(
    served: tuple[str, Path], tmp_path: Path
) -> None:
    url, source = served
    sync = SourceSync(url, tmp_path / "phone")

    first = sync.fetch()
    assert first is not None and sync.tag is not None
    assert sync.fetch() is None  # 304 Not Modified

    (source / "screen.py").write_text("VALUE = 2\n")
    assert sync.fetch() is not None


def test_apply_swaps_files_and_reimports(served: tuple[str, Path], tmp_path: Path) -> None:
    url, source = served
    phone = tmp_path / "phone"
    sync = SourceSync(url, phone)
    payload = sync.fetch()
    assert payload is not None
    sync.apply(payload)
    sys.path.insert(0, str(phone))
    try:
        import screen  # type: ignore[import-not-found]

        assert screen.VALUE == 1
        (source / "screen.py").write_text("VALUE = 2\n")
        (source / "extra.py").write_text("")
        sync.apply(sync.fetch() or b"")
        assert (phone / "extra.py").exists()
        (source / "extra.py").unlink()
        sync.apply(sync.fetch() or b"")

        import screen as reloaded  # type: ignore[import-not-found]

        assert reloaded.VALUE == 2
        assert not (phone / "extra.py").exists()
    finally:
        sys.path.remove(str(phone))
        sys.modules.pop("screen", None)


def test_start_reloads_on_the_ui_thread_and_reports_once(
    served: tuple[str, Path], tmp_path: Path
) -> None:
    url, source = served
    sync = SourceSync(url, tmp_path / "phone", timeout=2)
    sync.tag = None
    reloads: list[str] = []
    reports: list[str] = []
    posted: list[Callable[[], None]] = []

    def reload() -> None:
        reloads.append(threading.current_thread().name)
        raise RuntimeError("bad edit")

    sync.start(posted.append, reload, reports.append, interval=0.02)
    try:
        deadline = time.monotonic() + 5
        while not posted and time.monotonic() < deadline:
            time.sleep(0.01)
        assert posted, "no reload was posted"
        posted.pop()()  # the UI thread runs it
        posted.clear()
        (source / "screen.py").write_text("VALUE = 3\n")
        deadline = time.monotonic() + 5
        while not posted and time.monotonic() < deadline:
            time.sleep(0.01)
        posted.pop()()
    finally:
        sync.stop()
    assert reloads == ["MainThread", "MainThread"]
    # The same failing edit is reported once, not every poll.
    assert len(reports) == 1 and "bad edit" in reports[0]


def test_main_thread_post_runs_on_the_loop() -> None:
    loop = asyncio.new_event_loop()
    ran = threading.Event()
    seen: list[str] = []
    try:
        post = mainThreadPost(loop)

        def callback() -> None:
            seen.append(threading.current_thread().name)
            ran.set()
            loop.stop()

        threading.Thread(target=post, args=(callback,)).start()
        loop.call_later(5, loop.stop)
        loop.run_forever()
    finally:
        loop.close()
    assert ran.is_set() and seen == ["MainThread"]


def test_large_archive_is_refused(monkeypatch: pytest.MonkeyPatch, tmp_path: Path) -> None:
    import ruo_toga.sync as sync_module

    data = io.BytesIO()
    with zipfile.ZipFile(data, "w") as archive:
        archive.writestr("a.py", "x" * 100)
    monkeypatch.setattr(sync_module, "_ARCHIVE_LIMIT", 10)

    class Response(io.BytesIO):
        headers: ClassVar[dict[str, str]] = {"ETag": '"t"'}

        def __enter__(self) -> Response:
            return self

        def __exit__(self, *_: object) -> None:
            return None

    monkeypatch.setattr(
        sync_module.urllib.request, "urlopen", lambda *a, **k: Response(data.getvalue())
    )
    with pytest.raises(ValueError):
        SourceSync("http://x/source.zip", tmp_path).fetch()
