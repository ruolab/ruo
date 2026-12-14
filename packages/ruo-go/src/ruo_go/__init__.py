"""Ruo Go: the mobile client of a Ruo dev server.

The tool-independent part of the client: address parsing, the session and the
contract a native shell (Android/iOS) implements. The PWA served by
``ruo-web`` is the shell that runs today; the native host embeds Python and a
web view (see README).
"""

from __future__ import annotations

from dataclasses import dataclass, field
from typing import Protocol

from ruo_web.go import RuoGoSession, parseRuoUrl, tokenFromUrl

__all__ = ["MobileHost", "RuoGoApp", "RuoGoSession", "parseRuoUrl", "tokenFromUrl"]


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
