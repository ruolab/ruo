"""Tests for the ELUI registry metadata and the add/update/remove lifecycle."""

from __future__ import annotations

import json
from pathlib import Path

import pytest

from elui.registry import REGISTRY, TEMPLATES
from ruo.cli import main
from ruo.registry import (
    MANIFEST,
    addComponent,
    registryItems,
    removeComponent,
    updateComponent,
)


@pytest.mark.parametrize("name", sorted(REGISTRY))
def test_registry_items_are_namespaced_and_backed_by_templates(name: str) -> None:
    item = REGISTRY[name]
    assert name.startswith("elui/")
    assert item.name == name
    assert item.files
    for registryFile in item.files:
        assert Path(registryFile.source).is_file()
        assert not Path(registryFile.target).is_absolute()


def test_registry_is_exposed_through_the_entry_point() -> None:
    items = registryItems()
    assert "elui/button" in items
    assert "elui/icon" in items


def test_registry_dependencies_resolve() -> None:
    items = registryItems()
    for item in REGISTRY.values():
        for dependency in item.registryDependencies:
            assert dependency in items, f"{item.name} depends on unknown {dependency}"


def test_add_update_remove_button(tmp_path: Path) -> None:
    addComponent(["elui/button"], cwd=tmp_path)

    button = tmp_path / "component" / "ui" / "button.py"
    assert button.is_file()
    assert (tmp_path / "utils" / "cn.py").is_file()
    assert (tmp_path / "utils" / "tailwind.py").is_file()
    assert (tmp_path / "style.css").is_file()
    uiInit = (tmp_path / "component" / "ui" / "__init__.py").read_text(encoding="utf-8")
    assert "from .button import Button, buttonVariants" in uiInit

    manifest = json.loads((tmp_path / MANIFEST).read_text(encoding="utf-8"))
    assert "elui/button" in manifest["items"]

    result = updateComponent(["elui/button"], cwd=tmp_path)
    assert button in result.unchanged

    button.write_text("# customized\n", encoding="utf-8")
    result = updateComponent(["elui/button"], cwd=tmp_path)
    assert button in result.skipped
    assert button.read_text(encoding="utf-8") == "# customized\n"

    result = updateComponent(["elui/button"], cwd=tmp_path, force=True)
    assert button in result.updated
    assert button.read_text(encoding="utf-8") != "# customized\n"

    removed = removeComponent(["elui/button"], cwd=tmp_path)
    assert removed == [button]
    assert not button.exists()


def test_cli_add_and_remove_icon(tmp_path: Path, capsys: pytest.CaptureFixture[str]) -> None:
    assert main(["add", "elui/icon", "--cwd", str(tmp_path)]) == 0
    icon = tmp_path / "component" / "ui" / "icons" / "user.py"
    assert icon.is_file()
    assert (tmp_path / "component" / "ui" / "icons" / "__init__.py").is_file()
    assert "Added" in capsys.readouterr().out

    assert main(["update", "elui/icon", "--cwd", str(tmp_path)]) == 0
    assert "Unchanged" in capsys.readouterr().out

    assert main(["remove", "elui/icon", "--cwd", str(tmp_path)]) == 0
    assert not icon.exists()


def test_templates_directory_is_shipped() -> None:
    assert TEMPLATES.is_dir()
    assert (TEMPLATES / "icons" / "__init__.pyt").is_file()
    assert (TEMPLATES / "icons" / "user.pyt").is_file()
