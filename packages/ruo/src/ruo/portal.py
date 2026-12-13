"""Portal / top-layer abstraction.

A portal's content is painted after the rest of the tree, regardless of
z-index, and is taken out of flow by an absolute full-size overlay.
"""

from __future__ import annotations

from typing import Any

from ruo.element import Element, normalizeChildren
from ruo.layout import Frame

__all__ = ["Portal", "TopLayer"]


def Portal(
    children: Any = (),
    zIndex: int = 1_000_000,
    anchor: Frame | None = None,
    **_props: Any,
) -> Element:
    """Render *children* in an overlay painted after the main tree.

    With *anchor*, the overlay covers that frame (typically the parent's
    laid-out box) instead of the whole viewport, so anchored content keeps
    its position when it moves to a top layer.
    """
    if anchor is None:
        placement: dict[str, Any] = {"top": 0, "left": 0, "right": 0, "bottom": 0}
    else:
        placement = {
            "top": anchor.y,
            "left": anchor.x,
            "width": anchor.width,
            "height": anchor.height,
        }
    return Element(
        "View",
        {
            "_topLayer": True,
            "style": {
                "position": "absolute",
                **placement,
                "zIndex": zIndex,
                "pointerEvents": "box-none",
            },
        },
        normalizeChildren(children),
    )


TopLayer = Portal
