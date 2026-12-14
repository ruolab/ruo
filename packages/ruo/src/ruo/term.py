"""Terminal error output: a compact, colored block for the dev logger.

Reads like the Rust/Cargo or Next.js CLI: the message, where it happened, the
source around the failing line with a caret, and a fix hint when one is known.
"""

from __future__ import annotations

import os
import sys

from ruo.inspector import codeFrame, errorLocation

__all__ = ["formatError", "printError"]

_FIXES = (
    (
        "text children must be inside",
        "Wrap the text in <Text>...</Text> (only Text, Button and Link accept raw text).",
    ),
    (
        "hooks can only be called inside a component",
        "Call hooks from a component rendered by Ruo (or el(Component)), "
        "not from a plain function.",
    ),
    (
        "invalid syntax",
        "Fix the syntax error on that line: a bracket, a colon or a partial edit from your editor.",
    ),
    (
        "is not defined",
        "The name is missing: add its import (and check the module path).",
    ),
    (
        "cannot import name",
        "The import name does not exist in that module: check its spelling or export.",
    ),
    (
        "No module named",
        "The module is not available: install it or fix the path in the import.",
    ),
)


def _fix(message: str) -> str:
    lower = message.lower()
    for needle, hint in _FIXES:
        if needle.lower() in lower:
            return hint
    return "Fix the error above and save: the app reloads automatically."


def _supportsColor() -> bool:
    return (
        sys.stderr.isatty()
        and os.environ.get("TERM", "") not in ("", "dumb")
        and "NO_COLOR" not in os.environ
    )


def formatError(message: str, details: str = "") -> str:
    """The error block as text, colored when the terminal supports it."""
    colors = _supportsColor()
    red = "\x1b[1;31m" if colors else ""
    dim = "\x1b[2m" if colors else ""
    bold = "\x1b[1m" if colors else ""
    cyan = "\x1b[36m" if colors else ""
    reset = "\x1b[0m" if colors else ""

    location = ""
    frame = []
    path, line = errorLocation(details)
    if path is not None and line is not None:
        location = f"{path}:{line}"
        frame = codeFrame(path, line, context=2)

    lines = [f"{red}\u2a2f {message}{reset}"]
    if location:
        lines.append(f"  {dim}\u2502{reset} {bold}{location}{reset}")
    if frame:
        lines.append(f"  {dim}\u2502{reset}")
        for row in frame:
            if row.startswith(">"):
                lines.append(f"  {red}{row}{reset}")
                caret = " " * (row.index("|") + 2) + "^" * max(len(row) - row.index("|") - 2, 1)
                lines.append(f"  {red}{caret}{reset}")
            else:
                lines.append(f"  {dim}{row}{reset}")
    lines.append(f"  {dim}\u2502{reset}")
    lines.append(f"  {cyan}fix:{reset} {_fix(message)}")
    return "\n".join(lines)


def printError(message: str, details: str = "") -> None:
    """Print the error block to stderr."""
    print(formatError(message, details), file=sys.stderr, flush=True)
