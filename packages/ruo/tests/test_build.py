"""Tests for `ruo build`."""

from __future__ import annotations

import sys
import zipfile
from pathlib import Path

import pytest

from ruo.build import buildApp
from ruo.create import createApp


def makeProject(root: Path) -> Path:
    project = root / "demo"
    createApp(project)
    return project


def test_build_bundles_the_app_and_a_desktop_entry(tmp_path: Path) -> None:
    project = makeProject(tmp_path)

    result = buildApp(project)

    assert result.bundle == project / "dist" / "demo.pyz"
    assert result.bundle.is_file()
    if sys.platform != "win32":  # Windows has no executable bit
        assert result.bundle.stat().st_mode & 0o111
    assert result.bundle.read_bytes().startswith(b"#!")
    with zipfile.ZipFile(result.bundle) as archive:
        names = set(archive.namelist())
    assert {"__main__.py", "_ruo_entry.py", "ruoconfig.py"} <= names
    assert "src/app/index.py" in names
    # The launcher extracts the bundle, then runs the entry.
    assert b"runpy" in zipfile.ZipFile(result.bundle).read("__main__.py")

    entry = result.desktopEntry.read_text()
    assert f"Exec={result.bundle}" in entry
    assert "Icon=" in entry and "favicon.svg" in entry
    assert "Type=Application" in entry


def test_build_options(tmp_path: Path) -> None:
    project = makeProject(tmp_path)
    icon = tmp_path / "icon.png"
    icon.write_bytes(b"png")

    result = buildApp(project, out="out", name="custom", icon=icon)

    assert result.bundle == project / "out" / "custom.pyz"
    assert result.icon == icon
    assert f"Icon={icon}" in result.desktopEntry.read_text()
    assert "Name=custom" in result.desktopEntry.read_text()


def test_build_rejects_a_non_project(tmp_path: Path) -> None:
    with pytest.raises(FileNotFoundError, match="ruoconfig"):
        buildApp(tmp_path)
