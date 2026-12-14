"""The ``ruo://`` media protocol."""

from __future__ import annotations

import urllib.parse
from dataclasses import dataclass, field
from pathlib import Path


@dataclass(frozen=True)
class RuoViewUrl:
    """A parsed ``ruo://`` URL."""

    path: str
    query: dict[str, str] = field(default_factory=dict)
    fragment: str = ""


def parseRuoview(url: str) -> RuoViewUrl:
    """Parse a ``ruo://`` URL into a path, query and fragment."""
    parsed = urllib.parse.urlparse(url)
    if parsed.scheme != "ruo":
        raise ValueError(f"not a ruo URL: {url}")
    path = f"{parsed.netloc}{parsed.path}" if parsed.netloc else parsed.path
    path = path.lstrip("/")
    if not path:
        raise ValueError(f"ruo URL without a path: {url}")
    return RuoViewUrl(
        path=path,
        query=dict(urllib.parse.parse_qsl(parsed.query)),
        fragment=parsed.fragment,
    )


def resolveRuoview(url: str, base: str | Path | None = None) -> Path:
    """Resolve a ``ruo://`` URL to a path, refusing to escape *base*."""
    parsed = parseRuoview(url)
    root = Path(base or ".").resolve()
    target = (root / parsed.path).resolve()
    if target != root and root not in target.parents:
        raise ValueError(f"ruo URL escapes the app root: {url}")
    return target
