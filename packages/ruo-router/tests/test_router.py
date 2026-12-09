"""Tests for the navigation stack."""

from __future__ import annotations

from ruo import Text, component
from ruo_router.router import Router, normalizePath
from ruo_router.routes import Route, Segment


@component
def Screen(params: object, router: object) -> object:
    return Text(children=["screen"])


HOME = Route((), Screen)
BLOG = Route((Segment("static", "blog"),), Screen)
POST = Route((Segment("static", "blog"), Segment("dynamic", "id")), Screen)
ROUTES = (HOME, BLOG, POST)


def test_normalize_path() -> None:
    assert normalizePath("/a/b/") == "/a/b"
    assert normalizePath("a/b") == "/a/b"
    assert normalizePath("/a//b?x=1#y") == "/a/b"
    assert normalizePath("/") == "/"
    assert normalizePath("") == "/"


def test_push_and_back() -> None:
    router = Router(ROUTES)
    assert router.pathname == "/"
    assert not router.canGoBack
    assert not router.back()

    router.push("/blog")
    router.push("/blog/7")
    assert router.pathname == "/blog/7"
    assert router.canGoBack
    assert router.back()
    assert router.pathname == "/blog"
    assert router.back()
    assert router.pathname == "/"


def test_replace() -> None:
    router = Router(ROUTES)
    router.push("/blog")
    router.replace("/blog/7")
    assert router.pathname == "/blog/7"
    assert router.back()
    assert router.pathname == "/"


def test_initial_path() -> None:
    router = Router(ROUTES, initial="/blog/3")
    assert router.pathname == "/blog/3"
    match = router.match()
    assert match is not None
    assert match.params == {"id": "3"}


def test_subscribe() -> None:
    router = Router(ROUTES)
    seen: list[str] = []
    unsubscribe = router.subscribe(seen.append)
    router.push("/blog")
    router.push("/blog/1")
    unsubscribe()
    router.push("/")
    assert seen == ["/blog", "/blog/1"]


def test_match_explicit_path() -> None:
    router = Router(ROUTES)
    match = router.match("/blog/9")
    assert match is not None
    assert match.params == {"id": "9"}
