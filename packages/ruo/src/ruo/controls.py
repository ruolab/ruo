"""Checkbox, radio and switch controls built from host primitives.

They are ordinary Ruo components, so every backend renders them: a pressable
box with a state, an optional label, and ``onChange``/``checked`` props like
their HTML counterparts. Import them with ``from ruo.controls import ...``.
"""

from __future__ import annotations

from collections.abc import Callable

from ruo.element import Element, HostComponent, component
from ruo.style import Style, mergeStyles

__all__ = ["Checkbox", "Radio", "Switch"]

View = HostComponent("View")
Text = HostComponent("Text")

_ACCENT = "#7C5CFF"
_BORDER = "#3F3F46"
_LABEL = "#FAFAFA"


def _frame(checked: bool, disabled: bool) -> Style:
    return Style(
        width=18,
        height=18,
        borderRadius=5,
        borderWidth=1.5,
        borderColor=_ACCENT if checked else _BORDER,
        backgroundColor=_ACCENT if checked else "transparent",
        display="flex",
        alignItems="center",
        justifyContent="center",
        flexShrink=0,
        opacity=0.5 if disabled else None,
    )


def _withLabel(box: Element, label: str | None, toggle: Callable[[], None]) -> Element:
    if label is None:
        return box
    return View(
        onPress=toggle,
        style=Style(
            display="flex",
            flexDirection="row",
            alignItems="center",
            gap=8,
            cursor="pointer",
        ),
        children=[box, Text(children=label, style=Style(color=_LABEL, fontSize=14))],
    )


@component
def Checkbox(
    checked: bool = False,
    onChange: Callable[[bool], None] | None = None,
    label: str | None = None,
    disabled: bool = False,
    style: Style | None = None,
) -> Element:
    """A checkbox: a square box with a check mark when *checked*."""

    def toggle() -> None:
        if onChange is not None and not disabled:
            onChange(not checked)

    frame = mergeStyles(_frame(checked, disabled), style) if style else _frame(checked, disabled)
    box = View(
        onPress=toggle,
        disabled=disabled,
        style=frame,
        children=(
            [Text(children="\u2713", style=Style(fontSize=12, fontWeight="bold", color="#FFFFFF"))]
            if checked
            else []
        ),
    )
    return _withLabel(box, label, toggle)


@component
def Radio(
    checked: bool = False,
    onChange: Callable[[bool], None] | None = None,
    label: str | None = None,
    disabled: bool = False,
    style: Style | None = None,
) -> Element:
    """A radio button: a circle with a filled dot when *checked*.

    Grouping is the caller's job: give every option of a group the same
    ``onChange`` and set *checked* from the group's value.
    """

    def toggle() -> None:
        if onChange is not None and not disabled:
            onChange(True)

    frame = mergeStyles(
        _frame(checked, disabled),
        Style(
            borderRadius=9,
            backgroundColor="transparent",
            borderColor=_ACCENT if checked else _BORDER,
        ),
    )
    if style:
        frame = mergeStyles(frame, style)
    box = View(
        onPress=toggle,
        disabled=disabled,
        style=frame,
        children=(
            [View(style=Style(width=8, height=8, borderRadius=4, backgroundColor=_ACCENT))]
            if checked
            else []
        ),
    )
    return _withLabel(box, label, toggle)


@component
def Switch(
    checked: bool = False,
    onChange: Callable[[bool], None] | None = None,
    label: str | None = None,
    disabled: bool = False,
    style: Style | None = None,
) -> Element:
    """A switch: a pill track whose thumb slides between both ends."""

    def toggle() -> None:
        if onChange is not None and not disabled:
            onChange(not checked)

    track = Style(
        width=36,
        height=20,
        borderRadius=10,
        borderWidth=0,
        backgroundColor=_ACCENT if checked else _BORDER,
        display="flex",
        flexDirection="row",
        alignItems="center",
        justifyContent="flex-end" if checked else "flex-start",
        padding=3,
        flexShrink=0,
        opacity=0.5 if disabled else None,
    )
    box = View(
        onPress=toggle,
        disabled=disabled,
        style=mergeStyles(track, style) if style else track,
        children=[
            View(style=Style(width=14, height=14, borderRadius=7, backgroundColor="#FFFFFF"))
        ],
    )
    return _withLabel(box, label, toggle)
