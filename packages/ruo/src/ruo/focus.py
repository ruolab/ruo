"""Focus bookkeeping for modal content."""

from __future__ import annotations

from collections.abc import Sequence
from dataclasses import dataclass

__all__ = ["FocusScope"]


@dataclass
class FocusScope[T]:
    """Remembers where focus was and cycles inside a modal."""

    previous: T | None = None
    index: int = 0

    def activate(self, focusables: Sequence[T], current: T | None = None) -> T | None:
        """Enter the scope; returns the element to focus."""
        self.previous = current
        self.index = 0
        return focusables[0] if focusables else None

    def move(self, focusables: Sequence[T], step: int = 1) -> T | None:
        """Move inside the scope, wrapping around."""
        if not focusables:
            return None
        self.index = (self.index + step) % len(focusables)
        return focusables[self.index]

    def focus(self, focusables: Sequence[T], item: T) -> None:
        """Record that *item* received focus."""
        if item in focusables:
            self.index = focusables.index(item)

    def restore(self) -> T | None:
        """Leave the scope; returns where focus should go back."""
        previous = self.previous
        self.previous = None
        return previous
