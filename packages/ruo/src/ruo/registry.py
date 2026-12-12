"""Shadcn-style `ruo add` + `ruo remove` + `ruo update` component registry."""

from __future__ import annotations

import hashlib
import json
from collections.abc import Sequence
from dataclasses import dataclass, field
from importlib.metadata import entry_points
from pathlib import Path

__all__ = [
    "MANIFEST",
    "REGISTRY",
    "RegistryFile",
    "RegistryItem",
    "UpdateResult",
    "addComponent",
    "registryItems",
    "removeComponent",
    "renderComponentDocs",
    "updateComponent",
]

#: Manifest tracking installed registry items and the hash of their files.
MANIFEST = ".ruo/registry.json"

#: Entry point group through which packages expose extra registry items.
REGISTRY_ENTRY_POINT = "ruo.registries"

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
    exports: tuple[str, ...] = ()
    #: Module re-exported through ``component/ui/__init__.py`` (defaults to the
    #: stem of the first target file).
    module: str = ""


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


def registryItems() -> dict[str, RegistryItem]:
    """Return built-in items merged with registries exposed by installed packages.

    A package exposes a registry through the ``ruo.registries`` entry point
    group. The entry point must resolve to a module with a ``REGISTRY`` mapping
    of namespaced names (``"elUI/button"``) to :class:`RegistryItem` values.
    """
    items = dict(REGISTRY)
    for entry in entry_points(group=REGISTRY_ENTRY_POINT):
        module = entry.load()
        registry = getattr(module, "REGISTRY", None)
        if isinstance(registry, dict):
            items.update(registry)
    return items


@dataclass
class AddResult:
    """What `addComponent` added + external packages required."""

    added: list[Path] = field(default_factory=list)
    skipped: list[Path] = field(default_factory=list)
    dependencies: list[str] = field(default_factory=list)
    devDependencies: list[str] = field(default_factory=list)
    registryDependencies: list[str] = field(default_factory=list)


@dataclass
class UpdateResult:
    """What `updateComponent` changed, skipped or restored."""

    updated: list[Path] = field(default_factory=list)
    added: list[Path] = field(default_factory=list)
    unchanged: list[Path] = field(default_factory=list)
    skipped: list[Path] = field(default_factory=list)
    missing: list[Path] = field(default_factory=list)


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


def _exportInfo(name: str, item: RegistryItem) -> tuple[str, tuple[str, ...]] | None:
    """Module + exported names for a registry item.

    Built-in items keep their historical mapping; external items declare
    ``exports`` and the module is the stem of their first target file.
    """
    exportInfo = _COMPONENT_EXPORTS.get(name)
    if exportInfo is not None:
        return exportInfo
    if item.exports and item.files:
        return item.module or Path(item.files[0].target).stem, item.exports
    return None


def _addComponentExport(project: Path, name: str, item: RegistryItem) -> None:
    exportInfo = _exportInfo(name, item)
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


def _removeComponentExport(project: Path, name: str, item: RegistryItem) -> None:
    exportInfo = _exportInfo(name, item)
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
    path = Path(source)
    if not path.is_absolute():
        path = _TEMPLATES / source
    return path.read_text(encoding="utf-8")


def _hashContent(content: str) -> str:
    return hashlib.sha256(content.encode("utf-8")).hexdigest()


def _readManifest(project: Path) -> dict[str, dict[str, str]]:
    path = project / MANIFEST
    if not path.exists():
        return {}
    try:
        data = json.loads(path.read_text(encoding="utf-8"))
    except (OSError, json.JSONDecodeError):
        return {}
    items = data.get("items") if isinstance(data, dict) else None
    if not isinstance(items, dict):
        return {}
    manifest: dict[str, dict[str, str]] = {}
    for name, entry in items.items():
        files = entry.get("files") if isinstance(entry, dict) else None
        if isinstance(name, str) and isinstance(files, dict):
            manifest[name] = {str(target): str(digest) for target, digest in files.items()}
    return manifest


def _writeManifest(project: Path, manifest: dict[str, dict[str, str]]) -> None:
    path = project / MANIFEST
    if not manifest:
        path.unlink(missing_ok=True)
        if path.parent.exists() and not any(path.parent.iterdir()):
            path.parent.rmdir()
        return
    path.parent.mkdir(parents=True, exist_ok=True)
    payload = {
        "version": 1,
        "items": {
            name: {"files": dict(sorted(files.items()))} for name, files in sorted(manifest.items())
        },
    }
    path.write_text(json.dumps(payload, indent=2, sort_keys=True) + "\n", encoding="utf-8")


