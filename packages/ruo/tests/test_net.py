"""Tests for the local network helper."""

from __future__ import annotations

import ipaddress

from ruo.net import localAddress


def test_local_address_is_an_ip() -> None:
    assert ipaddress.ip_address(localAddress())
