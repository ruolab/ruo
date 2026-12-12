"""Tests for route discovery and matching."""

from __future__ import annotations

from pathlib import Path

import pytest

from ruo_router.routes import matchRoute, scanRoutes, splitPath

SCREEN = """
from ruo import Text, component


@component
def Screen(params, router):
    return Text(children=["screen"])
"""

LAYOUT = """
from ruo import View, component


@component
def Layout(children, router):
    return View(children=children)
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
            "_layout.py": LAYOUT,
            "blog/_layout.py": LAYOUT,
            "blog/[id].py": SCREEN,
        },
    )
    routes = scanRoutes(app)
    assert len(routes) == 1
    names = [getattr(getattr(layout, "fn", layout), "__name__", "") for layout in routes[0].layouts]
    assert names == ["Layout", "Layout"]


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


def test_missing_directory() -> None:
    with pytest.raises(FileNotFoundError):
        scanRoutes("does-not-exist")


def test_route_file_must_define_a_screen(tmp_path: Path) -> None:
    app = writeApp(tmp_path, {"index.py": "value = 1"})
    with pytest.raises(ValueError, match="Screen"):
        scanRoutes(app)


def test_jsx_route_files(tmp_path: Path) -> None:
    pytest.importorskip("ruo_lang")
    from ruo_lang.import_hook import install, uninstall

    app = writeApp(
        tmp_path,
        {
            "index.py": """
from ruo import Text, component


@component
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
