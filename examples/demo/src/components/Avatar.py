"""A colored circular avatar with initials."""

from __future__ import annotations

from ruo import Text, View
from ruo.style import Style


def Avatar(
    name: str,
    initials: str | None = None,
    color: str = "#00a884",
    size: int = 48,
):
    """A circle of *size* pixels showing the initials of *name*."""
    label = initials or "".join(part[0] for part in name.split()[:2]).upper()
    return View(
        style=Style(
            width=size,
            height=size,
            borderRadius=size / 2,
            backgroundColor=color,
            display="flex",
            alignItems="center",
            justifyContent="center",
            flexShrink=0,
        ),
        children=[
            Text(
                style=Style(
                    color="#ffffff",
                    fontSize=max(11, int(size * 0.36)),
                    fontWeight=600,
                    lineHeight=1,
                ),
                children=[label],
            ),
        ],
    )
