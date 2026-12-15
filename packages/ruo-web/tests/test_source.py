"""Tests for the project source export."""

from __future__ import annotations

import zipfile
from io import BytesIO
from pathlib import Path

from ruo_web import server


def test_source_zip_skips_caches_and_metadata(tmp_path: Path) -> None:
    (tmp_path / "app").mkdir()
    (tmp_path / "app" / "main.py").write_text("x = 1")
    (tmp_path / "app" / "__pycache__").mkdir()
    (tmp_path / "app" / "__pycache__" / "main.pyc").write_bytes(b"cache")
    (tmp_path / ".git").mkdir()
    (tmp_path / ".git" / "config").write_text("git")
    (tmp_path / ".venv").mkdir()
    (tmp_path / ".venv" / "lib.py").write_text("venv")

    data = server._sourceZip(tmp_path)

    assert data is not None
    with zipfile.ZipFile(BytesIO(data)) as archive:
        assert archive.namelist() == ["app/main.py"]


def test_source_zip_refuses_a_huge_tree(tmp_path: Path, monkeypatch: object) -> None:
    (tmp_path / "big.py").write_text("x" * 100)
    monkeypatch.setattr(server, "_SOURCE_LIMIT", 10)  # type: ignore[attr-defined]
    assert server._sourceZip(tmp_path) is None


def test_source_zip_missing_root(tmp_path: Path) -> None:
    assert server._sourceZip(tmp_path / "missing") is None


def test_source_tag_follows_the_tree(tmp_path: Path) -> None:
    (tmp_path / "main.py").write_text("x = 1")
    first = server._sourceTag(tmp_path)
    assert first is not None
    assert server._sourceTag(tmp_path) == first
    (tmp_path / "other.py").write_text("y = 2")
    assert server._sourceTag(tmp_path) != first


def test_native_log_appends_to_the_project(tmp_path: Path) -> None:
    log = server._appendNativeLog(tmp_path, b"first")
    server._appendNativeLog(tmp_path, b"second")

    assert log == tmp_path / ".ruo" / "native.log"
    assert log.read_text() == "first\nsecond\n"


def test_reload_key_changes_the_served_source_tag(tmp_path: Path) -> None:
    import threading
    import urllib.request
    from http.server import ThreadingHTTPServer

    (tmp_path / "main.py").write_text("x = 1")
    webApp = server.WebApp(lambda: None)  # type: ignore[arg-type,return-value]
    webApp.sourceRoot = tmp_path
    httpd = ThreadingHTTPServer(("127.0.0.1", 0), server._makeHandler(webApp, None))
    thread = threading.Thread(target=httpd.serve_forever, daemon=True)
    thread.start()
    url = f"http://127.0.0.1:{httpd.server_address[1]}/source.zip"
    try:
        with urllib.request.urlopen(url, timeout=5) as response:
            first = response.headers["ETag"]
        webApp.reloads += 1  # what the r key does
        with urllib.request.urlopen(url, timeout=5) as response:
            assert response.headers["ETag"] != first
    finally:
        httpd.shutdown()
        httpd.server_close()
        thread.join(timeout=5)


def test_post_refuses_an_oversized_body(tmp_path: Path) -> None:
    import http.client
    import threading
    from http.server import ThreadingHTTPServer

    webApp = server.WebApp(lambda: None)  # type: ignore[arg-type,return-value]
    webApp.sourceRoot = tmp_path
    httpd = ThreadingHTTPServer(("127.0.0.1", 0), server._makeHandler(webApp, None))
    thread = threading.Thread(target=httpd.serve_forever, daemon=True)
    thread.start()
    try:
        connection = http.client.HTTPConnection("127.0.0.1", httpd.server_address[1], timeout=5)
        connection.putrequest("POST", "/native-log")
        connection.putheader("Content-Length", str(server._POST_LIMIT + 1))
        connection.endheaders()
        assert connection.getresponse().status == 413
        connection.close()
    finally:
        httpd.shutdown()
        httpd.server_close()
        thread.join(timeout=5)


def test_layer_order_lets_utilities_beat_the_engine_defaults() -> None:
    html = server._HTML
    order = html.index("@layer ruo-base, theme, base, components, utilities;")
    assert order < html.index('href="/app.css"')
