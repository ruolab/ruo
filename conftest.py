"""Shared pytest configuration."""

from __future__ import annotations

from pathlib import Path

import pytest


def pytest_configure(config: pytest.Config) -> None:
    """Create the project-local temporary directory used by --basetemp."""
    Path(__file__).parent.joinpath("tmp").mkdir(exist_ok=True)
