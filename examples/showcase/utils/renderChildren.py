"""Ruo child normalization for shadcn-style components."""

from __future__ import annotations

from typing import Any

from ruo import Text


def renderChildren(children: Any) -> Any:
    """Wrap raw text/number children in `Text`, recursively inside lists."""
    if children is None or isinstance(children, bool):
        return []
    if isinstance(children, str):
        return Text(children=children)
    if isinstance(children, (int, float)):
        return Text(children=str(children))
    if isinstance(children, (list, tuple)):
        return [renderChildren(child) for child in children]
    return children
