"""Terminal key commands for the development servers."""

from __future__ import annotations

import atexit
import contextlib
import os
import signal
import sys
from collections.abc import Callable
from typing import Any

__all__ = ["installKeyCommands"]

# Terminal fds with a running key reader, so two servers never split keys.
_owners: set[int] = set()


def installKeyCommands(handle: Callable[[str], None]) -> Callable[[], None]:
    """Read single keys from the terminal (Expo-style dev commands).

    Returns a function restoring the terminal settings.
    """
    try:
        if not sys.stdin.isatty():
            return lambda: None
        import termios
        import threading
        import tty
    except (ImportError, ValueError, OSError):
        return lambda: None
    try:
        fd = sys.stdin.fileno()
        if fd in _owners:
            # Another server in this process already reads the terminal.
            return lambda: None
        saved = termios.tcgetattr(fd)
        tty.setcbreak(fd)
        _owners.add(fd)
    except (termios.error, OSError):
        return lambda: None
    stop = threading.Event()
    restored = False

    def restore() -> None:
        """Put the terminal back in its original mode (idempotent)."""
        nonlocal restored
        if restored:
            return
        restored = True
        stop.set()
        _owners.discard(fd)
        with contextlib.suppress(Exception):
            termios.tcsetattr(fd, termios.TCSADRAIN, saved)

    def loop() -> None:
        import select

        try:
            while not stop.is_set():
                ready, _w, _x = select.select([fd], [], [], 0.25)
                if not ready:
                    continue
                data = os.read(fd, 1)
                if not data:
                    break
                handle(data.decode(errors="ignore"))
        except OSError:
            pass
        finally:
            restore()

    threading.Thread(target=loop, name="ruo-keys", daemon=True).start()
    # Ctrl+C, window close or SIGTERM (from a relaunch) must never leave the
    # user's terminal in cbreak mode.
    atexit.register(restore)
    previous = signal.getsignal(signal.SIGTERM)

    def onTerminate(signum: int, frame: Any) -> None:
        restore()
        if previous is signal.SIG_IGN:
            return
        if callable(previous):
            previous(signum, frame)
            return
        raise SystemExit(128 + signum)

    with contextlib.suppress(ValueError, OSError):
        signal.signal(signal.SIGTERM, onTerminate)
    return restore
