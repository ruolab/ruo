"""Tabs primitive, shadcn-style."""

from __future__ import annotations

from collections.abc import Callable
from typing import Any

from ruo import Element, Text, View, component, useState
from utils.cn import cn
from utils.renderChildren import renderChildren


@component
def Tabs(
    items: list[dict[str, Any]] | None = None,
    defaultValue: str = "",
    value: str | None = None,
    onChange: Callable[[str], None] | None = None,
    className: str = "",
) -> Element:
    entries = items or []
    fallback = defaultValue or (str(entries[0]["value"]) if entries else "")
    current, setCurrent = useState(fallback)
    active = value if value is not None else current

    def select(nextValue: str) -> None:
        if value is None:
            setCurrent(nextValue)
        if onChange is not None:
            onChange(nextValue)

    triggers: list[Element] = []
    panels: list[Element] = []
    for entry in entries:
        entryValue = str(entry["value"])
        selected = entryValue == active
        triggers.append(
            <View
                onPress={lambda v=entryValue: select(v)}
                className={cn(
                    "px-3 py-1.5 text-sm font-medium",
                    selected and "border-b-2 border-primary text-foreground"
                    or "text-muted-foreground",
                )}
            >
                <Text>{str(entry.get("label", entryValue))}</Text>
            </View>
        )
        if selected:
            panels.append(
                <View className="pt-3">{renderChildren(entry.get("content", []))}</View>
            )
    return (
        <View className={cn("flex flex-col", className)}>
            <View className="flex flex-row gap-1 border-b border-border">{triggers}</View>
            {panels}
        </View>
    )
