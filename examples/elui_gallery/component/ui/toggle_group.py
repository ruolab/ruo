"""Toggle group primitive, shadcn/coss-style."""

from __future__ import annotations

from collections.abc import Callable
from typing import Any

from ruo import Element, View, useState
from component.ui.toggle import Toggle
from utils.cn import cn


def ToggleGroup(
    items: list[dict[str, Any]] | None = None,
    value: str | None = None,
    defaultValue: str = "",
    onChange: Callable[[str], None] | None = None,
    className: str = "",
) -> Element:
    entries = items or []
    internal, setInternal = useState(defaultValue)
    active = value if value is not None else internal

    def choose(nextValue: str) -> None:
        if value is None:
            setInternal(nextValue)
        if onChange is not None:
            onChange(nextValue)

    buttons: list[Element] = []
    for entry in entries:
        entryValue = str(entry["value"])
        buttons.append(
            <Toggle
                pressed={entryValue == active}
                onPressedChange={lambda v=entryValue: choose(v)}
            >
                {entry.get("label", entryValue)}
            </Toggle>
        )
    return <View className={cn("flex flex-row gap-1", className)}>{buttons}</View>
