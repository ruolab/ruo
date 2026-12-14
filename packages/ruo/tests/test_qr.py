"""Tests for the dependency-free QR encoder and its terminal rendering."""

from __future__ import annotations

from typing import Any

import pytest

from ruo.qr import qrMatrix, terminalQr

PAIRING = "ruo://192.168.1.72:43537?token=abc123"


def reference(
    data: str,
    error: str = "M",
    mask: int = 0,
    *,
    monkeypatch: pytest.MonkeyPatch,
) -> list[list[bool]]:
    """The same QR code from segno, an independent implementation.

    segno appends a full zero byte of padding even when the bit stream already
    ends on a codeword boundary; the specification only pads unaligned
    streams. The test reference follows the specification so both encoders
    build the same symbols.
    """
    segno = pytest.importorskip("segno")
    from segno import consts, encoder

    def padding(buff: Any, version: int, length: int) -> None:
        if version not in (consts.VERSION_M1, consts.VERSION_M3):
            buff.extend([0] * (-length % 8))

    monkeypatch.setattr(encoder, "write_padding_bits", padding)
    code = segno.make(
        data, error=error.lower(), mode="byte", mask=mask, boost_error=False, micro=False
    )
    return [[bool(cell) for cell in row] for row in code.matrix]


@pytest.mark.parametrize("mask", range(8))
def test_every_mask_matches_segno(mask: int, monkeypatch: pytest.MonkeyPatch) -> None:
    assert qrMatrix(PAIRING, mask=mask) == reference(PAIRING, mask=mask, monkeypatch=monkeypatch)


@pytest.mark.parametrize("length", [1, 5, 16, 17, 32, 33, 60, 100, 140, 180, 213])
def test_every_version_matches_segno(length: int, monkeypatch: pytest.MonkeyPatch) -> None:
    data = ("0123456789abcdefghijklmnopqrstuvwxyz" * 10)[:length]
    assert qrMatrix(data, mask=0) == reference(data, mask=0, monkeypatch=monkeypatch)


@pytest.mark.parametrize("error", ["L", "M", "Q", "H"])
def test_every_error_level_matches_segno(
    error: str, monkeypatch: pytest.MonkeyPatch
) -> None:
    data = "ruo://10.0.0.2:8080?token=xyz"
    assert qrMatrix(data, error=error, mask=0) == reference(
        data, error=error, mask=0, monkeypatch=monkeypatch
    )


def test_terminal_rendering_packs_two_modules_per_cell() -> None:
    matrix = qrMatrix(PAIRING)
    quiet = 2
    width = len(matrix) + 2 * quiet
    art = terminalQr(PAIRING, quiet=quiet)
    lines = art.splitlines()

    assert set(art) <= set(" \u2580\u2584\u2588\n")
    assert len(lines) == (width + 1) // 2
    assert all(len(line) == width for line in lines)
    assert lines[0].strip() == ""
    assert lines[-1].strip() == ""


def test_too_much_data_is_rejected() -> None:
    with pytest.raises(ValueError, match="do not fit"):
        qrMatrix("x" * 300)


def test_unknown_error_level_is_rejected() -> None:
    with pytest.raises(ValueError):
        qrMatrix("x", error="Z")


def test_invalid_mask_is_rejected() -> None:
    with pytest.raises(ValueError):
        qrMatrix("x", mask=8)
