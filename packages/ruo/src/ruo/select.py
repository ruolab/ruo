"""Select listbox with ARIA keyboard navigation."""

from __future__ import annotations

from collections.abc import Callable, Sequence
from typing import Any

from ruo.element import Element, normalizeChildren
from ruo.popover import Popover
from ruo.runtime import useState

__all__ = ["Combobox", "Select"]


def Select(
    options: Sequence[tuple[str, Any]] = (),
    value: str | None = None,
    onChange: Callable[[str], None] | None = None,
    **_props: Any,
) -> Element:
    """A combobox trigger and its listbox.

    Arrow keys move the active option, Home/End jump to the edges, Enter or
    Space selects, Escape closes.
    """
    labels = [label for label, _value in options]
    initial = labels.index(value) if value in labels else 0
    index, setIndex = useState(initial)
    isOpen, setOpen = useState(False)

    def choose(target: int) -> None:
        if not labels:
            return
        target = max(0, min(target, len(labels) - 1))
        setIndex(target)
        setOpen(False)
        if callable(onChange):
            onChange(labels[target])

    def onKeyDown(key: str) -> None:
        if not labels:
            return
        if key in ("ArrowDown", "ArrowUp", "Home", "End"):
            if not isOpen:
                setOpen(True)
                return
            if key == "Home":
                setIndex(0)
            elif key == "End":
                setIndex(len(labels) - 1)
            elif key == "ArrowDown":
                setIndex((index + 1) % len(labels))
            else:
                setIndex((index - 1) % len(labels))
        elif key in ("Enter", " "):
            if isOpen:
                choose(index)
            else:
                setOpen(True)
        elif key == "Escape":
            setOpen(False)

    trigger = Element(
        "Button",
        {
            "role": "combobox",
            "aria-haspopup": "listbox",
            "aria-expanded": "true" if isOpen else "false",
            "onPress": lambda: setOpen(not isOpen),
            "onKeyDown": onKeyDown,
            "style": {"padding": 6, "textAlign": "left"},
        },
        (labels[index] if labels else "",),
    )
    listbox = Element(
        "View",
        {
            "role": "listbox",
            "onKeyDown": onKeyDown,
            "tabIndex": 0,
            "style": {"flexDirection": "column"},
        },
        tuple(
            Element(
                "Button",
                {
                    "key": label,
                    "role": "option",
                    "aria-selected": "true" if position == index else "false",
                    "onPress": (lambda position=position: choose(position)),
                    "style": {
                        "padding": 4,
                        "backgroundColor": "#27272A" if position == index else None,
                    },
                },
                (label,),
            )
            for position, label in enumerate(labels)
        ),
    )
    return Element(
        "View",
        {"style": {"flexDirection": "column", "position": "relative"}},
        normalizeChildren(
            (
                trigger,
                Popover(
                    open=isOpen,
                    onClose=lambda: setOpen(False),
                    y=32,
                    children=[listbox],
                ),
            )
        ),
    )


def Combobox(
    options: Sequence[tuple[str, Any]] = (),
    value: str = "",
    onChange: Callable[[str], None] | None = None,
    **_props: Any,
) -> Element:
    """An input that filters a listbox; arrows/Home/End/Enter/Escape navigate."""
    labels = [label for label, _value in options]
    query, setQuery = useState(value)
    index, setIndex = useState(0)
    isOpen, setOpen = useState(False)
    filtered = [label for label in labels if query.lower() in label.lower()]
    if not query:
        filtered = list(labels)

    def choose(target: int) -> None:
        if not filtered:
            return
        label = filtered[max(0, min(target, len(filtered) - 1))]
        setQuery(label)
        setIndex(0)
        setOpen(False)
        if callable(onChange):
            onChange(label)

    def onKeyDown(key: str) -> None:
        if key in ("ArrowDown", "ArrowUp", "Home", "End"):
            if not isOpen:
                setOpen(True)
                return
            if not filtered:
                return
            if key == "Home":
                setIndex(0)
            elif key == "End":
                setIndex(len(filtered) - 1)
            elif key == "ArrowDown":
                setIndex((index + 1) % len(filtered))
            else:
                setIndex((index - 1) % len(filtered))
        elif key == "Enter":
            if isOpen:
                choose(index)
            else:
                setOpen(True)
        elif key == "Escape":
            setOpen(False)

    def edit(newValue: str) -> None:
        setQuery(newValue)
        setIndex(0)
        setOpen(True)

    field = Element(
        "Input",
        {
            "role": "combobox",
            "aria-controls": "listbox",
            "aria-expanded": "true" if isOpen else "false",
            "aria-autocomplete": "list",
            "value": query,
            "onChange": edit,
            "onKeyDown": onKeyDown,
        },
        (),
    )
    listbox = Element(
        "View",
        {
            "id": "listbox",
            "role": "listbox",
            "onKeyDown": onKeyDown,
            "tabIndex": 0,
            "style": {"flexDirection": "column"},
        },
        tuple(
            Element(
                "Button",
                {
                    "key": label,
                    "role": "option",
                    "aria-selected": "true" if position == index else "false",
                    "onPress": (lambda position=position: choose(position)),
                    "style": {
                        "padding": 4,
                        "backgroundColor": "#27272A" if position == index else None,
                    },
                },
                (label,),
            )
            for position, label in enumerate(filtered)
        ),
    )
    return Element(
        "View",
        {"style": {"flexDirection": "column", "position": "relative"}},
        normalizeChildren(
            (
                field,
                Popover(
                    open=isOpen,
                    onClose=lambda: setOpen(False),
                    y=32,
                    children=[listbox],
                ),
            )
        ),
    )
