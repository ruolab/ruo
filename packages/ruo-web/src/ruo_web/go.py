"""Ruo Go: the mobile client shell.

The dev server prints ``ruo://<machine>:<port>``. The client only has to turn
that into the web URL of the running app and show it; the rendering happens in
the browser engine (see :mod:`ruo_web.server`).

The native shell (Android/iOS host) is not implemented yet: this module is the
shared, testable part - address parsing and the client session.
"""

from __future__ import annotations

import urllib.parse
from dataclasses import dataclass

__all__ = ["RuoGoSession", "parseRuoUrl"]


def parseRuoUrl(url: str) -> str:
    """The http URL of a ``ruo://<machine>:<port>`` dev address.

    Also accepts an http(s) URL unchanged, so ``w`` and ``a``/``i`` output can
    be pasted as is.

    >>> parseRuoUrl("ruo://192.168.1.72:43537")
    'http://192.168.1.72:43537/'
    """
    text = url.strip()
    if not text:
        raise ValueError("empty Ruo URL")
    parsed = urllib.parse.urlparse(text)
    if parsed.scheme in ("http", "https"):
        return text
    if parsed.scheme != "ruo":
        raise ValueError(f"not a Ruo URL: {url}")
    host = parsed.hostname
    if not host:
        raise ValueError(f"Ruo URL without a host: {url}")
    port = parsed.port
    netloc = f"{host}:{port}" if port is not None else host
    path = parsed.path or "/"
    return urllib.parse.urlunparse(("http", netloc, path, "", parsed.query, ""))


@dataclass(frozen=True)
class RuoGoSession:
    """What the mobile client keeps while connected to a dev server."""

    address: str

    @property
    def webUrl(self) -> str:
        """The URL the client loads."""
        return parseRuoUrl(self.address)

    @property
    def eventsUrl(self) -> str:
        """The live-update stream of the app."""
        return urllib.parse.urljoin(self.webUrl, "events")
