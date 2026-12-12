"""URI scheme detection for source values."""

from __future__ import annotations

import urllib.parse


def sourceScheme(source: str) -> str:
    """Return the lowercase URI scheme, or an empty string for local paths."""
    if source.lstrip().startswith("<svg"):
        return ""
    return urllib.parse.urlsplit(source).scheme.lower()
