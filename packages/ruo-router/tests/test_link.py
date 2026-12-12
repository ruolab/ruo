"""Tests for router-aware `Link`."""

from __future__ import annotations

from typing import Any

import pytest

import ruo.link as linkModule
from ruo import Element, Link, Root
from ruo.element import el
from ruo.layout import Size
from ruo_router import NavigationEvent, Router, RouterContext
from ruo_test import HeadlessBackend, Node, TextNode


def findNode(node: Node | TextNode, kind: str) -> Node | None:
    if isinstance(node, TextNode):
        return None
    if node.kind == kind:
        return node
    for child in node.children:
        found = findNode(child, kind)
        if found is not None:
            return found
    return None


def renderLink(router: Router, href: Any, **props: Any) -> tuple[Node, Node]:
    backend = HeadlessBackend()
    container = backend.createRoot()
    root = Root(backend, container, size=Size(200, 100))
    root.render(el(Link, href=href, router=router, children="go", **props))
    renderedLink = findNode(container, "Link")
    assert renderedLink is not None
    return renderedLink, container


def press(renderedLink: Node) -> None:
    onPress = renderedLink.props.get("onPress")
    assert callable(onPress)
    onPress()


def test_internal_link_uses_router_push(tmp_path: Any) -> None:
    router = Router((), initial="/")
    renderedLink, _ = renderLink(router, "/users")
    assert renderedLink.props["href"] == "/users"
    press(renderedLink)
    assert router.pathname == "/users"


def test_internal_link_replace(tmp_path: Any) -> None:
    router = Router((), initial="/old")
    renderedLink, _ = renderLink(router, "/users", replace=True)
    press(renderedLink)
    assert router.pathname == "/users"
    assert not router.back()


def test_on_press_and_on_navigate_can_prevent_navigation() -> None:
    router = Router((), initial="/")
    renderedLink, _ = renderLink(router, "/users", onPress=lambda: False)
    press(renderedLink)
    assert router.pathname == "/"

    router = Router((), initial="/")

    def prevent(event: NavigationEvent) -> None:
        assert event.href == "/users"
        event.preventDefault()

    renderedLink, _ = renderLink(router, "/users", onNavigate=prevent)
    press(renderedLink)
    assert router.pathname == "/"


def test_on_navigate_is_called_for_internal_routes() -> None:
    router = Router((), initial="/")
    events: list[NavigationEvent] = []
    renderedLink, _ = renderLink(router, "/users", onNavigate=events.append)
    press(renderedLink)
    assert len(events) == 1
    assert events[0].href == "/users"
    assert router.pathname == "/users"


@pytest.mark.parametrize(
    "href",
    [
        "http://example.com",
        "https://example.com/users",
        "https://example.com/users?x=1#top",
        "http+unix://%2Ftmp%2Fsocket/path",
        "https+unix://example/path",
        "ftp://example.com/file",
        "ftps://example.com/file",
        "ws://example.com/socket",
        "wss://example.com/socket",
        "data:text/plain,hello",
        "data:image/png;base64,aGVsbG8=",
        "blob:https://example.com/4d4f0f4e",
        "blob:ruo/4d4f0f4e",
        "file:///tmp/example.png",
        "filesystem:https://example.com/temporary/file",
        "mailto:user@example.com",
        "tel:+123456789",
        "sms:+123456789",
        "callto:+123456789",
        "webcal://example.com/calendar.ics",
        "feed://example.com/rss.xml",
        "feedhttp://example.com/rss.xml",
        "feedhttps://example.com/rss.xml",
        "xmpp:user@example.com",
        "irc://irc.example.com/channel",
        "ircs://irc.example.com/channel",
        "news:comp.infosystems.www.servers.unix",
        "nntp://news.example.com/comp.infosystems.www.servers.unix",
        "gopher://example.com/1",
        "magnet:?xt=urn:btih:abcdef",
        "geo:48.8588443,2.2943506",
        "steam://run/440",
        "slack://open",
        "matrix://example.com/room",
        "msteams://teams.microsoft.com/l/chat",
        "skype:user?call",
        "whatsapp://send?text=hello",
        "tg://resolve?domain=telegram",
        "web+custom://example/path",
        "urn:isbn:0451450523",
        "about:blank",
        "view-source:https://example.com",
        "chrome://settings",
        "chrome-extension://extension-id/page.html",
        "moz-extension://extension-id/page.html",
        "safari-extension://extension-id/page.html",
        "javascript:void(0)",
        "javascript:alert(1)",
        "vbscript:msgbox(1)",
        "//example.com/path",
    ],
)
def test_external_and_protocol_hrefs_are_forwarded_not_router_navigation(
    href: str, monkeypatch: pytest.MonkeyPatch
) -> None:
    router = Router((), initial="/")
    opened: list[str] = []
    monkeypatch.setattr(linkModule, "_openExternal", opened.append)
    renderedLink, _ = renderLink(router, href)
    assert renderedLink.props["href"] == href
    press(renderedLink)
    assert opened == [href]
    assert router.pathname == "/"


