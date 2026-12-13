"""Toga tests share the process with the GTK4 backends only when GTK is free.

Toga's GTK backend and Ruo's GSk backend load incompatible Gdk versions in the
same process (GTK3 vs GTK4), so tests are skipped once GTK4 has been imported.
Run ``pytest packages/ruo-toga`` alone to exercise them.
"""

from __future__ import annotations

import sys

import pytest


@pytest.fixture(autouse=True)
def _skip_when_gtk4_is_loaded() -> None:
    gtk = sys.modules.get("gi.repository.Gtk")
    if gtk is not None and getattr(gtk, "get_major_version", lambda: 0)() >= 4:
        pytest.skip("Toga's GTK backend cannot coexist with GTK4 in one process")
