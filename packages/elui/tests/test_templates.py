"""Tests that every JSX template transforms and compiles."""

from __future__ import annotations

from pathlib import Path

import pytest

from elui.registry import TEMPLATES
from ruo_lang.transform import transform

TEMPLATE_PATHS = sorted([*TEMPLATES.glob("*.pyt"), *TEMPLATES.glob("icons/*.pyt")])


@pytest.mark.parametrize("path", TEMPLATE_PATHS, ids=lambda path: path.name)
def test_template_transforms_and_compiles(path: Path) -> None:
    source = path.read_text(encoding="utf-8")
    code = transform(source, str(path))
    compile(code, str(path), "exec")


def test_icon_family_template_supports_variants_and_motion() -> None:
    source = (TEMPLATES / "icons" / "academic.pyt").read_text(encoding="utf-8")
    assert "def AcademicCap(" in source
    assert '"solid"' in source
    assert '"mini"' in source
    assert '"micro"' in source
    assert "strokeWidth: float = 1.5" in source, "Heroicons outline style"
    assert 'cornerShape": "squircle"' in source, "iPhone corner shape"
    assert "className={className}" in source
    assert "extraProps={props}" in source


def test_icon_index_exports_every_family() -> None:
    source = (TEMPLATES / "icons" / "__init__.pyt").read_text(encoding="utf-8")
    assert "from .user import *" in source
    assert '"User"' in source
    assert '"AcademicCap"' in source


def test_icon_templates_have_no_module_docstring() -> None:
    for path in (TEMPLATES / "icons").glob("*.pyt"):
        assert not path.read_text(encoding="utf-8").startswith('"""'), path.name


def test_every_outline_icon_uses_the_heroicons_stroke() -> None:
    import re

    icons = 0
    for path in sorted(TEMPLATES.glob("icons/*.pyt")):
        source = path.read_text(encoding="utf-8")
        for match in re.finditer(r"^def ([A-Z]\w*)\(.*?(?=^def |\Z)", source, re.S | re.M):
            body = match.group(0)
            outline = body[body.rfind("return") :]
            name = f"{path.name}:{match.group(1)}"
            assert "strokeWidth: float = 1.5" in body, name
            assert 'viewBox="0 0 24 24"' in outline, name
            assert 'fill="none"' in outline, name
            assert 'strokeLinecap="round"' in outline, name
            assert 'strokeLinejoin="round"' in outline, name
            icons += 1
    assert icons >= 2700
