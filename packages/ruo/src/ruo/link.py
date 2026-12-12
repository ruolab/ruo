"""Router-aware link component."""

from __future__ import annotations

import urllib.parse
from collections.abc import Callable, Mapping
from dataclasses import dataclass
from typing import Any, Protocol, cast

from ruo.element import Element, component, el
from ruo.runtime import Context, createContext, useContext

__all__ = ["Link", "NavigationEvent", "RouterContext", "RouterLike", "useRouter"]


class RouterLike(Protocol):
    """The minimal router surface `Link` needs.

    `ruo_router.Router` satisfies it structurally, so `ruo` does not depend on
    `ruo-router`.
    """

    @property
    def pathname(self) -> str:
        """Path of the active route."""
        ...

    def push(self, pathname: str) -> None:
        """Open a new entry on top of the stack."""
        ...

    def replace(self, pathname: str) -> None:
        """Replace the active entry."""
        ...


RouterContext: Context[Any] = createContext(None)

Href = str | Mapping[str, Any]
OnPress = Callable[[], Any]
OnNavigate = Callable[["NavigationEvent"], Any]


@dataclass
class NavigationEvent:
    """Cancelable event passed to `Link.onNavigate`."""

    href: str
    defaultPrevented: bool = False

    def preventDefault(self) -> None:
        """Cancel Ruo's client-side navigation for this link."""
        self.defaultPrevented = True


def useRouter() -> RouterLike:
    """Return the router provided by `ruo_router.RouterView`."""
    router = useContext(RouterContext)
    if router is None:
        raise RuntimeError("useRouter requires a RouterView or Link router prop")
    return cast(RouterLike, router)


@component
def Link(
    href: Href = "",
    children: Any = None,
    *,
    router: RouterLike | None = None,
    replace: bool = False,
    scroll: bool = True,
    prefetch: bool | str | None = None,
    onPress: OnPress | None = None,
    onNavigate: OnNavigate | None = None,
    target: str | None = None,
    download: bool | str | None = None,
    rel: str | None = None,
    disabled: bool = False,
    **props: Any,
) -> Element:
    """Render a `Link`, with internal routes connected to the router context.

    `href` accepts a string or a mapping with `pathname`, `query`, `hash`,
    `search`, or `fragment`. `/users` navigates internally; external URLs,
    protocol URLs, protocol-relative URLs, `mailto`, `tel`, `data`, `blob`,
    `file`, `ftp`, `ws`, `wss`, and custom schemes are forwarded / opened
    instead of being passed to the router. `scroll` and `prefetch` are accepted
    for Next.js-compatible call sites; scroll restoration and prefetching are
    not implemented yet.
    """
    activeRouter: RouterLike | None = router or useContext(RouterContext)
    hrefText = _hrefString(href)
    external = _isExternal(hrefText)

    def press() -> None:
        if disabled:
            return
        if onPress is not None and onPress() is False:
            return
        if external:
            _openExternal(hrefText)
            return
        if onNavigate is not None:
            event = NavigationEvent(hrefText)
            onNavigate(event)
            if event.defaultPrevented:
                return
        if activeRouter is None:
            return
        destination = _internalDestination(hrefText, activeRouter)
        if replace:
            activeRouter.replace(destination)
        else:
            activeRouter.push(destination)

    handled = onPress is not None or onNavigate is not None or external or activeRouter is not None
    hostProps: dict[str, Any] = {
        **props,
        "href": hrefText,
        "onPress": None if disabled or not handled else press,
        "disabled": disabled,
    }
    if target is not None:
        hostProps["target"] = target
    if download is not None:
        hostProps["download"] = download
    if rel is not None:
        hostProps["rel"] = rel
    return el("Link", children=children, **hostProps)


def _hrefString(href: Href) -> str:
    """Render Next.js-style URL objects to a URL string."""
    if isinstance(href, str):
        return href
    if isinstance(href, Mapping):
        pathname = str(
            href.get("pathname")
            or href.get("href")
            or href.get("path")
            or href.get("route")
            or href.get("url")
            or ""
        )
        query = href.get("query")
        search = href.get("search")
        if not query and not search:
            query = href.get("queryParams")
        if query and search:
            raise ValueError("href cannot contain both query/queryParams and search")
        if query:
            if isinstance(query, Mapping):
                queryString = urllib.parse.urlencode(query, doseq=True)
            elif isinstance(query, str):
                queryString = query.lstrip("?")
            else:
                queryString = str(query)
            if queryString:
                separator = "&" if "?" in pathname else "?"
                pathname += separator + queryString
        if search:
            searchText = str(search)
            if searchText:
                separator = "&" if "?" in pathname else "?"
                searchText = searchText.removeprefix("?").removeprefix("&")
                if searchText:
                    pathname += separator + searchText
        fragment = href.get("hash") or href.get("fragment") or href.get("hashFragment")
        if fragment:
            fragmentText = str(fragment).lstrip("#")
            if fragmentText:
                pathname += "#" + fragmentText
        return pathname
    return str(href)


def _isExternal(href: str) -> bool:
    """Whether *href* should leave Ruo routing instead of using the router."""
    if not href:
        return False
    if href.startswith("//"):
        return True
    if href.startswith(("#", "?")):
        return False
    scheme = urllib.parse.urlsplit(href).scheme
    return bool(scheme)


def _internalDestination(href: str, router: RouterLike) -> str:
    """Resolve in-page query/hash links and relative links."""
    if href.startswith("#"):
        return router.pathname + href
    if href.startswith("?"):
        return router.pathname + href
    if href.startswith("/") or urllib.parse.urlsplit(href).scheme:
        return href
    if href == "":
        return router.pathname
    # Ruo currently normalizes root-relative paths rather than resolving
    # `a` against the current route. Keep Next.js-friendly `a` as `/a`.
    return href


def _openExternal(uri: str) -> bool:
    """Ask the desktop/web handler to open an external URI, when available."""
    if not uri:
        return False
    try:
        from gi.repository import Gio

        return bool(Gio.AppInfo.launch_default_for_uri(uri, None))
    except Exception:
        return False
