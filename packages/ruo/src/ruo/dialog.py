"""Dialog and Sheet overlay primitives."""

from __future__ import annotations

import dataclasses
from collections.abc import Callable
from typing import Any, Literal

from ruo.element import Element, component, normalizeChildren
from ruo.style import Style

__all__ = ["Dialog", "Sheet"]

_BACKDROP = Style(
    position="absolute",
    top=0,
    right=0,
    bottom=0,
    left=0,
    width="100%",
    height="100%",
    alignItems="center",
    justifyContent="center",
    zIndex=1000,
)

_PANEL = Style(
    width="min(560px, 90%)",
    maxHeight="85%",
    padding=20,
    gap=12,
    backgroundColor="#111113",
    borderWidth=1,
    borderColor="#27272A",
    borderRadius=12,
    overflow="auto",
)

_SHEET = Style(
    position="absolute",
    padding=20,
    gap=12,
    backgroundColor="#111113",
    borderWidth=1,
    borderColor="#27272A",
    borderRadius=12,
    overflow="auto",
)


def _header(title: Any, onClose: Callable[[], None] | None) -> Element | None:
    if title is None and onClose is None:
        return None
    items: list[Element] = []
    if title is not None:
        items.append(
            Element("Text", {"style": Style(fontSize=18, fontWeight="bold")}, (str(title),))
        )
    if onClose is not None:
        items.append(
            Element(
                "Text",
                {"onPress": onClose, "style": Style(fontSize=20, cursor="pointer")},
                ("×",),  # noqa: RUF001 - a close glyph, not an x
            )
        )
    return Element(
        "View",
        {"style": Style(flexDirection="row", justifyContent="space-between", alignItems="center")},
        tuple(items),
    )


def _surface(
    open: bool,
    onClose: Callable[[], None] | None,
    title: Any,
    children: Any,
    backdrop: bool,
    panelStyle: Style,
) -> Element:
    if not open:
        return Element("View", {"style": Style(display="none")}, ())
    header = _header(title, onClose)
    panel = Element(
        "View",
        {
            "style": panelStyle,
            "_focusScope": True,
            "_onClose": onClose,
            "role": "dialog",
        },
        ((header,) if header is not None else ()) + normalizeChildren(children),
    )
    overlay = dataclasses.replace(_BACKDROP, backgroundColor="#00000066" if backdrop else None)
    return Element("View", {"style": overlay, "_backdrop": backdrop}, (panel,))


@component
def Dialog(
    open: bool = False,
    onClose: Callable[[], None] | None = None,
    title: Any = None,
    children: Any = (),
    backdrop: bool = True,
) -> Element:
    """A modal panel centered over a backdrop, with a focus scope."""
    return _surface(open, onClose, title, children, backdrop, _PANEL)


@component
def Sheet(
    open: bool = False,
    onClose: Callable[[], None] | None = None,
    side: Literal["bottom", "top", "left", "right"] = "bottom",
    title: Any = None,
    children: Any = (),
    backdrop: bool = True,
) -> Element:
    """A panel docked to one edge of the window, with a focus scope."""
    if side == "bottom":
        panel = dataclasses.replace(_SHEET, left=0, right=0, bottom=0, maxHeight="85%")
    elif side == "top":
        panel = dataclasses.replace(_SHEET, left=0, right=0, top=0, maxHeight="85%")
    elif side == "left":
        panel = dataclasses.replace(_SHEET, top=0, bottom=0, left=0, width="85%")
    else:
        panel = dataclasses.replace(_SHEET, top=0, bottom=0, right=0, width="85%")
    return _surface(open, onClose, title, children, backdrop, panel)
