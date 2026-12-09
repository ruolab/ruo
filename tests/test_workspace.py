"""Smoke tests: every workspace package is importable."""

import importlib

import pytest

MODULES = (
    "runo",
    "runo_lang",
    "runo_ui",
    "runo_router",
    "runo_cli",
    "runo_toga",
    "runo_test",
)


@pytest.mark.parametrize("module", MODULES)
def test_importable(module: str) -> None:
    assert importlib.import_module(module) is not None
