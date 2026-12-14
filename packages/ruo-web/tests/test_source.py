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
