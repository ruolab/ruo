"""Route discovery and matching for the file-based router.

Files under ``app/`` become routes::

    app/index.py          -> /
    app/about.py          -> /about
    app/blog/index.py     -> /blog
    app/blog/[id].py      -> /blog/:id
    app/blog/[...rest].py -> /blog/*rest
    app/(tabs)/home.py    -> /home

``_layout.py`` wraps every route of its directory (and of its subdirectories)
in the ``Layout`` component it defines.
"""

from __future__ import annotations

import importlib.util
import re
import sys
from collections.abc import Callable, Mapping, Sequence
from dataclasses import dataclass
from importlib.abc import Loader
from pathlib import Path
from types import ModuleType
from typing import Any, Literal, cast

from ruo.element import Component

__all__ = ["Match", "Route", "Segment", "matchRoute", "scanRoutes", "splitPath"]

Kind = Literal["static", "dynamic", "catchAll"]

_DYNAMIC = re.compile(r"^\[(\.\.\.)?([A-Za-z_][A-Za-z0-9_]*)\]$")
_GROUP = re.compile(r"^\(.+\)$")
_RANKS: Mapping[Kind, int] = {"static": 3, "dynamic": 2, "catchAll": 1}


@dataclass(frozen=True)
class Segment:
    """One URL segment of a route pattern."""

    kind: Kind
    value: str


@dataclass(frozen=True)
class Route:
    """A screen discovered from a file."""

    segments: tuple[Segment, ...]
    component: Component | Callable[..., Any]
    layouts: tuple[Component | Callable[..., Any], ...] = ()

    @property
    def pattern(self) -> str:
        """File-style pattern, such as ``/blog/[id]``."""
        parts: list[str] = []
        for segment in self.segments:
            if segment.kind == "static":
                parts.append(segment.value)
            elif segment.kind == "dynamic":
                parts.append(f"[{segment.value}]")
            else:
                parts.append(f"[...{segment.value}]")
        return "/" + "/".join(parts)


@dataclass(frozen=True)
class Match:
    """A route matched against a pathname, with its extracted params."""

    route: Route
    params: Mapping[str, str]


def splitPath(pathname: str) -> tuple[str, ...]:
    """Split a pathname into segments, dropping the query, the hash and slashes."""
    path = pathname.split("?", 1)[0].split("#", 1)[0]
    return tuple(part for part in path.split("/") if part)


def matchRoute(routes: Sequence[Route], pathname: str) -> Match | None:
    """Return the most specific route matching *pathname*, if any."""
    segments = splitPath(pathname)
    for route in sorted(routes, key=_specificity, reverse=True):
        params = _matchSegments(route.segments, segments)
        if params is not None:
            return Match(route, params)
    return None


def _specificity(route: Route) -> tuple[int, ...]:
    return tuple(_RANKS[segment.kind] for segment in route.segments)


def _matchSegments(pattern: Sequence[Segment], segments: Sequence[str]) -> dict[str, str] | None:
    params: dict[str, str] = {}
    for index, segment in enumerate(pattern):
        if segment.kind == "catchAll":
            params[segment.value] = "/".join(segments[index:])
            return params
        if index >= len(segments):
            return None
        if segment.kind == "static":
            if segments[index] != segment.value:
                return None
        else:
            params[segment.value] = segments[index]
    return params if len(segments) == len(pattern) else None


def scanRoutes(
    directory: str | Path, *, load: Callable[[Path], ModuleType] | None = None
) -> tuple[Route, ...]:
    """Discover every route under *directory* (usually ``app/``)."""
    root = Path(directory)
    if not root.is_dir():
        raise FileNotFoundError(f"route directory not found: {root}")
    loader = load or _loadModule
    routes: list[Route] = []
    _walk(root, (), (), loader, routes)
    return tuple(sorted(routes, key=lambda route: route.pattern))


def _walk(
    directory: Path,
    segments: tuple[Segment, ...],
    layouts: tuple[Component, ...],
    load: Callable[[Path], ModuleType],
    routes: list[Route],
) -> None:
    layoutFile = directory / "_layout.py"
    if layoutFile.is_file():
        layouts = (*layouts, _componentFrom(layoutFile, load, "Layout"))
    for entry in sorted(directory.iterdir()):
        if entry.name.startswith(("_", ".")):
            continue
        if entry.is_dir():
            if _GROUP.match(entry.name):
                nextSegments = segments
            else:
                nextSegments = (*segments, _segmentFromName(entry.name))
            _walk(entry, nextSegments, layouts, load, routes)
        elif entry.suffix == ".py":
            if entry.stem == "index":
                routeSegments = segments
            else:
                routeSegments = (*segments, _segmentFromName(entry.stem))
            component = _componentFrom(entry, load, "Screen")
            routes.append(Route(routeSegments, component, layouts))


def _segmentFromName(name: str) -> Segment:
    match = _DYNAMIC.match(name)
    if match is not None:
        catchAll, value = match.groups()
        return Segment("catchAll" if catchAll else "dynamic", value)
    return Segment("static", name)


def _componentFrom(path: Path, load: Callable[[Path], ModuleType], preferred: str) -> Component:
    module = load(path)
    for name in (preferred, "default"):
        value = getattr(module, name, None)
        if isinstance(value, Component) or callable(value):
            return value
    raise ValueError(f"{path} must define a {preferred} component")


def _loadModule(path: Path) -> ModuleType:
    name = f"_ruo_route_{path.stem}_{abs(hash(path.resolve()))}"
    loader = _jsxLoader(path)
    if loader is not None:
        spec = importlib.util.spec_from_file_location(name, path, loader=loader)
    else:
        spec = importlib.util.spec_from_file_location(name, path)
    if spec is None or spec.loader is None:
        raise ImportError(f"cannot load {path}")
    module = importlib.util.module_from_spec(spec)
    sys.modules[name] = module
    try:
        spec.loader.exec_module(module)
    except BaseException:
        sys.modules.pop(name, None)
        raise
    return module


def _jsxLoader(path: Path) -> Loader | None:
    """Ask an installed import hook to load *path* when it covers it."""
    for finder in sys.meta_path:
        loaderFor = getattr(finder, "loaderFor", None)
        if loaderFor is None:
            continue
        loader = loaderFor(path)
        if loader is not None:
            return cast(Loader, loader)
    return None
