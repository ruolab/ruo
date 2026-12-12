"""Toggle group primitive, shadcn/coss-style."""

from __future__ import annotations

from collections.abc import Callable
from typing import Any

from ruo import Element, View, component
from component.ui.toggle import Toggle
from utils.cn import cn


@component
def ToggleGroup(
    items: list[dict[str, Any]] | None = None,
    value: str | None = None,
    onChange: Callable[[str], None] | None = None,
    className: str = "",
) -> Element:
    entries = items or []
    buttons: list[Element] = []
    for entry in entries:
        entryValue = str(entry["value"])
        buttons.append(
            <Toggle
                pressed={entryValue == value}
                onPressedChange={lambda v=entryValue: onChange(v) if onChange else None}
            >
                {entry.get("label", entryValue)}
            </Toggle>
        )
    return <View className={cn("flex flex-row gap-1", className)}>{buttons}</View>
