"""Static asset imports for JSX-enabled modules.

``from "global.css" import styles`` (rewritten by the JSX transform to
``styles = __ruo_static__("global.css")``) loads a file relative to the
importing module, like static imports in JS frameworks.
"""

from __future__ import annotations

import json
from collections.abc import Callable
from functools import partial
from pathlib import Path
from typing import Any

__all__ = ["loadStatic", "staticLoader"]


def loadStatic(
    name: str,
    base: str | Path = ".",
    root: str | Path | None = None,
    key: str | None = None,
) -> Any:
    """Load a static asset imported from *name*, relative to *base*.

    - ``.css`` files become a :class:`ruo.style.StyleSheet` (parse the same
      way as :func:`ruo.css.stylesheetFromCss`);
    - ``.svg`` files become their markup, ready for ``Image(src=...)``;
    - ``.json`` files become the decoded value, or one of its *key*s;
    - anything else (images, fonts, data) becomes the file path.

    *key* is set by ``from "x" import key``: only JSON files have keys, so
    named imports of other assets are rejected (use ``import "x" as name``).

    Imports cannot escape *root* (the project directory, or the importing
    module's directory when not given), so ``../global.css`` works from
    ``src/app/layout.py`` but ``../../../../etc/passwd`` does not.
    """
    baseDir = Path(base).resolve()
    limit = Path(root).resolve() if root is not None else baseDir
    target = (baseDir / name).resolve()
    if target != limit and limit not in target.parents:
        raise ValueError(f"static import escapes the project: {name}")
    if not target.is_file():
        raise FileNotFoundError(f"static import not found: {name}")
    suffix = target.suffix.lower()
    if key is not None and suffix not in (".json", ".css", ".svg"):
        raise ValueError(
            f"{name}: only JSON, CSS and SVG files can be imported by name, "
            f'use import "{name}" as {key}'
        )
    if suffix == ".css":
        from ruo.css import stylesheetFromCss

        return stylesheetFromCss(target.read_text(encoding="utf-8"))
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
            raise KeyError(f'{name}: no key "{key}" (available: {available})') from None
    return target


def staticLoader(base: str | Path, root: str | Path | None = None) -> Callable[..., Any]:
    """A ``__ruo_static__`` bound to the importing module's directory."""
    return partial(loadStatic, base=base, root=root)
