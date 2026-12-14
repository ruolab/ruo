"""Ruo Go: the mobile client shell.

The dev server prints ``ruo://<machine>:<port>``. The client only has to turn
that into the web URL of the running app and show it; the rendering happens in
the browser engine (see :mod:`ruo_web.server`).

The native shell (Android/iOS host) is not implemented yet: this module is the
shared, testable part - address parsing, pairing and the client session.
"""

from __future__ import annotations

import hmac
import secrets
import shutil
import subprocess
import sys
import threading
import time
import urllib.parse
from collections.abc import Callable
from dataclasses import dataclass

__all__ = [
    "PAIRING_TTL",
    "PairingStore",
    "PairingToken",
    "RuoGoSession",
    "androidHint",
    "iosHint",
    "launchAndroid",
    "launchIos",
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
    """One live pairing token: single use, expiring after *ttl* seconds.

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
        """Accept *value* once: False when unknown, reused or expired."""
        if not value:
            return False
        with self._lock:
            token = self._token
            if token is None or token.expired(self.clock()):
                return False
            if not hmac.compare_digest(token.value, value):
                return False
            self._token = None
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


def _runLauncher(command: list[str]) -> bool:
    """Run a native launcher command, bounded: False when it cannot open."""
    try:
        result = subprocess.run(command, capture_output=True, timeout=5, check=False)
    except (OSError, subprocess.SubprocessError):
        return False
    return result.returncode == 0


def launchIos(url: str) -> bool:
    """Open *url* in the booted iOS simulator, when there is one.

    The Ruo Go iOS shell registers the ``ruo`` URL scheme; ``simctl openurl``
    hands the address to it.
    """
    if sys.platform != "darwin":
        return False
    xcrun = shutil.which("xcrun")
    if xcrun is None:
        return False
    return _runLauncher([xcrun, "simctl", "openurl", "booted", url])


def launchAndroid(url: str) -> bool:
    """Open *url* on a connected Android device or emulator, when there is one."""
    adb = shutil.which("adb")
    if adb is None:
        return False
    return _runLauncher(
        [adb, "shell", "am", "start", "-a", "android.intent.action.VIEW", "-d", url]
    )


_XTOOL_URL = "https://github.com/xtool-org/xtool"


def iosHint(platform: str | None = None) -> str:
    """How to get Ruo Go running on iOS from this system."""
    name = sys.platform if platform is None else platform
    if name == "darwin":
        return "install Xcode and boot an iOS simulator, then press i again"
    if name.startswith("linux"):
        if shutil.which("xtool"):
            return (
                "xtool is installed: connect an iPhone (Developer Mode), run "
                "`xtool auth login` once, then `xtool dev` in packages/ruo-go/ios"
            )
        return (
            "install xtool to build the iOS shell on Linux "
            f"({_XTOOL_URL}#installation), with the Darwin SDK and a Swift toolchain"
        )
    if name.startswith(("win", "cygwin", "msys")):
        return (
            "iOS builds need macOS or Linux with xtool: use a Mac, a Linux machine "
            f"({_XTOOL_URL}), or the web client"
        )
    return "no iOS client on this system: scan the QR code with Ruo Go"


def androidHint(platform: str | None = None) -> str:
    """How to get Ruo Go running on Android from this system."""
    name = sys.platform if platform is None else platform
    if shutil.which("adb"):
        return "connect an Android device or start an emulator, then press a again"
    if name.startswith(("win", "linux", "darwin")):
        return "install Android platform-tools for adb, or Android Studio"
    return "no Android client on this system: scan the QR code with Ruo Go"
