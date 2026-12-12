"""Smoke tests: every workspace package is importable."""

import importlib

import pytest

MODULES = (
    "elui",
    "ruo",
    "ruo.cli",
    "ruo_lang",
    "ruo_ui",
    "ruo_router",
    "ruo_toga",
    "ruo_test",
)

OPTIONAL_DEPENDENCIES = {"ruo_toga": "toga"}


@pytest.mark.parametrize("module", MODULES)
def test_importable(module: str) -> None:
    dependency = OPTIONAL_DEPENDENCIES.get(module)
    if dependency is not None:
        pytest.importorskip(dependency)
    assert importlib.import_module(module) is not None
