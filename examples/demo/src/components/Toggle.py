"""A small pill switch, in the WhatsApp green."""

from __future__ import annotations

from collections.abc import Callable

from ruo import View

from utils.cn import cn


def Toggle(checked: bool, onChange: Callable[[bool], None], label: str | None = None):
    """A controlled switch: pressing it flips the value."""
    return View(
        className=cn("wa-toggle", "wa-toggle-on" if checked else ""),
        onPress=lambda: onChange(not checked),
        role="switch",
        accessibilityLabel=label,
        children=[View(className="wa-toggle-knob")],
    )