def _validateName(name: str) -> RegistryItem:
    item = registryItems().get(name)
    if item is None:
        known = ", ".join(sorted(registryItems()))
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
    manifest = _readManifest(project)
    manifestDirty = False
    visiting: set[str] = set()
    done: set[str] = set()

    def visit(name: str) -> None:
        nonlocal manifestDirty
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
        for registryFile in item.files:
            target = project / registryFile.target
            if target.exists() and not force:
                result.skipped.append(target)
                # Existing content is preserved. `force=True` is explicit overwrite.
                continue
            if dryRun:
                result.added.append(target)
                continue
            content = _renderedSource(registryFile.source)
            target.parent.mkdir(parents=True, exist_ok=True)
            target.write_text(content, encoding="utf-8")
            if target.suffix == ".py":
                _ensurePackage(target.parent, result.added)
                # `utils/` + `component/` root package files.
                if target.parent.name == "ui":
                    _ensurePackage(target.parent.parent, result.added)
            manifest.setdefault(item.name, {})[registryFile.target] = _hashContent(content)
            manifestDirty = True
            result.added.append(target)
        if not dryRun:
            _addComponentExport(project, item.name, item)
        visiting.remove(name)
        done.add(name)

    for name in names:
        visit(name)
    if not dryRun and manifestDirty:
        _writeManifest(project, manifest)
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
    manifest = _readManifest(project)
    removed: list[Path] = []
    for name in names:
        item = _validateName(name)
        recorded = manifest.get(name, {})
        for registryFile in item.files:
            target = project / registryFile.target
            if not target.exists():
                continue
            current = target.read_text(encoding="utf-8")
            digest = recorded.get(registryFile.target)
            customized = (
                _hashContent(current) != digest
                if digest is not None
                else current != _renderedSource(registryFile.source)
            )
            if not force and customized:
                raise RuntimeError(f"refusing to remove customized file without force: {target}")
            removed.append(target)
            if not dryRun:
                target.unlink()
        if not dryRun:
            _removeComponentExport(project, name, item)
            manifest.pop(name, None)
    if not dryRun:
        _writeManifest(project, manifest)
    return removed


def updateComponent(
    names: Sequence[str] | None = None,
    *,
    cwd: str | Path = ".",
    force: bool = False,
    dryRun: bool = False,
) -> UpdateResult:
    """Update copied registry files to their latest template.

    Only files recorded in the manifest are touched. A file whose content still
    matches the manifest is updated in place; a customized file is skipped
    unless `force=True`. Files added to the registry item since installation
    are copied too. Files recorded but deleted are reported as missing (and
    restored with `force=True`).
    """
    project = Path(cwd)
    manifest = _readManifest(project)
    result = UpdateResult()
    selected = list(names) if names else list(manifest)
    for name in selected:
        if name not in manifest:
            raise ValueError(f"component {name!r} is not installed; use `ruo add {name}`")
        try:
            item = _validateName(name)
        except ValueError:
            if names:
                raise
            continue
        recorded = manifest[name]
        for registryFile in item.files:
            target = project / registryFile.target
            content = _renderedSource(registryFile.source)
            digest = recorded.get(registryFile.target)
            if not target.exists():
                if digest is None or force:
                    if dryRun:
                        result.added.append(target)
                        continue
                    target.parent.mkdir(parents=True, exist_ok=True)
                    if target.suffix == ".py":
                        _ensurePackage(target.parent, result.added)
                        if target.parent.name == "ui":
                            _ensurePackage(target.parent.parent, result.added)
                    target.write_text(content, encoding="utf-8")
                    recorded[registryFile.target] = _hashContent(content)
                    result.added.append(target)
                else:
                    result.missing.append(target)
                continue
            current = target.read_text(encoding="utf-8")
            currentHash = _hashContent(current)
            if not force:
                if digest is not None and currentHash != digest:
                    result.skipped.append(target)
                    continue
                if digest is None and currentHash != _hashContent(content):
                    result.skipped.append(target)
                    continue
            if current == content:
                recorded[registryFile.target] = currentHash
                result.unchanged.append(target)
                continue
            if dryRun:
                result.updated.append(target)
                continue
            target.write_text(content, encoding="utf-8")
            recorded[registryFile.target] = _hashContent(content)
            result.updated.append(target)
    if not dryRun:
        _writeManifest(project, manifest)
    return result


def renderComponentDocs() -> str:
    """Markdown docs generated from registry component metadata + templates."""
    items = registryItems()
    lines = ["# Ruo components", ""]
    for name in sorted(items):
        item = items[name]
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
