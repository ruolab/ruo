from __future__ import annotations

import hashlib
import json
import types
from pathlib import Path

import pytest

from ruo.cli import main
from ruo.registry import (
    MANIFEST,
    RegistryFile,
    RegistryItem,
    addComponent,
    registryItems,
    removeComponent,
    updateComponent,
)


def test_add_button_recursively_adds_dependencies_and_remove(tmp_path: Path) -> None:
    added = addComponent(["button"], cwd=tmp_path)

    button = tmp_path / "component" / "ui" / "button.py"
    componentInit = tmp_path / "component" / "ui" / "__init__.py"
    assert button.is_file()
    assert (tmp_path / "utils" / "cn.py").is_file()
    assert (tmp_path / "utils" / "renderChildren.py").is_file()
    assert (tmp_path / "utils" / "cva.py").is_file()
    assert added.registryDependencies == ["utils", "cva"]
    assert "from .button import Button, buttonVariants" in componentInit.read_text()
    assert button in added.added

    removed = removeComponent(["button"], cwd=tmp_path)

    assert removed == [button]
    assert not button.exists()
    assert (tmp_path / "utils" / "cn.py").exists(), "shared dependencies stay installed"
    assert "from .button import Button, buttonVariants" not in componentInit.read_text()


def test_add_all_shadcn_style_components_and_form_dependencies(tmp_path: Path) -> None:
    addComponent(
        ["card", "badge", "input", "label", "form", "link", "canvas", "scene", "button"],
        cwd=tmp_path,
    )

    ui = tmp_path / "component" / "ui"
    for name in ("card", "badge", "input", "label", "form", "link", "canvas", "scene", "button"):
        assert (ui / f"{name}.py").is_file()
    init = (ui / "__init__.py").read_text()
    assert "CardAction" in init
    assert "buttonVariants" in init
    assert "badgeVariants" in init
    assert "FormSubmit" in init


def test_existing_files_are_preserved_and_customized_remove_needs_force(tmp_path: Path) -> None:
    component = tmp_path / "component" / "ui" / "button.py"
    component.parent.mkdir(parents=True)
    component.write_text("# user button\n", encoding="utf-8")

    result = addComponent(["button"], cwd=tmp_path)
    assert component in result.skipped
    assert component.read_text(encoding="utf-8") == "# user button\n"

    with pytest.raises(RuntimeError, match="customized file"):
        removeComponent(["button"], cwd=tmp_path)
    removed = removeComponent(["button"], cwd=tmp_path, force=True)
    assert removed == [component]


def test_unknown_component_and_cli(tmp_path: Path, capsys: pytest.CaptureFixture[str]) -> None:
    with pytest.raises(ValueError, match="unknown component"):
        addComponent(["not-a-component"], cwd=tmp_path)

    assert main(["add", "button", "--cwd", str(tmp_path), "--no-deps"]) == 0
    output = capsys.readouterr().out
    assert str(Path("component") / "ui" / "button.py") in output
    assert (tmp_path / "component" / "ui" / "button.py").is_file()

    assert main(["remove", "button", "--cwd", str(tmp_path)]) == 0
    assert not (tmp_path / "component" / "ui" / "button.py").exists()


def test_component_docs_are_generated_from_registry(
    tmp_path: Path, capsys: pytest.CaptureFixture[str]
) -> None:
    from ruo.registry import renderComponentDocs

    docs = renderComponentDocs()
    assert "# Ruo components" in docs
    assert "## button" in docs
    assert "## card" in docs
    assert "`component/ui/button.py`" in docs
    assert "Registry dependencies: `utils`, `cva`" in docs

    output = tmp_path / "COMPONENTS.md"
    assert main(["docs", "--output", str(output)]) == 0
    assert output.read_text(encoding="utf-8") == docs

    assert main(["docs"]) == 0
    assert capsys.readouterr().out.startswith("# Ruo components")


def test_add_records_manifest_and_remove_clears_it(tmp_path: Path) -> None:
    addComponent(["button"], cwd=tmp_path)

    manifest = json.loads((tmp_path / MANIFEST).read_text(encoding="utf-8"))
    assert manifest["version"] == 1
    assert "button" in manifest["items"]
    assert "component/ui/button.py" in manifest["items"]["button"]["files"]

    removeComponent(["button"], cwd=tmp_path)
    manifest = json.loads((tmp_path / MANIFEST).read_text(encoding="utf-8"))
    assert "button" not in manifest["items"]
    assert "utils" in manifest["items"], "shared dependencies stay installed"


def test_update_refreshes_unmodified_files_and_skips_customized(tmp_path: Path) -> None:
    reference = tmp_path / "reference"
    addComponent(["button"], cwd=reference)
    current = (reference / "component" / "ui" / "button.py").read_text(encoding="utf-8")

    project = tmp_path / "project"
    addComponent(["button"], cwd=project)
    button = project / "component" / "ui" / "button.py"

    # Simulate an older install: the file matched the manifest, but not today's template.
    older = "# older button template\n"
    button.write_text(older, encoding="utf-8")
    manifestPath = project / MANIFEST
    manifest = json.loads(manifestPath.read_text(encoding="utf-8"))
    manifest["items"]["button"]["files"]["component/ui/button.py"] = hashlib.sha256(
        older.encode("utf-8")
    ).hexdigest()
    manifestPath.write_text(json.dumps(manifest), encoding="utf-8")

    result = updateComponent(["button"], cwd=project)
    assert button in result.updated
    assert button.read_text(encoding="utf-8") == current

    # A customized file is preserved unless --force is explicit.
    button.write_text("# customized\n", encoding="utf-8")
    result = updateComponent(["button"], cwd=project)
    assert button in result.skipped
    assert button.read_text(encoding="utf-8") == "# customized\n"

    result = updateComponent(["button"], cwd=project, force=True)
    assert button in result.updated
    assert button.read_text(encoding="utf-8") == current


def test_update_requires_an_installed_component(tmp_path: Path) -> None:
    with pytest.raises(ValueError, match="not installed"):
        updateComponent(["button"], cwd=tmp_path)


class _Entry:
    def __init__(self, module: types.SimpleNamespace) -> None:
        self.module = module

    def load(self) -> types.SimpleNamespace:
        return self.module


def test_external_registry_items_are_discovered_and_added(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    templates = tmp_path / "templates"
    templates.mkdir()
    (templates / "hello.pyt").write_text("HELLO = 1\n", encoding="utf-8")
    module = types.SimpleNamespace(
        REGISTRY={
            "demo/hello": RegistryItem(
                "demo/hello",
                "External hello.",
                (RegistryFile(str(templates / "hello.pyt"), "component/ui/hello.py"),),
                exports=("Hello",),
            )
        }
    )
    monkeypatch.setattr(
        "ruo.registry.entry_points", lambda group: [_Entry(module)] if group else []
    )

    assert "demo/hello" in registryItems()

    project = tmp_path / "project"
    addComponent(["demo/hello"], cwd=project)
    assert (project / "component" / "ui" / "hello.py").read_text(encoding="utf-8") == "HELLO = 1\n"
    uiInit = (project / "component" / "ui" / "__init__.py").read_text(encoding="utf-8")
    assert "from .hello import Hello" in uiInit

    removed = removeComponent(["demo/hello"], cwd=project)
    assert removed == [project / "component" / "ui" / "hello.py"]
