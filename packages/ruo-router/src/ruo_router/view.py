"""The component that renders the active route."""

from __future__ import annotations

from collections.abc import Callable
from typing import cast

from ruo import Element, Text, useEffect, useState
from ruo.element import el
from ruo.link import RouterContext
from ruo_router.router import Router
from ruo_router.routes import Match, Route, matchRoute

__all__ = ["RouterView", "usePathname"]


def usePathname(router: Router) -> str:
    """Return the active pathname and re-render when it changes."""
    pathname, setPathname = useState(router.pathname)

    def subscribe() -> Callable[[], None]:
        return router.subscribe(setPathname)

    useEffect(subscribe, [router])
    return cast(str, pathname)


def RouterView(router: Router) -> Element:
    """Render the screen matched by the active route, wrapped in its layouts."""
    pathname = usePathname(router)
    match = router.match(pathname)
    if match is None:
        fallback = router.notFound
        if fallback is None:
            return _provideRouter(router, Text(children=[f"Not found: {pathname}"]))
        return _provideRouter(router, el(fallback, router=router, params={}, key=pathname))

    element = el(match.route.component, router=router, params=match.params, key=pathname)
    layouts = list(match.route.layouts)
    layoutCount = len(layouts)
    slotsByLayout, orphanSlots = _matchSlots(router, pathname, layoutCount)

    if not layouts:
        if orphanSlots:
            return _provideRouter(router, el("View", children=[element, *orphanSlots.values()]))
        return _provideRouter(router, element)

    for index in range(layoutCount - 1, -1, -1):
        layout = layouts[index]
        namedSlots = slotsByLayout.get(index, {})
        element = el(
            layout,
            router=router,
            children=(element,),
            **namedSlots,
        )
    return _provideRouter(router, element)


def _provideRouter(router: Router, element: Element) -> Element:
    """Make `Router` available to `Link` and `useRouter` inside routes."""
    return RouterContext.provider(value=router, children=(element,))


def _matchSlots(
    router: Router, pathname: str, layoutCount: int
) -> tuple[dict[int, dict[str, Element]], dict[str, Element]]:
    """Render named parallel routes and attach them to their parent layouts."""
    slotNames = sorted(
        {
            route.slot
            for route in router.routes
            if route.slot is not None and route.slot not in {"children", "key", "router"}
        }
    )
    slotsByLayout: dict[int, dict[str, Element]] = {}
    orphanSlots: dict[str, Element] = {}

    for name in slotNames:
        slotMatch = matchRoute(router.routes, pathname, slot=name)
        if slotMatch is None:
            slotMatch = _matchDefaultSlot(router.routes, name)
        if slotMatch is None:
            continue

        slotElement = el(
            slotMatch.route.component,
            router=router,
            params=slotMatch.params,
            key=f"{pathname}@{name}",
        )
        slotLayouts = slotMatch.route.layouts[slotMatch.route.slotDepth :]
        for slotLayout in reversed(slotLayouts):
            slotElement = el(slotLayout, router=router, children=(slotElement,))
        if not layoutCount:
            orphanSlots[name] = slotElement
            continue

        target = min(max(slotMatch.route.slotDepth - 1, 0), layoutCount - 1)
        slotsByLayout.setdefault(target, {})[name] = slotElement
    return slotsByLayout, orphanSlots


def _matchDefaultSlot(routes: tuple[Route, ...], slot: str) -> Match | None:
    """Return the best available ``default.py`` route for a named slot."""
    candidates = [route for route in routes if route.slot == slot and route.isDefault]
    if not candidates:
        return None
    route = max(candidates, key=lambda candidate: candidate.slotDepth)
    return Match(route, {})
