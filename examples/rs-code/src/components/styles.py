"""Shared style helpers of the rs-code components."""

from __future__ import annotations


def field(
    colors: dict[str, str],
    *,
    height: int,
    fontSize: int,
    radius: int = 2,
    paddingLeft: int = 6,
) -> dict:
    """The bordered style of a text field in the editor's chrome."""
    return {
        "height": height,
        "fontSize": fontSize,
        "color": colors["text"],
        "backgroundColor": colors["input"],
        "borderWidth": 1,
        "borderColor": colors["inputBorder"],
        "borderRadius": radius,
        "paddingLeft": paddingLeft,
    }
