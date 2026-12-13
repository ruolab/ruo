"""Accordion with ARIA roving-tabindex keyboard navigation."""

from __future__ import annotations

from collections.abc import Callable, Sequence
from typing import Any

from ruo.element import Element, normalizeChildren
from ruo.runtime import useState

__all__ = ["Accordion"]


def Accordion(
    items: Sequence[tuple[str, Any]] = (),
    multiple: bool = False,
    value: str | None = None,
    onChange: Callable[[list[str]], None] | None = None,
    **_props: Any,
) -> Element:
    """Collapsible sections.

    Headers use ``aria-expanded`` / ``aria-controls`` and a roving tabindex:
    arrows move the active header, Home/End jump to the edges, Enter or Space
    toggles it. *multiple* allows several open sections.
    """
    labels = [label for label, _content in items]
    contents = [content for _label, content in items]
    initial = labels.index(value) if value in labels else 0
    openIndexes, setOpenIndexes = useState((initial,) if labels else ())
    active, setActive = useState(0)

    def toggle(position: int) -> None:
        current = set(openIndexes)
        if position in current:
            current.discard(position)
        else:
            if not multiple:
                current.clear()
            current.add(position)
        ordered = tuple(sorted(current))
        setOpenIndexes(ordered)
        if callable(onChange):
            onChange([labels[index] for index in ordered])

    def onKeyDown(key: str, position: int) -> None:
        if not labels:
            return
        if key in ("ArrowDown", "ArrowRight"):
            setActive((position + 1) % len(labels))
        elif key in ("ArrowUp", "ArrowLeft"):
            setActive((position - 1) % len(labels))
        elif key == "Home":
            setActive(0)
        elif key == "End":
            setActive(len(labels) - 1)
        elif key in ("Enter", " "):
            toggle(position)

    headers = tuple(
        Element(
            "Button",
            {
                "key": f"header-{position}",
                "id": f"accordion-header-{position}",
                "role": "button",
                "aria-expanded": "true" if position in openIndexes else "false",
                "aria-controls": f"accordion-panel-{position}",
                "tabIndex": 0 if position == active else -1,
                "onPress": (lambda position=position: toggle(position)),
                "onKeyDown": (lambda key, position=position: onKeyDown(key, position)),
                "style": {"padding": 6, "textAlign": "left"},
            },
            (label,),
        )
        for position, label in enumerate(labels)
    )
    panels = tuple(
        Element(
            "View",
            {
                "key": f"panel-{position}",
                "id": f"accordion-panel-{position}",
                "role": "region",
                "aria-labelledby": f"accordion-header-{position}",
                "style": {"padding": 6} if position in openIndexes else {"display": "none"},
            },
            normalizeChildren(contents[position]) if position in openIndexes else (),
        )
        for position in range(len(labels))
    )
    return Element("View", {"style": {"flexDirection": "column"}}, headers + panels)
