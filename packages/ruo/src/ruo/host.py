"""The contract between the reconciler and a native backend."""

from __future__ import annotations

from collections.abc import Callable, Mapping
from typing import Any, Protocol

from ruo.layout import Frame, Size
from ruo.style import Style

__all__ = [
    "HostConfig",
    "hostFactory",
    "registerHostComponent",
    "unregisterHostComponent",
]


class HostConfig(Protocol):
    """Operations a backend must implement.

    ``appendChild`` must also be able to move an existing child to the end,
    which is how the reconciler reorders children.
    """

    def createInstance(self, kind: str, props: Mapping[str, Any]) -> Any:
        """Create a native node for a host component."""

    def updateInstance(
        self, node: Any, props: Mapping[str, Any], previous: Mapping[str, Any]
    ) -> None:
        """Apply new props to an existing native node."""

    def appendChild(self, parent: Any, child: Any) -> None:
        """Append a child, or move it to the end if it already has a parent."""

    def removeChild(self, parent: Any, child: Any) -> None:
        """Remove a child from its parent."""

    def createText(self, text: str) -> Any:
        """Create a native text node."""

    def updateText(self, node: Any, text: str) -> None:
        """Update the content of a native text node."""

    def setFrame(self, node: Any, frame: Frame) -> None:
        """Position and size a native node."""

    def measureText(self, text: str, style: Style, maxWidth: float) -> Size:
        """Measure text for layout."""


# -- custom host components ---------------------------------------------------

HostFactory = Callable[[Mapping[str, Any]], Any]

_hostFactories: dict[str, HostFactory] = {}


def registerHostComponent(name: str, factory: HostFactory) -> None:
    """Let *name* be a host component rendered by *factory*.

    A backend that does not implement the kind natively calls the factory to
    create its node: this is how a plugin adds a widget (a chart, a map...) to
    every backend that opts in. Registering the same name again replaces the
    factory.
    """
    _hostFactories[str(name)] = factory


def unregisterHostComponent(name: str) -> None:
    """Forget a custom host component (tests, plugins unloaded)."""
    _hostFactories.pop(str(name), None)


def hostFactory(name: str) -> HostFactory | None:
    """The factory registered for *name*, if any."""
    return _hostFactories.get(str(name))
