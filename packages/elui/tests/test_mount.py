"""Mount ELUI components in a real (headless) Ruo tree."""

from __future__ import annotations

import importlib
import sys
from collections.abc import Iterator
from pathlib import Path
from types import ModuleType
from typing import Any

import pytest
from ruo_test import HeadlessBackend, toDict

from ruo import Root, Text
from ruo.element import Element
from ruo.layout import Size
from ruo.registry import addComponent
from ruo_lang.import_hook import install, uninstall


@pytest.fixture
def ui(tmp_path: Path) -> Iterator[ModuleType]:
    addComponent(["elui/item", "elui/button-group", "elui/native-select"], cwd=tmp_path)
    finder = install([tmp_path])
    sys.path.insert(0, str(tmp_path))
    try:
        yield importlib.import_module("component.ui")
    finally:
        sys.path.remove(str(tmp_path))
        uninstall(finder)
        for name in [n for n in sys.modules if n.split(".")[0] in {"component", "utils"}]:
            del sys.modules[name]


def _render(element: Element) -> dict[str, Any]:
    backend = HeadlessBackend()
    container = backend.createRoot()
    root = Root(backend, container, size=Size(320, 200))
    root.render(element)
    return toDict(container)


def _classes(tree: Any) -> list[str]:
    found: list[str] = []
    if isinstance(tree, dict):
        className = tree.get("props", {}).get("className")
        if isinstance(className, str):
            found.append(className)
        for child in tree.get("children", []):
            found.extend(_classes(child))
    return found


def test_item_mounts(ui: ModuleType) -> None:
    tree = _render(
        ui.Item(
            children=[
                ui.ItemContent(
                    children=[ui.ItemTitle(children="Title"), ui.ItemDescription(children="Text")]
                ),
                ui.ItemActions(children=Text(children="Go")),
            ],
            variant="outline",
        )
    )
    assert any("border-border" in name for name in _classes(tree))


def test_button_group_joins_its_children(ui: ModuleType) -> None:
    from ruo import View

    tree = _render(
        ui.ButtonGroup(
            children=[
                View(className="rounded-md border"),
                View(className="rounded-md border"),
                View(className="rounded-md border"),
            ]
        )
    )
    classes = _classes(tree)
    assert any("rounded-r-none" in name for name in classes)
    assert any("rounded-none border-l-0" in name for name in classes)
    assert any("rounded-l-none border-l-0" in name for name in classes)


def test_native_select_mounts(ui: ModuleType) -> None:
    tree = _render(ui.NativeSelect(options=[("One", 1), ("Two", 2)], value="Two"))
    assert "Two" in str(tree)
