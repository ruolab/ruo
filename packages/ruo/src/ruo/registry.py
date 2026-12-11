"""Shadcn-style `ruo add` + `ruo remove` component registry."""

from __future__ import annotations

from collections.abc import Sequence
from dataclasses import dataclass, field
from pathlib import Path

__all__ = [
    "REGISTRY",
    "RegistryFile",
    "RegistryItem",
    "addComponent",
    "removeComponent",
    "renderComponentDocs",
]

_TEMPLATES = Path(__file__).parent / "registry_templates"

_COMPONENT_EXPORTS: dict[str, tuple[str, tuple[str, ...]]] = {
    "button": ("button", ("Button", "buttonVariants")),
    "card": (
        "card",
        (
            "Card",
            "CardHeader",
            "CardTitle",
            "CardDescription",
            "CardContent",
            "CardFooter",
            "CardAction",
        ),
    ),
    "badge": ("badge", ("Badge", "badgeVariants")),
    "input": ("input", ("Input",)),
    "label": ("label", ("Label",)),
    "form": (
        "form",
        ("Form", "FormField", "FormItem", "FormMessage", "FormControl", "FormSubmit"),
    ),
    "link": ("link", ("Link",)),
    "canvas": ("canvas", ("Canvas",)),
    "scene": ("scene", ("Scene",)),
}


@dataclass(frozen=True)
class RegistryFile:
    """One template + destination pair."""

    source: str
    target: str


@dataclass(frozen=True)
class RegistryItem:
    """A registry component + internal/external dependencies."""

    name: str
    description: str
    files: tuple[RegistryFile, ...]
    registryDependencies: tuple[str, ...] = ()
    dependencies: tuple[str, ...] = ()
    devDependencies: tuple[str, ...] = ()


def _component(name: str, *, target: str | None = None) -> RegistryFile:
    return RegistryFile(f"{name}.pyt", target or f"component/ui/{name}.py")


REGISTRY: dict[str, RegistryItem] = {
    "button": RegistryItem(
        "button",
        "Button with shadcn variants + sizes.",
        (_component("button"),),
        registryDependencies=("utils", "cva"),
    ),
    "card": RegistryItem(
        "card",
        "Card + header + title + description + content + footer + action.",
        (_component("card"),),
        registryDependencies=("utils",),
    ),
    "badge": RegistryItem(
        "badge",
        "Badge with shadcn variants.",
        (_component("badge"),),
        registryDependencies=("utils",),
    ),
    "input": RegistryItem(
        "input",
        "Input primitive.",
        (_component("input"),),
        registryDependencies=("utils",),
    ),
    "label": RegistryItem(
        "label",
        "Label primitive.",
        (_component("label"),),
        registryDependencies=("utils",),
    ),
    "form": RegistryItem(
        "form",
        "Form + fields + submit.",
        (_component("form"),),
        registryDependencies=("utils", "button", "label", "input"),
    ),
    "link": RegistryItem(
        "link",
        "Link primitive.",
        (_component("link"),),
        registryDependencies=("utils",),
    ),
    "canvas": RegistryItem(
        "canvas",
        "Vector Canvas primitive.",
        (_component("canvas"),),
    ),
    "scene": RegistryItem(
        "scene",
        "Minimal 3D Scene primitive.",
        (_component("scene"),),
    ),
    "utils": RegistryItem(
        "utils",
        "cn + clsx + twMerge + renderChildren.",
        (
            RegistryFile("cn.pyt", "utils/cn.py"),
            RegistryFile("render_children.pyt", "utils/renderChildren.py"),
        ),
    ),
    "cva": RegistryItem(
        "cva",
        "class-variance-authority-style `cva`.",
        (RegistryFile("cva.pyt", "utils/cva.py"),),
        registryDependencies=("utils",),
    ),
    "tailwind": RegistryItem(
        "tailwind",
        "Renderer-compatible Tailwind utility subset.",
        (RegistryFile("tailwind.pyt", "utils/tailwind.py"),),
    ),
    "styles": RegistryItem(
        "styles",
        "shadcn-style `style.css`.",
        (RegistryFile("style.css.t", "style.css"),),
    ),
}


@dataclass
class AddResult:
    """What `addComponent` added + external packages required."""

    added: list[Path] = field(default_factory=list)
    skipped: list[Path] = field(default_factory=list)
    dependencies: list[str] = field(default_factory=list)
    devDependencies: list[str] = field(default_factory=list)
    registryDependencies: list[str] = field(default_factory=list)


def _appendUnique(values: list[str], additions: Sequence[str]) -> None:
    for value in additions:
        if value not in values:
            values.append(value)


def _ensurePackage(directory: Path, created: list[Path] | None = None) -> None:
    directory.mkdir(parents=True, exist_ok=True)
    init = directory / "__init__.py"
    if not init.exists():
        init.write_text("", encoding="utf-8")
        if created is not None:
            created.append(init)


def _appendUniqueLine(path: Path, line: str) -> None:
    current = path.read_text(encoding="utf-8") if path.exists() else ""
    if line in current.splitlines():
        return
    separator = "" if not current or current.endswith("\n") else "\n"
    path.write_text(current + separator + line + "\n", encoding="utf-8")


