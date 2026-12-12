"""The component that renders the active route."""

from __future__ import annotations

from collections.abc import Callable
from typing import cast

from ruo import Element, Text, useEffect, useState
from ruo.element import el
from ruo_router.router import Router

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
        return Text(children=[f"Not found: {pathname}"])
    element = el(match.route.component, router=router, params=match.params, key=pathname)
    for layout in reversed(match.route.layouts):
        element = el(layout, router=router, children=(element,))
    return element
