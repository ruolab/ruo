"""Collect Tailwind arbitrary-value tokens from the gallery sources."""

from __future__ import annotations

import re
from pathlib import Path

_ARBITRARY = re.compile(r"[a-z][a-z0-9-]*-\[[^\]]+\]")


def _plausible(token: str) -> bool:
    """Skip docstring examples such as ``prefix-[value]``."""
    value = token.split("[", 1)[1].rstrip("]")
    return any(char.isdigit() for char in value) or value.startswith(
        ("#", "var(", "calc(", "color(")
    )


def arbitraryClasses(root: Path) -> list[str]:
    """Return every ``prefix-[value]`` class used in Python sources under *root*.

    Arbitrary values cannot be enumerated by the Tailwind subset generator, so
    the app passes the tokens it actually uses to ``tailwindCss(extraClasses)``.
    """
    tokens: set[str] = set()
    for path in root.rglob("*.py"):
        tokens.update(_ARBITRARY.findall(path.read_text(encoding="utf-8")))
    return sorted(token for token in tokens if _plausible(token))
