"""Tests for route discovery and matching."""

from __future__ import annotations

from pathlib import Path

import pytest

from ruo_router.routes import (
    Route,
    Segment,
    findRouteIntersections,
    matchRoute,
    scanRoutes,
    splitPath,
)

SCREEN = """
from ruo import Text
from ruo_router import screen


@screen
def Screen(params):
    return Text(children=["screen"])
"""

LAYOUT = """
from ruo import View
from ruo_router import layout


def Header():
    return None


@layout
def Layout(children):
    return View(children=children)


def Footer():
    return None
"""


def writeApp(root: Path, files: dict[str, str]) -> Path:
    app = root / "app"
    for name, source in files.items():
        path = app / name
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(source)
    return app


def test_scan_file_conventions(tmp_path: Path) -> None:
    app = writeApp(
        tmp_path,
        {
            "index.py": SCREEN,
            "about.py": SCREEN,
            "blog/index.py": SCREEN,
            "blog/[id].py": SCREEN,
            "blog/[...rest].py": SCREEN,
            "(tabs)/home.py": SCREEN,
            "_hidden.py": "raise AssertionError('must be skipped')",
            "notes.txt": "ignored",
        },
    )
    routes = scanRoutes(app)
    assert [route.pattern for route in routes] == [
        "/",
        "/about",
        "/blog",
        "/blog/[...rest]",
        "/blog/[id]",
        "/home",
    ]


def test_layouts_chain_from_outer_to_inner(tmp_path: Path) -> None:
    app = writeApp(
        tmp_path,
        {
            "layout.py": LAYOUT,
            "blog/layout.py": LAYOUT,
            "blog/[id].py": SCREEN,
        },
    )
    routes = scanRoutes(app)
    assert len(routes) == 1
    names = [getattr(getattr(layout, "fn", layout), "__name__", "") for layout in routes[0].layouts]
    assert names == ["Layout", "Layout"]


def test_route_file_can_contain_multiple_components(tmp_path: Path) -> None:
    app = writeApp(
        tmp_path,
        {
            "index.py": SCREEN
            + "\ndef Header():\n    return None\n\n\ndef Footer():\n    return None\n",
        },
    )
    routes = scanRoutes(app)
    assert len(routes) == 1
    screen = routes[0].component
    name = getattr(getattr(screen, "fn", screen), "__name__", "")
    assert name == "Screen"


def test_marked_component_wins_over_helpers(tmp_path: Path) -> None:
    app = writeApp(
        tmp_path,
        {
            "index.py": (
                "from ruo_router import screen\n\n\n"
                "def Header():\n    return None\n\n\n"
                "@screen\n"
                "def Entry(params):\n    return None\n"
            ),
        },
    )
    routes = scanRoutes(app)
    screen = routes[0].component
    name = getattr(getattr(screen, "fn", screen), "__name__", "")
    assert name == "Entry"


def test_dynamic_segment_wins_over_catch_all(tmp_path: Path) -> None:
    app = writeApp(tmp_path, {"blog/[id].py": SCREEN, "blog/[...rest].py": SCREEN})
    routes = scanRoutes(app)
    match = matchRoute(routes, "/blog/42")
    assert match is not None
    assert match.params == {"id": "42"}
    match = matchRoute(routes, "/blog/a/b")
    assert match is not None
    assert match.params == {"rest": "a/b"}


def test_static_segment_wins_over_dynamic(tmp_path: Path) -> None:
    app = writeApp(tmp_path, {"blog/new.py": SCREEN, "blog/[id].py": SCREEN})
    routes = scanRoutes(app)
    match = matchRoute(routes, "/blog/new")
    assert match is not None
    assert match.params == {}
    match = matchRoute(routes, "/blog/7")
    assert match is not None
    assert match.params == {"id": "7"}


def test_no_match(tmp_path: Path) -> None:
    app = writeApp(tmp_path, {"index.py": SCREEN})
    routes = scanRoutes(app)
    assert matchRoute(routes, "/missing") is None
    match = matchRoute(routes, "/")
    assert match is not None
    assert match.route.pattern == "/"


