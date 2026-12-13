"""Disclosure: one collapsible section with ARIA state."""

from __future__ import annotations

from collections.abc import Callable
from typing import Any

from ruo.element import Element, normalizeChildren
from ruo.runtime import useState

__all__ = ["Disclosure"]


def Disclosure(
    summary: Any = "",
    children: Any = (),
    open: bool = False,
    onToggle: Callable[[bool], None] | None = None,
    **_props: Any,
) -> Element:
    """A trigger and its region; Enter/Space toggle it."""
    isOpen, setOpen = useState(bool(open))

    def toggle() -> None:
        nextValue = not isOpen
        setOpen(nextValue)
        if callable(onToggle):
            onToggle(nextValue)

    def onKeyDown(key: str) -> None:
        if key in ("Enter", " "):
            toggle()

    trigger = Element(
        "Button",
        {
            "id": "disclosure-trigger",
            "role": "button",
            "aria-expanded": "true" if isOpen else "false",
            "aria-controls": "disclosure-panel",
            "onPress": toggle,
            "onKeyDown": onKeyDown,
            "style": {"padding": 6, "textAlign": "left"},
        },
        normalizeChildren(summary),
    )
    panel = Element(
        "View",
        {
            "id": "disclosure-panel",
            "role": "region",
            "aria-labelledby": "disclosure-trigger",
            "style": {"padding": 6} if isOpen else {"display": "none"},
        },
        normalizeChildren(children) if isOpen else (),
    )
    return Element("View", {"style": {"flexDirection": "column"}}, (trigger, panel))