def _addComponentExport(project: Path, name: str) -> None:
    exportInfo = _COMPONENT_EXPORTS.get(name)
    if exportInfo is None:
        return
    module, exports = exportInfo
    line = f"from .{module} import {', '.join(exports)}"
    uiInit = project / "component" / "ui" / "__init__.py"
    componentInit = project / "component" / "__init__.py"
    _ensurePackage(uiInit.parent)
    _ensurePackage(componentInit.parent)
    _appendUniqueLine(uiInit, line)
    _appendUniqueLine(componentInit, "from component.ui import *")
    # Re-export through `component` as well as `component.ui`.
    _appendUniqueLine(componentInit, "from component.ui import *")


def _removeComponentExport(project: Path, name: str) -> None:
    exportInfo = _COMPONENT_EXPORTS.get(name)
    if exportInfo is None:
        return
    module, exports = exportInfo
    line = f"from .{module} import {', '.join(exports)}"
    uiInit = project / "component" / "ui" / "__init__.py"
    if not uiInit.exists():
        return
    lines = uiInit.read_text(encoding="utf-8").splitlines()
    uiInit.write_text(
        "\n".join(existing for existing in lines if existing != line) + "\n",
        encoding="utf-8",
    )


def _renderedSource(source: str) -> str:
    return (_TEMPLATES / source).read_text(encoding="utf-8")


def _validateName(name: str) -> RegistryItem:
    item = REGISTRY.get(name)
    if item is None:
        known = ", ".join(sorted(REGISTRY))
        raise ValueError(f"unknown component {name!r}; known: {known}")
    return item


def addComponent(
    names: Sequence[str],
    *,
    cwd: str | Path = ".",
    force: bool = False,
    noDeps: bool = False,
    dryRun: bool = False,
) -> AddResult:
    """Add registry items + recursively add `registryDependencies`.

    Existing files are never overwritten unless `force=True`. `noDeps=True`
    adds only requested items. External packages are returned + printed by CLI;
    Ruo reimplemented shadcn `cn`, `clsx`, `twMerge`, `cva`, `Slot` fallback
    wrappers need no mandatory external package.
    """
    project = Path(cwd)
    result = AddResult()
    visiting: set[str] = set()
    done: set[str] = set()

    def visit(name: str) -> None:
        if name in done:
            return
        if name in visiting:
            raise ValueError(f"cyclic registry dependency: {name}")
        item = _validateName(name)
        visiting.add(name)
        if not noDeps:
            for dependency in item.registryDependencies:
                visit(dependency)
            _appendUnique(result.registryDependencies, list(item.registryDependencies))
        _appendUnique(result.dependencies, list(item.dependencies))
        _appendUnique(result.devDependencies, list(item.devDependencies))
        componentName = item.name
        for registryFile in item.files:
            target = project / registryFile.target
            if target.exists() and not force:
                result.skipped.append(target)
                # Existing content is preserved. `force=True` is explicit overwrite.
                continue
            if dryRun:
                result.added.append(target)
                continue
            target.parent.mkdir(parents=True, exist_ok=True)
            if target.suffix == ".py":
                _ensurePackage(target.parent, result.added)
                # `utils/` + `component/` root package files.
                if target.parent.name == "ui":
                    _ensurePackage(target.parent.parent, result.added)
            target.write_text(_renderedSource(registryFile.source), encoding="utf-8")
            result.added.append(target)
        if not dryRun:
            _addComponentExport(project, componentName)
        visiting.remove(name)
        done.add(name)

    for name in names:
        visit(name)
    return result


def removeComponent(
    names: Sequence[str],
    *,
    cwd: str | Path = ".",
    force: bool = False,
    dryRun: bool = False,
) -> list[Path]:
    """Remove files belonging exactly to *names*; keep shared `utils` + `styles`.

    A customized file is retained unless `force=True`. Removing a component
    does not recursively delete `registryDependencies`, because other components
    may still use them.
    """
    project = Path(cwd)
    removed: list[Path] = []
    for name in names:
        item = _validateName(name)
        for registryFile in item.files:
            target = project / registryFile.target
            if not target.exists():
                continue
            if not force and target.read_text(encoding="utf-8") != _renderedSource(
                registryFile.source
            ):
                raise RuntimeError(f"refusing to remove customized file without force: {target}")
            removed.append(target)
            if not dryRun:
                target.unlink()
        if not dryRun:
            _removeComponentExport(project, name)
    return removed


def renderComponentDocs() -> str:
    """Markdown docs generated from registry component metadata + templates."""
    lines = ["# Ruo components", ""]
    for name in sorted(REGISTRY):
        item = REGISTRY[name]
        lines.extend([f"## {name}", "", item.description, ""])
        if item.registryDependencies:
            dependencies = ", ".join(f"`{dependency}`" for dependency in item.registryDependencies)
            lines.extend([f"Registry dependencies: {dependencies}", ""])
        if item.dependencies:
            dependencies = ", ".join(f"`{dependency}`" for dependency in item.dependencies)
            lines.extend([f"Dependencies: {dependencies}", ""])
        for registryFile in item.files:
            lines.append(f"- `{registryFile.target}`")
        lines.append("")
    return "\n".join(lines).rstrip() + "\n"
