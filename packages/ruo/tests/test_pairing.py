"""Tests for the Ruo Go pairing tokens (dev server side)."""

from __future__ import annotations


def test_pairing_address_carries_a_reusable_token() -> None:
    from ruo.pairing import PairingStore, tokenFromUrl

    now = [0.0]
    store = PairingStore(clock=lambda: now[0])
    url = store.address("ruo://192.168.1.72:8000")

    assert url.startswith("ruo://192.168.1.72:8000?token=")
    token = tokenFromUrl(url)
    assert token
    assert store.redeem(token)
    # Rescanning the same QR works, and slides the expiry forward.
    now[0] = 550.0
    assert store.redeem(token)
    now[0] = 1100.0
    assert store.redeem(token)


def test_pairing_token_expires_after_ten_minutes() -> None:
    from ruo.pairing import PairingStore, tokenFromUrl

    now = [0.0]
    store = PairingStore(clock=lambda: now[0])
    first = tokenFromUrl(store.address("ruo://192.168.1.72:8000"))
    now[0] = 601.0

    assert not store.redeem(first)
    second = tokenFromUrl(store.address("ruo://192.168.1.72:8000"))
    assert second != first
    assert store.redeem(second)


def test_pairing_token_is_never_displayed() -> None:
    from ruo.pairing import PairingStore

    token = PairingStore().current()
    assert token.value not in repr(token)
    assert token.value not in str(token)


def test_pairing_address_keeps_the_existing_query() -> None:
    from ruo.pairing import PairingStore, tokenFromUrl

    store = PairingStore()
    url = store.address("ruo://192.168.1.72:8000/app?theme=dark")
    assert "theme=dark" in url
    assert url.startswith("ruo://192.168.1.72:8000/app?")
    assert tokenFromUrl(url)
