"""Every Tailwind class an ELUI template uses must exist in the generated CSS."""

from __future__ import annotations

import re
from importlib.resources import files
from typing import Any

from elui.registry import TEMPLATES

#: Strings that look like class lists but are variant or option names.
_NOT_CLASSES = frozenset(
    {
        "icon-xs",
        "icon-sm",
        "icon-lg",
        "top-left",
        "top-right",
        "bottom-left",
        "bottom-right",
    }
)
_TOKEN = re.compile(r"!?[a-z0-9\-:/.\[\]%#()_*&>@=,]+")


def _tailwindCss() -> str:
    source = files("ruo").joinpath("registry_templates/tailwind.pyt").read_text("utf-8")
    namespace: dict[str, Any] = {"__name__": "tailwind_template"}
    exec(compile(source, "tailwind.pyt", "exec"), namespace)
    return str(namespace["tailwindCss"]())


def _classNames(css: str) -> set[str]:
    return {re.sub(r"\\(.)", r"\1", name) for name in re.findall(r"\.((?:\\.|[\w-])+)", css)}


def _templateTokens() -> set[str]:
    tokens: set[str] = set()
    for path in TEMPLATES.glob("*.pyt"):
        for literal in re.findall(r'"([^"\n]*)"', path.read_text("utf-8")):
            parts = literal.split()
            if (
                parts
                and all(_TOKEN.fullmatch(part) for part in parts)
                and any("-" in part for part in parts)
            ):
                tokens.update(parts)
    return tokens - _NOT_CLASSES


def test_template_classes_are_generated() -> None:
    theme = (TEMPLATES / "style.css.t").read_text("utf-8")
    known = _classNames(_tailwindCss() + theme)
    missing = sorted(
        token
        for token in _templateTokens()
        if token not in known and token.split(":")[-1].lstrip("!") not in known
    )
    assert missing == []
