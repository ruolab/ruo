from __future__ import annotations

from pathlib import Path

import pytest

from ruo.cli import main
from ruo.registry import addComponent, removeComponent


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
