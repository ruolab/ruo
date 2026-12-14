"""Find Ruo dev servers on the local network.

Ruo Go broadcasts a UDP query on ``DISCOVERY_PORT``; every Ruo dev server
hearing it answers with its name and HTTP port. No external service and no
dependency: the broadcast reaches each server, and each one answers for
itself from the address the query came from.
"""

from __future__ import annotations

import json
import socket
import threading

__all__ = ["DISCOVERY_PORT", "QUERY", "DiscoveryResponder"]

#: The port Ruo Go broadcasts to. One well-known port, not the HTTP one.
DISCOVERY_PORT = 42800

#: What Ruo Go sends. Anything else on the port is ignored.
QUERY = b"ruo?"


class DiscoveryResponder:
    """Answers Ruo Go's broadcast with this server's address.

    Optional: when the port is already held by another Ruo server, the
    listener simply does not start and the client still has the QR code and
    its recent projects.
    """

    def __init__(self, webPort: int, name: str, discoveryPort: int = DISCOVERY_PORT) -> None:
        self.webPort = webPort
        self.name = name
        self._requested = discoveryPort
        self._socket: socket.socket | None = None
        self._thread: threading.Thread | None = None

    @property
    def port(self) -> int | None:
        """The bound discovery port, once started."""
        return None if self._socket is None else self._socket.getsockname()[1]

    def start(self) -> bool:
        """Listen on the discovery port; False if it cannot be bound."""
        sock = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
        # Several Ruo servers may run on one machine: share the port.
        sock.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
        try:
            sock.bind(("", self._requested))
        except OSError:
            sock.close()
            return False
        # A timeout so stop() is noticed even where close() cannot wake recv.
        sock.settimeout(0.5)
        self._socket = sock
        self._thread = threading.Thread(target=self._serve, name="ruo-discovery", daemon=True)
        self._thread.start()
        return True

    def _serve(self) -> None:
        sock = self._socket
        if sock is None:  # pragma: no cover - start() always sets it
            return
        while True:
            try:
                data, address = sock.recvfrom(1024)
            except TimeoutError:
                continue
            except OSError:
                return
            if data.strip() != QUERY:
                continue
            answer = json.dumps({"name": self.name, "port": self.webPort}).encode()
            try:
                sock.sendto(answer, address)
            except OSError:
                return

    def stop(self) -> None:
        """Stop answering. Safe to call when never started."""
        sock, self._socket = self._socket, None
        if sock is not None:
            sock.close()
