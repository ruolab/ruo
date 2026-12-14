"""Overlay primitives: Popover, Menu and Tooltip."""

from __future__ import annotations

from collections.abc import Callable, Sequence
from typing import Any

from ruo.element import Element, normalizeChildren
from ruo.portal import Portal
from ruo.runtime import useState

__all__ = ["Menu", "Popover", "Tooltip"]


def Popover(
    open: bool = False,
    onClose: Callable[[], None] | None = None,
    children: Any = (),
    x: float = 0,
    y: float = 0,
    width: float | str | None = None,
    backdrop: bool = True,
    **_props: Any,
) -> Element | None:
    """An absolutely positioned overlay closed by backdrop press or Escape."""
    if not open:
        return None
    close: Callable[[], None] = onClose if callable(onClose) else (lambda: None)
    layers: list[Element] = []
    if backdrop:
        layers.append(
            Element(
                "View",
                {
                    "key": "backdrop",
                    "onPress": close,
                    "style": {"position": "absolute", "top": 0, "left": 0, "right": 0, "bottom": 0},
                },
                (),
            )
        )
    layers.append(
        Element(
            "View",
            {
                "key": "panel",
                "role": "dialog",
                "_focusScope": True,
                "_onClose": close,
                "style": {
                    "position": "absolute",
                    "top": y,
                    "left": x,
                    "width": width,
                    "backgroundColor": "#18181B",
                    "borderRadius": 8,
                    "padding": 8,
                    "zIndex": 1000,
                },
            },
            normalizeChildren(children),
        )
    )
    return Portal(children=tuple(layers))


def menuKey(key: str, index: int, count: int) -> tuple[str, int] | None:
    """Resolve a keyboard event for a menu list: (action, index)."""
    if count <= 0:
        return None
    if key == "ArrowDown":
        return "move", (index + 1) % count
    if key == "ArrowUp":
        return "move", (index - 1) % count
    if key == "Home":
        return "move", 0
    if key == "End":
        return "move", count - 1
    if key in ("Enter", " "):
        return "activate", index
    if key == "Escape":
        return "close", index
    return None


def Menu(
    open: bool = False,
    onClose: Callable[[], None] | None = None,
    items: Sequence[tuple[str, Callable[[], None]]] = (),
    x: float = 0,
    y: float = 0,
    **_props: Any,
) -> Element | None:
    """A popover of selectable entries driven by arrows, Enter and Escape."""
    close: Callable[[], None] = onClose if callable(onClose) else (lambda: None)
    highlighted, setHighlighted = useState(0)

    def onKeyDown(key: str) -> None:
        resolved = menuKey(key, highlighted, len(items))
        if resolved is None:
            return
        action, index = resolved
        if action == "move":
            setHighlighted(index)
        elif action == "activate":
            items[index][1]()
            close()
        else:
            close()

    buttons: list[Element] = []
    for index, (label, action) in enumerate(items):

        def select(action: Callable[[], None] = action) -> None:
            action()
            close()

        buttons.append(
            Element(
                "Button",
                {
                    "key": index,
                    "onPress": select,
                    "style": {
                        "padding": 6,
                        "textAlign": "left",
                        "backgroundColor": "#27272A" if index == highlighted else None,
                    },
                },
                (label,),
            )
        )
    panel = Element(
        "View",
        {"onKeyDown": onKeyDown, "tabIndex": 0, "style": {"flexDirection": "column"}},
        tuple(buttons),
    )
    return Popover(open=open, onClose=close, x=x, y=y, children=[panel])


def Tooltip(
    children: Any = (),
    label: str = "",
    **_props: Any,
) -> Element:
    """Wrap children and reveal *label* while the wrapper is hovered."""
    open, setOpen = useState(False)
    tip = (
        Portal(
            children=[
                Element(
                    "View",
                    {
                        "role": "tooltip",
                        "style": {
                            "position": "absolute",
                            "top": "100%",
                            "left": 0,
                            "backgroundColor": "#27272A",
                            "padding": 4,
                            "borderRadius": 4,
                        },
                    },
                    (
                        Element(
                            "Text",
                            {"style": {"color": "#FAFAFA", "fontSize": 12}},
                            (label,),
                        ),
                    ),
                )
            ]
        )
        if open
        else Element("View", {"style": {"display": "none"}}, ())
    )

    return Element(
        "View",
        {"style": {"position": "relative"}, "onHover": setOpen},
        (*normalizeChildren(children), tip),
    )
