"""A square pressable button that only contains an icon."""

from __future__ import annotations

from collections.abc import Callable

from ruo import View

from components.Icons import Icon
from utils.cn import cn


def IconButton(
    icon: str,
    size: int = 20,
    color: str = "#54656f",
    onPress: Callable[[], None] | None = None,
    active: bool = False,
    className: str = "",
    label: str | None = None,
):
    """An icon-only button, with the shared pressable style by default."""
    return View(
        className=cn("wa-icon-button", "wa-icon-button-active" if active else "", className),
        onPress=onPress,
        role="button",
        accessibilityLabel=label,
        children=[Icon(icon, size=size, color=color)],
    )
