"""Small helpers shared by the rs-code components."""

from __future__ import annotations


def keyName(event: object) -> str:
    """The key of a keydown, prefixed by its modifiers when reported.

    Backends that only send the key name ("Enter") keep it unchanged; the
    web backend sends a KeyboardEvent, so "ctrl+s" reaches the shortcuts.
    Shift is left out: it only changes the case of a printable key.
    """
    key = getattr(event, "key", event)
    if not isinstance(key, str):
        return ""
    modifiers = getattr(event, "modifiers", frozenset())
    names = [name for name in ("ctrl", "meta", "alt") if name in modifiers]
    # Shift only matters for named keys (selection) and for Ctrl chords
    # (Ctrl+Shift+T); a printable key already carries its shifted character.
    if "shift" in modifiers and (len(key) > 1 or "ctrl" in modifiers or "meta" in modifiers):
        names.append("shift")
    if not names or not key:
        return key
    return "+".join((*names, key.lower() if len(key) == 1 else key))


def baseName(path: str) -> str:
    """The last segment of a slash path."""
    return path.rsplit("/", 1)[-1]
