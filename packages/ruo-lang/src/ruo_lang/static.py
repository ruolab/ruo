"""Static asset imports for JSX-enabled modules.

``import "global.css"`` or ``from "data.json" import key`` (rewritten by the
JSX transform to ``__ruo_static__(...)`` calls) load files relative to the
importing module, like static imports in JS frameworks.
"""

from __future__ import annotations

import hashlib
import json
import sys
import types
from collections.abc import Callable, Mapping
from functools import partial
from pathlib import Path
from typing import Any

__all__ = ["loadStatic", "resolveStaticPath", "staticLoader"]


def _aliases() -> Mapping[str, str]:
    """The project aliases (``{"@": "src"}``), if any are configured."""
    try:
        from ruo.config import configuredAliases
    except ImportError:
        return {}
    return configuredAliases()


def resolveStaticPath(
    name: str,
    base: str | Path = ".",
    root: str | Path | None = None,
    aliases: Mapping[str, str] | None = None,
) -> Path:
    """The file behind a static import name.

    - aliases rewrite a prefix: ``"@/global.css"`` with ``{"@": "src"}``
      becomes ``src/global.css``;
    - a dotted module name maps to a path: ``"app.screen"`` is
      ``app/screen.py`` (or ``app/screen``, or ``app/screen/index.py``);
    - anything else is a plain relative path.
    """
    baseDir = Path(base).resolve()
    limit = Path(root).resolve() if root is not None else baseDir
    text = name
    aliased = False
    table = dict(aliases) if aliases is not None else dict(_aliases())
    for prefix in sorted(table, key=len, reverse=True):
        if text == prefix:
            text = table[prefix]
            aliased = True
            break
        if text.startswith(prefix + "/"):
            text = table[prefix].rstrip("/") + text[len(prefix) :]
            aliased = True
            break
    # Alias targets are relative to the project root ("@" -> "src"), plain
    # paths to the importing module.
    origin = limit if aliased else baseDir
    candidate = (origin / text).resolve()
    if candidate != limit and limit not in candidate.parents:
        raise ValueError(f"static import escapes the project: {name}")
    if candidate.is_file():
        return candidate
    if "/" not in text and "." in text.strip("."):
        dotted = (origin / Path(*text.split("."))).resolve()
        for option in (dotted, dotted.with_suffix(".py"), dotted / "index.py"):
            if option.is_file():
                return option
    raise FileNotFoundError(f"static import not found: {name}")


def _loadModule(target: Path, root: Path) -> types.ModuleType:
    """Execute a Python file like an imported module (JSX included)."""
    from ruo_lang.import_hook import JsxLoader

    digest = hashlib.md5(str(target).encode()).hexdigest()[:10]
    moduleName = f"_ruo_static_{target.stem}_{digest}"
    existing = sys.modules.get(moduleName)
    if existing is not None:
        return existing
    module = types.ModuleType(moduleName)
    module.__file__ = str(target)
    module.__package__ = ""
    JsxLoader(str(target), str(root)).exec_module(module)
    sys.modules[moduleName] = module
    return module


_GLOB = ("*", "?", "[")


def _aliasTarget(
    name: str,
    baseDir: Path,
    limit: Path,
    aliases: Mapping[str, str] | None,
) -> tuple[str, Path]:
    """The aliased import text and the directory it resolves from."""
    text = name
    aliased = False
    table = dict(aliases) if aliases is not None else dict(_aliases())
    for prefix in sorted(table, key=len, reverse=True):
        if text == prefix:
            text = table[prefix]
            aliased = True
            break
        if text.startswith(prefix + "/"):
            text = table[prefix].rstrip("/") + text[len(prefix) :]
            aliased = True
            break
    # Alias targets are relative to the project root ("@" -> "src"), plain
    # paths to the importing module.
    return text, (limit if aliased else baseDir)


def _loadFile(target: Path, key: str | None, limit: Path) -> Any:
    """Load one resolved static file."""
    suffix = target.suffix.lower()
    if key is not None and suffix not in (".json", ".css", ".svg", ".py"):
        raise ValueError(
            f"{target.name}: only JSON, CSS, SVG and Python files can be imported by name, "
            f'use import "{target.name}" as {key}'
        )
    if suffix == ".css":
        from ruo.css import expandCssImports, registerGlobalStylesheet, stylesheetFromCss

        text = target.read_text(encoding="utf-8")
        base = str(target.parent)
        sheet = stylesheetFromCss(text, base=base)
        # Importing CSS applies it, like Vite; the source text goes to the
        # browser (imports expanded) so its cascade keeps working.
        registerGlobalStylesheet(sheet, expandCssImports(text, base=base))
        return sheet
    if suffix == ".py":
        module = _loadModule(target, limit)
        if key is None:
            return module
        try:
            return getattr(module, key)
        except AttributeError:
            exported = ", ".join(sorted(n for n in vars(module) if not n.startswith("_")))
            raise AttributeError(
                f'{target.name}: no "{key}" (defined: {exported or "nothing"})'
            ) from None
    if suffix == ".svg":
        return target.read_text(encoding="utf-8")
    if suffix == ".json":
        data = json.loads(target.read_text(encoding="utf-8"))
        if key is None:
            return data
        try:
            return data[key]
        except (KeyError, TypeError):
            available = ", ".join(map(str, data)) if isinstance(data, dict) else "none"
            raise KeyError(f'{target.name}: no key "{key}" (available: {available})') from None
    return target


def loadStatic(
    name: str,
    base: str | Path = ".",
    root: str | Path | None = None,
    key: str | None = None,
    aliases: Mapping[str, str] | None = None,
) -> Any:
    """Load a static asset imported from *name*, relative to *base*.

    - a glob (``import "**/*.css"``) loads every match and returns a list;
    - ``.css`` files become a :class:`ruo.style.StyleSheet` and are also
      registered as global app styles, like Vite injecting imported CSS
      (``import "./global.css"`` is enough);
    - ``.py`` files become the executed module, or one of its *key*s;
    - ``.svg`` files become their markup, ready for ``Image(src=...)``;
    - ``.json`` files become the decoded value, or one of its *key*s;
    - anything else (images, fonts, data) becomes the file path.

    *key* is set by ``from "x" import key``: JSON objects and Python modules
    have keys; CSS and SVG load whole, and binary files are rejected.

    Imports cannot escape *root* (the project directory, or the importing
    module's directory when not given), so ``../global.css`` works from
    ``src/app/layout.py`` but ``../../../../etc/passwd`` does not.
    """
    baseDir = Path(base).resolve()
    limit = Path(root).resolve() if root is not None else baseDir
    text, origin = _aliasTarget(name, baseDir, limit, aliases)
    if any(char in text for char in _GLOB):
        if key is not None:
            raise ValueError(f"{name}: a glob import returns a list, not {key!r}")
        matched = sorted(path for path in origin.glob(text) if path.is_file())
        for path in matched:
            resolved = path.resolve()
            if resolved != limit and limit not in resolved.parents:
                raise ValueError(f"static import escapes the project: {name}")
        if not matched:
            raise FileNotFoundError(f"static import matched nothing: {name}")
        return [_loadFile(path.resolve(), None, limit) for path in matched]
    target = resolveStaticPath(name, baseDir, limit, aliases)
    return _loadFile(target, key, limit)


def staticLoader(base: str | Path, root: str | Path | None = None) -> Callable[..., Any]:
    """A ``__ruo_static__`` bound to the importing module's directory."""
    return partial(loadStatic, base=base, root=root)
