"""URI scheme detection for source values."""

from __future__ import annotations

import urllib.parse


def sourceScheme(source: str) -> str:
    """Return the lowercase URI scheme, or an empty string for local paths."""
    if source.lstrip().startswith("<svg"):
        return ""
    scheme = urllib.parse.urlsplit(source).scheme.lower()
    # A Windows drive letter ("C:\\x" or "C:/x") is a path, not a URI scheme.
    if len(scheme) == 1 and source[2:3] in ("\\", "/"):
        return ""
    return scheme
