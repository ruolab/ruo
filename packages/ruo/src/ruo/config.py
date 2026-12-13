"""Project configuration loaded from ``ruoconfig.py``.

A Ruo project keeps its settings in one file at the root::

    # ruoconfig.py
    title = "My app"
    size = (1280, 800)
    backend = "gsk"      # "gsk" (GTK window), "toga" or "headless"
    styles = myStyleSheet # StyleSheet or a callable returning one

Everything is optional: missing entries fall back to the defaults below.
"""

from __future__ import annotations

import importlib.util
import sys
from collections.abc import Mapping
from dataclasses import dataclass, field
from pathlib import Path
from typing import Any

__all__ = ["CONFIG_FILE", "AppConfig", "loadConfig"]

CONFIG_FILE = "ruoconfig.py"

_aliases: dict[str, str] = {}


def configuredAliases() -> Mapping[str, str]:
    """The aliases of the loaded ruoconfig.py (``"@" -> "src"``)."""
    return dict(_aliases)


def setAliases(aliases: Mapping[str, str]) -> None:
    """Replace the alias table used by static imports."""
    _aliases.clear()
    _aliases.update({str(key): str(value) for key, value in aliases.items()})


@dataclass(frozen=True)
class AppConfig:
    """Settings of a Ruo project."""

    title: str = "Ruo"
    size: tuple[int, int] = (800, 600)
    # "auto" picks the desktop window when a display exists, else the web.
    backend: str = "auto"
    styles: Any = None
    decorated: bool = True
    icon: str | None = None
    initial: Any = None
    app: Any = None
    # Path aliases for static imports, like Vite's resolve.alias: {"@": "src"}.
    aliases: Mapping[str, str] = field(default_factory=dict)
    reload: bool = True
    interval: float = 0.5


def loadConfig(root: str | Path) -> AppConfig:
    """Read ``ruoconfig.py`` from *root*, falling back to defaults.

    The file runs with the JSX hook when one is installed for *root*, so it
    can build elements (an ``initial`` splash, for example).
    """
    root = Path(root)
    path = root / CONFIG_FILE
    if not path.is_file():
        return AppConfig()
    if str(root) not in sys.path:
        sys.path.insert(0, str(root))
    try:
        from ruo_lang.import_hook import install

        install([root])
    except ImportError:  # ruo-lang is optional
        pass
    name = f"ruoconfig_{abs(hash(path.resolve()))}"
    spec = importlib.util.spec_from_file_location(name, path)
    if spec is None or spec.loader is None:
        raise ImportError(f"cannot load {path}")
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    values = {
        field: getattr(module, field)
        for field in AppConfig.__dataclass_fields__
        if hasattr(module, field)
    }
    config = AppConfig(**values)
    setAliases(config.aliases)
    if not (
        isinstance(config.size, tuple)
        and len(config.size) == 2
        and all(isinstance(value, (int, float)) for value in config.size)
    ):
        raise ValueError(f"{path}: size must be a (width, height) tuple")
    return config