def test_disabled_link_does_not_navigate() -> None:
    router = Router((), initial="/")
    events: list[NavigationEvent] = []
    renderedLink, _ = renderLink(router, "/users", disabled=True, onNavigate=events.append)
    assert renderedLink.props["disabled"] is True
    onPress = renderedLink.props.get("onPress")
    if callable(onPress):
        onPress()
    assert events == []
    assert router.pathname == "/"


def test_link_web_props_and_context_are_forwarded() -> None:
    router = Router((), initial="/")
    backend = HeadlessBackend()
    container = backend.createRoot()
    root = Root(backend, container, size=Size(200, 100))
    root.render(
        RouterContext.provider(
            value=router,
            children=(
                el(
                    Link,
                    href="/users",
                    children="Users",
                    className="nav-link",
                    id="users-link",
                    target="_blank",
                    rel="noopener",
                    download=True,
                    scroll=False,
                    prefetch=False,
                    style={"color": "red"},
                ),
            ),
        )
    )
    renderedLink = findNode(container, "Link")
    assert renderedLink is not None
    assert renderedLink.props["className"] == "nav-link"
    assert renderedLink.props["id"] == "users-link"
    assert renderedLink.props["target"] == "_blank"
    assert renderedLink.props["rel"] == "noopener"
    assert renderedLink.props["download"] is True
    assert renderedLink.props["style"].color == "red"
    press(renderedLink)
    assert router.pathname == "/users"


def test_href_objects() -> None:
    router = Router((), initial="/")
    renderedLink, _ = renderLink(
        router,
        {
            "pathname": "/users",
            "query": {"id": 7, "tag": ["a", "b"]},
            "hash": "profile",
        },
    )
    assert renderedLink.props["href"] == "/users?id=7&tag=a&tag=b#profile"

    renderedLink, _ = renderLink(
        router,
        {"pathname": "/users", "search": "?x=1", "fragment": "top"},
    )
    assert renderedLink.props["href"] == "/users?x=1#top"


def test_rendered_link_type() -> None:
    element: Element = Link(href="/users", children="Users")
    assert element.type == Link
    assert element.children == ("Users",)


def test_there_is_a_single_link_component_in_ruo() -> None:
    import ruo
    import ruo_router

    assert ruo_router.Link is ruo.Link
    assert ruo.Link.__module__ == "ruo.link"


def test_use_router_reads_the_nearest_context() -> None:
    from ruo import Text, component
    from ruo_router import useRouter

    @component
    def Probe() -> Element:
        return Text(children=[useRouter().pathname])

    router = Router((), initial="/inside")
    backend = HeadlessBackend()
    container = backend.createRoot()
    root = Root(backend, container, size=Size(200, 100))
    root.render(RouterContext.provider(value=router, children=(el(Probe),)))
    assert findNode(container, "Text") is not None
    assert "inside" in repr(container)

    with pytest.raises(RuntimeError, match="useRouter"):
        root.render(el(Probe))
