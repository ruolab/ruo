"""Local network information."""

from __future__ import annotations

import socket

__all__ = ["localAddress"]


def localAddress() -> str:
    """The address of this machine on the local network.

    Connecting a UDP socket only asks the kernel for the route: no packet is
    sent. Falls back to the loopback address when there is no network.
    """
    try:
        probe = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
    except OSError:
        return "127.0.0.1"
    try:
        probe.connect(("192.0.2.1", 9))  # TEST-NET-1, never routed
        return str(probe.getsockname()[0])
    except OSError:
        return "127.0.0.1"
    finally:
        probe.close()
