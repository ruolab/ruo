"""Navigation state for the file-based router."""

from __future__ import annotations

from collections.abc import Callable, Sequence
from typing import Any

from ruo.element import Component
from ruo_router.routes import Match, Route, matchRoute

__all__ = ["Router", "normalizePath"]


def normalizePath(pathname: str) -> str:
    """Return a canonical pathname: leading slash, no query, hash or trailing slash."""
    path = pathname.split("?", 1)[0].split("#", 1)[0]
    segments = [part for part in path.split("/") if part]
    return "/" + "/".join(segments)


class Router:
    """Navigation stack shared by an application."""

    def __init__(
        self,
        routes: Sequence[Route],
        initial: str = "/",
        notFound: Component | Callable[..., Any] | None = None,
        errors: Component | Callable[..., Any] | None = None,
    ) -> None:
        self.routes = tuple(routes)
        # Screens for unmatched paths and for errors that escape a route.
        self.notFound = notFound
        self.errors = errors
        self._stack: list[str] = [normalizePath(initial)]
        self._listeners: list[Callable[[str], None]] = []

    @property
    def pathname(self) -> str:
        """Path of the active entry."""
        return self._stack[-1]

    @property
    def canGoBack(self) -> bool:
        """Whether :meth:`back` has an entry to return to."""
        return len(self._stack) > 1

    def match(self, pathname: str | None = None) -> Match | None:
        """Match the active entry, or *pathname* when given."""
        return matchRoute(self.routes, self.pathname if pathname is None else pathname)

    def push(self, pathname: str) -> None:
        """Open a new entry on top of the stack."""
        self._stack.append(normalizePath(pathname))
        self._notify()

    def replace(self, pathname: str) -> None:
        """Replace the active entry."""
        self._stack[-1] = normalizePath(pathname)
        self._notify()

    def back(self) -> bool:
        """Pop the active entry; return False at the root."""
        if not self.canGoBack:
            return False
        self._stack.pop()
        self._notify()
        return True

    def subscribe(self, listener: Callable[[str], None]) -> Callable[[], None]:
        """Call *listener* with the new pathname on every navigation."""
        self._listeners.append(listener)

        def unsubscribe() -> None:
            if listener in self._listeners:
                self._listeners.remove(listener)

        return unsubscribe

    def _notify(self) -> None:
        for listener in list(self._listeners):
            listener(self.pathname)
