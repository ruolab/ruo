"""Tests for the Ruo dev server discovery."""

from __future__ import annotations

import json
import socket

from ruo_web.discovery import QUERY, DiscoveryResponder


def _query(port: int | None, payload: bytes = QUERY, timeout: float = 2.0) -> bytes:
    assert port is not None
    sock = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
    sock.settimeout(timeout)
    try:
        sock.sendto(payload, ("127.0.0.1", port))
        data, _ = sock.recvfrom(1024)
        return data
    finally:
        sock.close()


def test_discovery_answers_with_the_server_address() -> None:
    responder = DiscoveryResponder(webPort=4321, name="test-box", discoveryPort=0)
    assert responder.start()
    try:
        answer = json.loads(_query(responder.port))
        assert answer == {"name": "test-box", "port": 4321}
    finally:
        responder.stop()


def test_discovery_ignores_other_traffic() -> None:
    responder = DiscoveryResponder(webPort=4321, name="test-box", discoveryPort=0)
    assert responder.start()
    try:
        try:
            _query(responder.port, payload=b"hello?", timeout=0.4)
        except TimeoutError:
            pass
        else:  # pragma: no cover - a stray answer fails the test
            raise AssertionError("the responder answered a foreign datagram")
        # Still alive and answering the real query.
        assert json.loads(_query(responder.port))["port"] == 4321
    finally:
        responder.stop()


def test_discovery_stops_cleanly() -> None:
    responder = DiscoveryResponder(webPort=4321, name="test-box", discoveryPort=0)
    assert responder.start()
    responder.stop()
    responder.stop()
    assert responder.port is None
