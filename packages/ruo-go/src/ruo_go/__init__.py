"""Ruo Go: the mobile client of a Ruo dev server.

The tool-independent part of the client: address parsing, the session and the
contract a native shell (Android/iOS) implements. The PWA served by
``ruo-web`` is the shell that runs today; the native host embeds Python and a
web view (see README). The dev-server side (pairing, launchers, devices) is
``ruo.pairing``.
"""

from __future__ import annotations

import urllib.parse
from dataclasses import dataclass, field
from typing import Protocol

from ruo.pairing import tokenFromUrl

__all__ = [
    "MobileHost",
    "RuoGoApp",
    "RuoGoSession",
    "parseRuoUrl",
    "tokenFromUrl",
]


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


class MobileHost(Protocol):
    """What a native shell provides to Ruo Go."""

    def openUrl(self, url: str) -> None:
        """Show *url* (a web view, a browser tab...)."""

    def close(self) -> None:
        """Leave the app."""


@dataclass
class RuoGoApp:
    """The client session, bound to a host."""

    session: RuoGoSession
    host: MobileHost
    opened: list[str] = field(default_factory=list)

    @classmethod
    def fromAddress(cls, address: str, host: MobileHost) -> RuoGoApp:
        """Build the app for a ``ruo://machine:port`` address."""
        return cls(RuoGoSession(address), host)

    def connect(self) -> str:
        """Open the dev server in the host and return the URL used."""
        url = self.session.webUrl
        self.host.openUrl(url)
        self.opened.append(url)
        return url

    def quit(self) -> None:
        """Close the host."""
        self.host.close()
