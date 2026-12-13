"""Tabs primitive with arrow-key navigation."""

from __future__ import annotations

from collections.abc import Callable, Sequence
from typing import Any

from ruo.element import Element, normalizeChildren
from ruo.runtime import useState

__all__ = ["Tabs"]


def Tabs(
    items: Sequence[tuple[str, Any]] = (),
    value: str | None = None,
    onChange: Callable[[str], None] | None = None,
    **_props: Any,
) -> Element:
    """A tablist and the active panel.

    Arrows move the selection, Home/End jump to the edges, and each tab
    reports through *onChange*.
    """
    labels = [label for label, _content in items]
    contents = [content for _label, content in items]
    initial = labels.index(value) if value in labels else 0
    index, setIndex = useState(initial)

    def select(target: int) -> None:
        if not labels:
            return
        target = max(0, min(target, len(labels) - 1))
        setIndex(target)
        if callable(onChange):
            onChange(labels[target])

    def onKeyDown(key: str) -> None:
        if not labels:
            return
        if key in ("ArrowRight", "ArrowDown"):
            select((index + 1) % len(labels))
        elif key in ("ArrowLeft", "ArrowUp"):
            select((index - 1) % len(labels))
        elif key == "Home":
            select(0)
        elif key == "End":
            select(len(labels) - 1)

    tabs = tuple(
        Element(
            "Button",
            {
                "key": label,
                "role": "tab",
                "aria-selected": "true" if position == index else "false",
                "onPress": (lambda position=position: select(position)),
                "style": {
                    "padding": 6,
                    "borderBottomWidth": 2 if position == index else 0,
                    "borderBottomColor": "#7C5CFF" if position == index else None,
                },
            },
            (label,),
        )
        for position, label in enumerate(labels)
    )
    tablist = Element(
        "View",
        {
            "role": "tablist",
            "onKeyDown": onKeyDown,
            "tabIndex": 0,
            "style": {"flexDirection": "row"},
        },
        tabs,
    )
    panel = Element(
        "View",
        {"role": "tabpanel", "style": {"padding": 8}},
        normalizeChildren(contents[index]) if contents else (),
    )
    return Element("View", {"style": {"flexDirection": "column"}}, (tablist, panel))
