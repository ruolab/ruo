"""Tests for the JSX import hook."""

from __future__ import annotations

import importlib
import sys
from pathlib import Path

import pytest

from ruo_lang import JsxFinder, install, uninstall

MODULE_SOURCE = """\
name = "World"


def el(component, **props):
    return component(**props)


def View(**props):
    return ("View", props)


def App():
    return <View>Hello {name}</View>
"""


def test_import_hook(tmp_path: Path) -> None:
    module_path = tmp_path / "jsx_app.py"
    module_path.write_text(MODULE_SOURCE, encoding="utf-8")

    finder = install([tmp_path])
    sys.path.insert(0, str(tmp_path))
    try:
        module = importlib.import_module("jsx_app")
        assert module.App() == ("View", {"children": ["Hello ", "World"]})
    finally:
        sys.path.remove(str(tmp_path))
        uninstall(finder)
        sys.modules.pop("jsx_app", None)


def test_install_is_idempotent(tmp_path: Path) -> None:
    finder = install([tmp_path])
    try:
        assert install([tmp_path]) is finder
        assert [item for item in sys.meta_path if isinstance(item, JsxFinder)] == [finder]
    finally:
        uninstall(finder)


def test_import_hook_is_scoped_to_roots(tmp_path: Path) -> None:
    module_path = tmp_path / "plain_app.py"
    module_path.write_text("VALUE = 1\n", encoding="utf-8")

    finder = install([tmp_path / "elsewhere"])
    sys.path.insert(0, str(tmp_path))
    try:
        module = importlib.import_module("plain_app")
        assert module.VALUE == 1
    finally:
        sys.path.remove(str(tmp_path))
        uninstall(finder)
        sys.modules.pop("plain_app", None)


def test_static_import_loads_assets_relative_to_the_module(tmp_path: Path) -> None:
    (tmp_path / "global.css").write_text(".card { padding: 8px; }\n", encoding="utf-8")
    (tmp_path / "icon.svg").write_text("<svg xmlns='http://www.w3.org/2000/svg'/>")
    (tmp_path / "screen.py").write_text(
        'from "../global.css" import styles\n'
        if False
        else 'from "global.css" import styles\nfrom "./icon.svg" import icon\n',
        encoding="utf-8",
    )

    finder = install([tmp_path])
    sys.path.insert(0, str(tmp_path))
    try:
        module = importlib.import_module("screen")
        assert len(module.styles.rules) == 1
        assert module.icon.strip().startswith("<svg")
    finally:
        sys.path.remove(str(tmp_path))
        uninstall(finder)
        sys.modules.pop("screen", None)


def test_static_import_cannot_escape_the_project(tmp_path: Path) -> None:
    project = tmp_path / "project"
    project.mkdir()
    (tmp_path / "outside.css").write_text("", encoding="utf-8")
    app = project / "app"
    app.mkdir()
    (app / "screen.py").write_text('from "../../outside.css" import styles\n', encoding="utf-8")
    (project / "ok.css").write_text(".x { color: red; }\n", encoding="utf-8")
    (app / "nested.py").write_text('from "../ok.css" import styles\n', encoding="utf-8")

    finder = install([project])
    sys.path.insert(0, str(project))
    try:
        nested = importlib.import_module("app.nested")
        assert len(nested.styles.rules) == 1
        with pytest.raises(ValueError, match="escapes"):
            importlib.import_module("app.screen")
    finally:
        sys.path.remove(str(project))
        uninstall(finder)
        sys.modules.pop("app.nested", None)


def test_json_imports_whole_value_or_one_key(tmp_path: Path) -> None:
    (tmp_path / "data.json").write_text('{"users": ["a", "b"], "count": 2}')
    (tmp_path / "module.py").write_text(
        'import "data.json" as data\nfrom "data.json" import users, count\n',
        encoding="utf-8",
    )

    finder = install([tmp_path])
    sys.path.insert(0, str(tmp_path))
    try:
        module = importlib.import_module("module")
        assert module.data == {"users": ["a", "b"], "count": 2}
        assert module.users == ["a", "b"]
        assert module.count == 2
    finally:
        sys.path.remove(str(tmp_path))
        uninstall(finder)
        sys.modules.pop("module", None)


