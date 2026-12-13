"""Import hook that compiles JSX-enabled Python modules."""

from __future__ import annotations

import importlib.abc
import importlib.machinery
import importlib.util
import sys
import types
from collections.abc import Sequence
from pathlib import Path
from typing import TYPE_CHECKING

from ruo_lang.transform import transform

if TYPE_CHECKING:
    from importlib.machinery import ModuleSpec

__all__ = ["JsxFinder", "JsxLoader", "install", "uninstall"]


class JsxLoader(importlib.abc.Loader):
    """Loader that rewrites JSX in a Python source file before executing it."""

    def __init__(self, path: str, root: str | None = None) -> None:
        self.path = path
        self.root = root

    def create_module(self, spec: ModuleSpec) -> types.ModuleType | None:
        return None

    def exec_module(self, module: types.ModuleType) -> None:
        source = importlib.util.decode_source(Path(self.path).read_bytes())
        transformed = transform(source, self.path)
        if transformed != source:
            # JSX compiles to el(...) calls; provide the helper like a runtime.
            from ruo.element import el

            module.__dict__["el"] = el
        if "__ruo_static__(" in transformed:
            # Static imports resolve relative to the importing file.
            from ruo_lang.static import staticLoader

            module.__dict__["__ruo_static__"] = staticLoader(Path(self.path).parent, self.root)
        code = compile(transformed, self.path, "exec", dont_inherit=True)
        exec(code, module.__dict__)


class JsxFinder(importlib.abc.MetaPathFinder):
    """Meta path finder that installs :class:`JsxLoader` under given roots."""

    def __init__(self, roots: Sequence[Path]) -> None:
        self.roots = tuple(root.resolve() for root in roots)

    def find_spec(
        self,
        fullname: str,
        path: Sequence[str] | None,
        target: types.ModuleType | None = None,
    ) -> ModuleSpec | None:
        spec = importlib.machinery.PathFinder.find_spec(fullname, path)
        if spec is None or not isinstance(spec.loader, importlib.machinery.SourceFileLoader):
            return spec
        origin = spec.origin
        if origin is None or not self._is_under_roots(origin):
            return spec
        spec.loader = JsxLoader(origin, str(self._rootFor(origin)))
        return spec

    def _rootFor(self, path: str | Path) -> Path:
        resolved = Path(path).resolve()
        for root in self.roots:
            if resolved.is_relative_to(root):
                return root
        return resolved.parent

    def loaderFor(self, path: str | Path) -> JsxLoader | None:
        """Return a JSX loader when *path* is under the hooked roots."""
        resolved = Path(path).resolve()
        if any(resolved.is_relative_to(root) for root in self.roots):
            return JsxLoader(str(resolved), str(self._rootFor(resolved)))
        return None

    def _is_under_roots(self, origin: str) -> bool:
        return self.loaderFor(origin) is not None


def install(roots: Sequence[str | Path] | None = None) -> JsxFinder:
    """Install the JSX import hook for modules under *roots* (default: cwd).

    Idempotent for a given set of roots, so the CLI can call it freely.
    """
    if roots is None:
        roots = (Path.cwd(),)
    resolved = tuple(Path(root).resolve() for root in roots)
    for finder in sys.meta_path:
        if isinstance(finder, JsxFinder) and finder.roots == resolved:
            return finder
    finder = JsxFinder(resolved)
    sys.meta_path.insert(0, finder)
    return finder


def uninstall(finder: JsxFinder) -> None:
    """Remove a finder returned by :func:`install`."""
    sys.meta_path.remove(finder)