def test_split_path() -> None:
    assert splitPath("/blog/42/") == ("blog", "42")
    assert splitPath("/blog?page=2") == ("blog",)
    assert splitPath("/blog#top") == ("blog",)
    assert splitPath("") == ()


def test_find_route_intersections_reports_common_urls_and_winner() -> None:
    def render(**_: object) -> None:
        return None

    blog = Segment("static", "blog")
    idRoute = Route((blog, Segment("dynamic", "id")), render)
    newRoute = Route((blog, Segment("static", "new")), render)
    restRoute = Route((blog, Segment("catchAll", "rest")), render)
    otherRoute = Route((Segment("static", "other"), Segment("dynamic", "id")), render)

    intersections = findRouteIntersections([idRoute, newRoute, restRoute, otherRoute])
    byPair = {(item.first.pattern, item.second.pattern): item for item in intersections}

    idNew = byPair[("/blog/[id]", "/blog/new")]
    assert idNew.example == "/blog/new"
    assert idNew.winner == newRoute

    idRest = byPair[("/blog/[id]", "/blog/[...rest]")]
    assert idRest.winner == idRoute

    newRest = byPair[("/blog/new", "/blog/[...rest]")]
    assert newRest.example == "/blog/new"
    assert newRest.winner == newRoute
    assert not any(item.first == otherRoute or item.second == otherRoute for item in intersections)


def test_find_route_intersections_keeps_parallel_slots_separate() -> None:
    def render(**_: object) -> None:
        return None

    segments = (Segment("dynamic", "id"),)
    main = Route(segments, render)
    team = Route(segments, render, slot="team")
    analytics = Route(segments, render, slot="analytics")

    assert findRouteIntersections([main, team, analytics]) == ()
    assert len(findRouteIntersections([main, Route(segments, render)])) == 1
    assert len(findRouteIntersections([team, Route(segments, render, slot="team")])) == 1


def test_missing_directory() -> None:
    with pytest.raises(FileNotFoundError):
        scanRoutes("does-not-exist")


def test_route_file_must_define_a_component(tmp_path: Path) -> None:
    app = writeApp(tmp_path, {"index.py": "value = 1"})
    with pytest.raises(ValueError, match="component"):
        scanRoutes(app)


def test_route_component_name_is_free(tmp_path: Path) -> None:
    app = writeApp(
        tmp_path,
        {
            "index.py": """
from ruo import Text


def Whatever():
    return Text(children=["any name"])
"""
        },
    )
    routes = scanRoutes(app)
    assert len(routes) == 1


def test_jsx_route_files(tmp_path: Path) -> None:
    pytest.importorskip("ruo_lang")
    from ruo_lang.import_hook import install, uninstall

    app = writeApp(
        tmp_path,
        {
            "index.py": """
from ruo import Text, component


def Screen():
    return <Text>Hello</Text>
"""
        },
    )
    finder = install([app])
    try:
        routes = scanRoutes(app)
    finally:
        uninstall(finder)
    assert len(routes) == 1
    assert routes[0].pattern == "/"


def test_scan_app_collects_special_files(tmp_path: Path) -> None:
    from ruo_router.routes import scanApp

    def special(name: str) -> str:
        return f"""
from ruo import Text


def {name}():
    return Text(children=["{name}"])
"""

    app = writeApp(
        tmp_path,
        {
            "index.py": SCREEN,
            "loading.py": special("Loading"),
            "error.py": special("Error"),
            "errors.py": special("Errors"),
            "notfound.py": special("NotFound"),
            "blog/index.py": SCREEN,
            "blog/loading.py": special("Loading"),
        },
    )
    scanned = scanApp(app)

    # Special files are not screens.
    assert [route.pattern for route in scanned.routes] == ["/", "/blog"]
    home, blog = scanned.routes
    assert home.loading is not None and home.error is not None and home.notfound is not None
    # The nested loading.py overrides the inherited one.
    assert blog.loading is not home.loading
    assert blog.error is home.error
    assert scanned.notfound is home.notfound
    assert scanned.errors is not None