def test_named_import_of_a_non_json_asset_is_rejected(tmp_path: Path) -> None:
    (tmp_path / "photo.png").write_bytes(b"png")
    (tmp_path / "module.py").write_text('from "photo.png" import photo\n', encoding="utf-8")

    finder = install([tmp_path])
    sys.path.insert(0, str(tmp_path))
    try:
        with pytest.raises(ValueError, match="only JSON"):
            importlib.import_module("module")
    finally:
        sys.path.remove(str(tmp_path))
        uninstall(finder)
        sys.modules.pop("module", None)


def test_global_css_import_registers_app_styles(tmp_path: Path) -> None:
    from ruo.css import clearGlobalStylesheets, globalStylesheets
    from ruo.runtime import Root
    from ruo_test import HeadlessBackend

    clearGlobalStylesheets()
    (tmp_path / "global.css").write_text(".title { color: red; }\n")
    (tmp_path / "module.py").write_text('import "./global.css"\n', encoding="utf-8")

    finder = install([tmp_path])
    sys.path.insert(0, str(tmp_path))
    try:
        importlib.import_module("module")
        assert len(globalStylesheets()) == 1
        # A root created afterwards picks the imported CSS up, like Vite.
        backend = HeadlessBackend()
        root = Root(backend, backend.createRoot())
        assert root.styles.rules
    finally:
        sys.path.remove(str(tmp_path))
        uninstall(finder)
        sys.modules.pop("module", None)
        clearGlobalStylesheets()


def test_aliases_dotted_names_and_python_imports(tmp_path: Path) -> None:
    project = tmp_path / "project"
    (project / "src" / "app").mkdir(parents=True)
    (project / "src" / "global.css").write_text(".x { color: red; }\n")
    (project / "src" / "app" / "screen.py").write_text(
        "from ruo import Text\n\n\ndef Home():\n    return Text(children=['home'])\n"
    )
    # A module at the project root: dotted names resolve from there.
    (project / "boot.py").write_text(
        'import "@/global.css" as styles\nfrom "src.app.screen" import Home\n',
        encoding="utf-8",
    )

    from ruo.config import setAliases

    setAliases({"@": "src"})
    finder = install([project])
    sys.path.insert(0, str(project))
    try:
        module = importlib.import_module("boot")
        assert len(module.styles.rules) == 1
        # A dotted name maps to app/screen.py and the key to its attribute.
        assert module.Home.__name__ == "Home"
    finally:
        sys.path.remove(str(project))
        uninstall(finder)
        sys.modules.pop("boot", None)
        setAliases({})


def test_glob_static_imports(tmp_path: Path) -> None:
    from ruo.css import clearGlobalStylesheets, globalStylesheets

    clearGlobalStylesheets()
    (tmp_path / "styles").mkdir()
    (tmp_path / "styles" / "a.css").write_text(".a { color: red; }\n")
    (tmp_path / "styles" / "b.css").write_text(".b { color: blue; }\n")
    (tmp_path / "one.json").write_text('{"x": 1}')
    (tmp_path / "two.json").write_text('{"x": 2}')
    (tmp_path / "module.py").write_text(
        'import "./styles/*.css"\nimport "*.json" as data\n', encoding="utf-8"
    )

    finder = install([tmp_path])
    sys.path.insert(0, str(tmp_path))
    try:
        module = importlib.import_module("module")
        assert len(globalStylesheets()) == 2
        assert module.data == [{"x": 1}, {"x": 2}]
    finally:
        sys.path.remove(str(tmp_path))
        uninstall(finder)
        sys.modules.pop("module", None)
        clearGlobalStylesheets()
