"""Tests for the terminal error output."""

from __future__ import annotations

from pathlib import Path

from ruo.term import formatError


def test_format_error_shows_the_file_the_line_and_a_fix(tmp_path: Path) -> None:
    source = tmp_path / "screen.py"
    source.write_text("def Home():\n    return View(children=['x'])\n")
    details = (
        "Traceback (most recent call last):\n"
        f'  File "{source}", line 2, in Home\n'
        "    return View(children=['x'])\n"
        "TypeError: text children must be inside <Text>, <Button> or <Link>"
    )

    output = formatError("TypeError: text children must be inside", details)

    assert "\u2a2f TypeError" in output
    assert f"{source}:2" in output
    assert "return View(children=['x'])" in output
    assert "^" in output  # the caret under the failing line
    assert "fix:" in output
    assert "<Text>" in output  # the known hint
    # No escapes when the output is not a terminal.
    assert "\x1b[" not in output


def test_format_error_unknown_location() -> None:
    output = formatError("something went wrong")
    assert "something went wrong" in output
    assert "fix:" in output


def test_error_location_prefers_the_application_file(tmp_path: Path) -> None:
    from ruo.inspector import errorLocation

    app_file = tmp_path / "screen.py"
    app_file.write_text("x = 1\n")
    framework = Path(__import__("ruo").__file__ or "").parent / "runtime.py"
    details = (
        "Traceback (most recent call last):\n"
        f'  File "{app_file}", line 3, in Home\n'
        "    return View(children=['x'])\n"
        f'  File "{framework}", line 2788, in _reconcile\n'
        '    raise TypeError("text children must be inside <Text>")\n'
        "TypeError: text children must be inside <Text>"
    )
    assert errorLocation(details) == (str(app_file), 3)
