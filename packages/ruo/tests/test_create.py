"""Tests for the application scaffolder."""

from __future__ import annotations

from pathlib import Path

import pytest

from ruo.cli import main
from ruo.create import createApp


def test_create_app(tmp_path: Path) -> None:
    directory = createApp(tmp_path / "demo")
    assert (directory / "pyproject.toml").read_text().startswith('[project]\nname = "demo"')
    assert (directory / "src" / "global.css").is_file()
    assert (directory / "src" / "app" / "index.py").is_file()
    assert (directory / "src" / "app" / "about.py").is_file()
    assert (directory / "src" / "app" / "layout.py").is_file()
    assert "src/app/index.py" in (directory / "README.md").read_text()


def test_create_app_in_existing_empty_directory(tmp_path: Path) -> None:
    target = tmp_path / "demo"
    target.mkdir()
    assert createApp(target) == target


def test_refuses_non_empty_directory(tmp_path: Path) -> None:
    target = tmp_path / "demo"
    target.mkdir()
    (target / "keep.txt").write_text("user work")
    with pytest.raises(FileExistsError):
        createApp(target)
    assert (target / "keep.txt").read_text() == "user work"


def test_refuses_file_target(tmp_path: Path) -> None:
    target = tmp_path / "demo"
    target.write_text("x")
    with pytest.raises(FileExistsError):
        createApp(target)


def test_invalid_name(tmp_path: Path) -> None:
    with pytest.raises(ValueError):
        createApp(tmp_path / "demo", name="bad name")


def test_template_apps_are_valid_jsx(tmp_path: Path) -> None:
    pytest.importorskip("ruo_lang")
    from ruo_lang.transform import transform

    directory = createApp(tmp_path / "demo")
    for path in sorted((directory / "src" / "app").rglob("*.py")):
        source = path.read_text()
        compile(transform(source, str(path)), str(path), "exec")


def test_cli_create(tmp_path: Path, capsys: pytest.CaptureFixture[str]) -> None:
    main(["new", str(tmp_path / "demo")])
    output = capsys.readouterr().out
    assert "Created" in output
    assert "ruo start" in output
    assert (tmp_path / "demo" / "src" / "app" / "index.py").is_file()


def test_init_adds_missing_files_without_overwriting(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    existing = tmp_path / "pyproject.toml"
    existing.write_text("[project]\nname = 'keep'\n")
    monkeypatch.chdir(tmp_path)

    main(["init"])

    assert existing.read_text() == "[project]\nname = 'keep'\n"
    assert (tmp_path / "src" / "app" / "index.py").is_file()
    assert (tmp_path / "ruoconfig.py").is_file()


def test_new_asks_for_the_project_name(tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> None:
    monkeypatch.chdir(tmp_path)
    monkeypatch.setattr("sys.stdin.isatty", lambda: True, raising=False)
    monkeypatch.setattr("builtins.input", lambda prompt="": "asked-app")

    main(["new"])

    assert (tmp_path / "asked-app" / "src" / "app" / "index.py").is_file()


def test_new_without_a_name_outside_a_terminal_fails(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    monkeypatch.chdir(tmp_path)
    monkeypatch.setattr("sys.stdin.isatty", lambda: False, raising=False)

    assert main(["new"]) == 1
