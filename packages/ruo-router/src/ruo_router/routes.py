"""Route discovery and matching for the file-based router.

Files under ``app/`` become routes::

    app/index.py          -> /
    app/about.py          -> /about
    app/blog/index.py     -> /blog
    app/blog/[id].py      -> /blog/:id
    app/blog/[...rest].py -> /blog/*rest
    app/(tabs)/home.py    -> /home

``layout.py`` wraps every route of its directory (and of its subdirectories)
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

__all__ = [
    "Match",
    "Route",
    "RouteIntersection",
    "Segment",
    "findRouteIntersections",
    "matchRoute",
    "scanRoutes",
    "splitPath",
]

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
    slot: str | None = None
    slotDepth: int = 0
    isDefault: bool = False
    loading: Component | Callable[..., Any] | None = None
    error: Component | Callable[..., Any] | None = None
    notfound: Component | Callable[..., Any] | None = None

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
class RoutedApp:
    """Everything discovered under ``app/``: screens and special files."""

    routes: tuple[Route, ...]
    notfound: Component | Callable[..., Any] | None = None
    errors: Component | Callable[..., Any] | None = None


@dataclass(frozen=True)
class Match:
    """A route matched against a pathname, with its extracted params."""

    route: Route
    params: Mapping[str, str]


@dataclass(frozen=True)
class RouteIntersection:
    """A concrete URL that can match two routes in the same slot."""

    first: Route
    second: Route
    example: str
    winner: Route


def splitPath(pathname: str) -> tuple[str, ...]:
    """Split a pathname into segments, dropping the query, the hash and slashes."""
    path = pathname.split("?", 1)[0].split("#", 1)[0]
    return tuple(part for part in path.split("/") if part)


def matchRoute(routes: Sequence[Route], pathname: str, *, slot: str | None = None) -> Match | None:
    """Return the most specific route matching *pathname* in *slot*, if any."""
    segments = splitPath(pathname)
    candidates = [route for route in routes if route.slot == slot and not route.isDefault]
    for route in sorted(candidates, key=_specificity, reverse=True):
        params = _matchSegments(route.segments, segments)
        if params is not None:
            return Match(route, params)
    return None


def findRouteIntersections(routes: Sequence[Route]) -> tuple[RouteIntersection, ...]:
    """Find route patterns that can match at least one common URL, per slot."""
    groups: dict[str | None, list[Route]] = {}
    for route in routes:
        if route.isDefault:
            continue
        groups.setdefault(route.slot, []).append(route)

    found: list[RouteIntersection] = []
    for slotRoutes in groups.values():
        for index, first in enumerate(slotRoutes):
            for second in slotRoutes[index + 1 :]:
                segments = _intersectingPath(first.segments, second.segments)
                if segments is None:
                    continue
                example = "/" + "/".join(segments)
                match = matchRoute((first, second), example, slot=first.slot)
                winner = match.route if match is not None else first
                found.append(RouteIntersection(first, second, example, winner))
    found.sort(key=lambda item: (item.first.slot or "", item.first.pattern, item.second.pattern))
    return tuple(found)


def _intersectingPath(
    first: Sequence[Segment], second: Sequence[Segment]
) -> tuple[str, ...] | None:
    """Return a concrete path segment sequence accepted by both patterns."""
    return _searchIntersection(first, 0, second, 0, ())


def _searchIntersection(
    first: Sequence[Segment],
    firstIndex: int,
    second: Sequence[Segment],
    secondIndex: int,
    prefix: tuple[str, ...],
) -> tuple[str, ...] | None:
    if _canEnd(first, firstIndex) and _canEnd(second, secondIndex):
        return prefix
    if len(prefix) > len(first) + len(second) + 2:
        return None

    for value in _candidateValues(first, firstIndex, second, secondIndex):
        nextFirst = _advance(first, firstIndex, value)
        nextSecond = _advance(second, secondIndex, value)
        if nextFirst is None or nextSecond is None:
            continue
        result = _searchIntersection(first, nextFirst, second, nextSecond, (*prefix, value))
        if result is not None:
            return result
    return None


def _canEnd(pattern: Sequence[Segment], index: int) -> bool:
    return index == len(pattern) or pattern[index].kind == "catchAll"


def _advance(pattern: Sequence[Segment], index: int, value: str) -> int | None:
    if index == len(pattern):
        return index
    segment = pattern[index]
    if segment.kind == "catchAll":
        return index
    if segment.kind == "static":
        return index + 1 if segment.value == value else None
    return index + 1


def _candidateValues(
    first: Sequence[Segment], firstIndex: int, second: Sequence[Segment], secondIndex: int
) -> list[str]:
    values: set[str] = set()
    synthetic = "__ruo_segment__"

    if firstIndex < len(first):
        segment = first[firstIndex]
        if segment.kind == "static":
            values.add(segment.value)
        elif segment.kind == "dynamic":
            values.add(synthetic)
    if secondIndex < len(second):
        segment = second[secondIndex]
        if segment.kind == "static":
            values.add(segment.value)
        elif segment.kind == "dynamic":
            values.add(synthetic)
    if not values:
        values.add(synthetic)
    return sorted(values)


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
    return scanApp(directory, load=load).routes


# File name -> (Route/RoutedApp attribute, preferred component name).
_SPECIAL_FILES = {
    "loading.py": ("loading", "Loading"),
    "error.py": ("error", "Error"),
    "errors.py": ("errors", "Errors"),
    "notfound.py": ("notfound", "NotFound"),
}


def scanApp(
    directory: str | Path, *, load: Callable[[Path], ModuleType] | None = None
) -> RoutedApp:
    """Discover routes and the special files under *directory*.

    ``loading.py``, ``error.py``, ``notfound.py`` and ``errors.py`` are
    inherited by subdirectories like layouts; ``errors.py`` is the global
    error screen of the app.
    """
    root = Path(directory)
    if not root.is_dir():
        raise FileNotFoundError(f"route directory not found: {root}")
    loader = load or _loadModule
    routes: list[Route] = []
    special: dict[str, Any] = {}
    _walk(root, (), (), loader, routes, special=special)
    return RoutedApp(
        tuple(sorted(routes, key=lambda route: route.pattern)),
        notfound=special.get("notfound"),
        errors=special.get("errors"),
    )


def _walk(
    directory: Path,
    segments: tuple[Segment, ...],
    layouts: tuple[Component, ...],
    load: Callable[[Path], ModuleType],
    routes: list[Route],
    *,
    slot: str | None = None,
    slotDepth: int = 0,
    loading: Any = None,
    error: Any = None,
    notfound: Any = None,
    special: dict[str, Any] | None = None,
) -> None:
    layoutFile = directory / "layout.py"
    if layoutFile.is_file():
        layouts = (*layouts, _componentFrom(layoutFile, load, "Layout"))
    for name, (attr, preferred) in _SPECIAL_FILES.items():
        specialFile = directory / name
        if not specialFile.is_file():
            continue
        value = _componentFrom(specialFile, load, preferred)
        if attr == "loading":
            loading = value
        elif attr == "error":
            error = value
        elif attr == "notfound":
            notfound = value
        if special is not None:
            special.setdefault(attr, value)
    for entry in sorted(directory.iterdir()):
        if entry.name.startswith(("_", ".")):
            continue
        if entry.is_dir():
            if entry.name.startswith("@"):
                if slot is None:
                    slotName = entry.name[1:]
                    if slotName:
                        _walk(
                            entry,
                            segments,
                            layouts,
                            load,
                            routes,
                            slot=slotName,
                            slotDepth=len(layouts),
                            loading=loading,
                            error=error,
                            notfound=notfound,
                            special=special,
                        )
                continue
            if _GROUP.match(entry.name):
                nextSegments = segments
            else:
                nextSegments = (*segments, _segmentFromName(entry.name))
            _walk(
                entry,
                nextSegments,
                layouts,
                load,
                routes,
                slot=slot,
                slotDepth=slotDepth,
                loading=loading,
                error=error,
                notfound=notfound,
                special=special,
            )
        elif entry.suffix == ".py":
            if entry == layoutFile or entry.name in _SPECIAL_FILES:
                continue
            isDefault = slot is not None and entry.stem == "default"
            if isDefault or entry.stem == "index":
                routeSegments = segments
            else:
                routeSegments = (*segments, _segmentFromName(entry.stem))
            component = _componentFrom(entry, load, "Screen")
            routes.append(
                Route(
                    routeSegments,
                    component,
                    layouts,
                    slot,
                    slotDepth,
                    isDefault,
                    loading,
                    error,
                    notfound,
                )
            )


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
