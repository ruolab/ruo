"""Tests for input validation helpers."""

from __future__ import annotations

from ruo.validation import inputModeFor, validateValue


def test_text_types() -> None:
    assert validateValue("email", "a@b.co")
    assert not validateValue("email", "a@b")
    assert validateValue("url", "https://ruo.dev")
    assert not validateValue("url", "ruo")
    assert validateValue("tel", "+33 6 12 34 56 78")
    assert not validateValue("tel", "abc")
    assert validateValue("date", "2026-12-13")
    assert not validateValue("date", "13/12/2026")
    assert validateValue("time", "12:30")
    assert not validateValue("time", "12h30")


def test_required_and_empty() -> None:
    assert not validateValue("text", "", required=True)
    assert validateValue("text", "")
    assert validateValue("email", "", required=False)


def test_number_constraints() -> None:
    assert validateValue("number", "5", minimum="1", maximum="10")
    assert not validateValue("number", "0", minimum="1")
    assert not validateValue("number", "11", maximum="10")
    assert not validateValue("number", "abc")
    assert validateValue("number", "6", minimum="0", step="3")
    assert not validateValue("number", "7", minimum="0", step="3")
    assert validateValue("number", "7", minimum="0", step="any")


def test_pattern_and_lengths() -> None:
    assert validateValue("text", "ABC-123", pattern=r"[A-Z]{3}-\d{3}")
    assert not validateValue("text", "abc", pattern=r"[A-Z]{3}")
    assert not validateValue("text", "ab", minLength=3)
    assert not validateValue("text", "abcd", maxLength=3)
    assert validateValue("text", "abc", pattern="[", minLength=1)  # invalid regex ignored


def test_input_mode() -> None:
    assert inputModeFor("email") == "email"
    assert inputModeFor("number") == "numeric"
    assert inputModeFor("tel") == "tel"
    assert inputModeFor("text") == "text"
    assert inputModeFor(None) == "text"
