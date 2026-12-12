"""Tests that every JSX template transforms and compiles."""

from __future__ import annotations

from pathlib import Path

import pytest

from elui.registry import TEMPLATES
from ruo_lang.transform import transform

TEMPLATE_PATHS = sorted(TEMPLATES.glob("*.pyt"))


@pytest.mark.parametrize("path", TEMPLATE_PATHS, ids=lambda path: path.name)
def test_template_transforms_and_compiles(path: Path) -> None:
    source = path.read_text(encoding="utf-8")
    code = transform(source, str(path))
    compile(code, str(path), "exec")


def test_icon_template_keeps_its_icon_set() -> None:
    source = (TEMPLATES / "icon.pyt").read_text(encoding="utf-8")
    assert "ICON_NODES" in source
    assert '"house"' in source, "Lucide icons"
    assert '"search"' in source
    assert '"academic-cap"' in source, "Heroicons-only icons"
    assert "strokeWidth: float = 1.5" in source, "Heroicons outline style"
    assert "def iconNames()" in source
    assert source.count('": [') >= 2700
