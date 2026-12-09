"""Smoke tests: every workspace package is importable."""

import importlib

import pytest

MODULES = (
    "ruo",
    "ruo.cli",
    "ruo_lang",
    "ruo_ui",
    "ruo_router",
    "ruo_toga",
    "ruo_test",
)


@pytest.mark.parametrize("module", MODULES)
def test_importable(module: str) -> None:
    assert importlib.import_module(module) is not None
