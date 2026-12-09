"""Headless backend and backend conformance kit for Ruo."""

__all__ = ["HeadlessBackend"]


class HeadlessBackend:
    """Host backend that records operations for tests (scaffold)."""

    name: str = "headless"
