"""Ruo Go pairing: the token and the address carried by the QR code.

The dev server side: the terminal QR code is the only delivery of the token,
which the Ruo Go client redeems on ``/go``. The client itself lives in
``ruo_go`` (see packages/ruo-go).
"""

from __future__ import annotations

import hmac
import secrets
import threading
import time
import urllib.parse
from collections.abc import Callable
from dataclasses import dataclass

__all__ = [
    "PAIRING_TTL",
    "PairingStore",
    "PairingToken",
    "tokenFromUrl",
]


def tokenFromUrl(url: str) -> str | None:
    """The pairing token of *url*, if it carries one.

    >>> tokenFromUrl("ruo://machine:8000?token=abc")
    'abc'
    """
    values = urllib.parse.parse_qs(urllib.parse.urlsplit(url).query).get("token")
    return values[0] if values else None


# A pairing token is short-lived: the QR code on screen is the only delivery.
PAIRING_TTL = 600.0


@dataclass(frozen=True)
class PairingToken:
    """A one-time pairing secret and when it stops being accepted."""

    value: str
    issuedAt: float
    expiresAt: float

    def expired(self, now: float) -> bool:
        return now >= self.expiresAt

    def __repr__(self) -> str:
        # Never show the secret: it only travels inside the QR code.
        return f"PairingToken(expiresAt={self.expiresAt!r})"


class PairingStore:
    """One live pairing token: reusable while used, expiring after *ttl*.

    A rescan of the same QR works (the token is not consumed) and renews
    its expiry, so the printed QR stays valid as long as it is used.
    Thread-safe: the dev server redeems tokens from HTTP handlers while the
    terminal may print a fresh QR at any time.
    """

    def __init__(
        self, ttl: float = PAIRING_TTL, clock: Callable[[], float] = time.monotonic
    ) -> None:
        self.ttl = ttl
        self.clock = clock
        self._lock = threading.Lock()
        self._token: PairingToken | None = None

    def issue(self) -> PairingToken:
        """Replace the live token with a fresh one."""
        with self._lock:
            return self._issue()

    def current(self) -> PairingToken:
        """The live token, issuing one when none is valid."""
        with self._lock:
            token = self._token
            if token is None or token.expired(self.clock()):
                token = self._issue()
            return token

    def redeem(self, value: str | None) -> bool:
        """Accept *value* while it is live: False when unknown or expired.

        The token stays valid and its expiry slides forward: scanning the
        same QR again never fails.
        """
        if not value:
            return False
        with self._lock:
            token = self._token
            if token is None or token.expired(self.clock()):
                return False
            if not hmac.compare_digest(token.value, value):
                return False
            self._token = PairingToken(token.value, token.issuedAt, self.clock() + self.ttl)
            return True

    def address(self, base: str) -> str:
        """*base* (``ruo://machine:port``) with the live pairing token."""
        token = self.current()
        parts = urllib.parse.urlsplit(base)
        query = [
            (name, item)
            for name, item in urllib.parse.parse_qsl(parts.query, keep_blank_values=True)
            if name != "token"
        ]
        query.append(("token", token.value))
        return urllib.parse.urlunsplit(parts._replace(query=urllib.parse.urlencode(query)))

    def _issue(self) -> PairingToken:
        now = self.clock()
        self._token = PairingToken(secrets.token_urlsafe(16), now, now + self.ttl)
        return self._token
