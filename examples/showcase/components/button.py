"""Button primitives, shadcn-style."""

from __future__ import annotations

from collections.abc import Callable
from typing import Any

from ruo import Button as RuoButton
from ruo import Element, component


def _classes(*parts: str) -> str:
    return " ".join(part for part in parts if part)


@component
def Button(
    children: Any,
    onPress: Callable[[], None] | None = None,
    variant: str = "default",
    className: str = "",
) -> Element:
    return (
        <RuoButton
            className={_classes("button", f"button-{variant}", className)}
            onPress={onPress}
        >
            {children}
        </RuoButton>
    )
