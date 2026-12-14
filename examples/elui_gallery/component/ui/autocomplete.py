"""Autocomplete primitive, shadcn/coss-style."""

from collections.abc import Callable
from typing import Any

from ruo import Element, Text, View
from component.ui.input import Input
from utils.cn import cn


def Autocomplete(
    items: list[dict[str, Any]] | None = None,
    value: str = "",
    open: bool = False,
    onValueChange: Callable[[str], None] | None = None,
    onOpenChange: Callable[[bool], None] | None = None,
    onSelect: Callable[[str], None] | None = None,
    placeholder: str = "Search...",
    emptyText: str = "No results.",
    variant: str = "default",
    className: str = "",
) -> Element:
    """A free-text input with filtered suggestions."""
    entries = items or []
    filtered = [
        entry
        for entry in entries
        if value.lower() in str(entry.get("label", entry["value"])).lower()
    ]

    def choose(nextValue: str) -> None:
        if onSelect is not None:
            onSelect(nextValue)
        if onOpenChange is not None:
            onOpenChange(False)

    options: list[Element] = []
    if open:
        for entry in filtered:
            entryValue = str(entry["value"])
            options.append(
                <View
                    key={entryValue}
                    onPress={lambda v=entryValue: choose(v)}
                    className="px-3 py-2 text-sm"
                >
                    <Text>{str(entry.get("label", entryValue))}</Text>
                </View>
            )
        if not options:
            options.append(
                <View className="px-3 py-2">
                    <Text className="text-sm text-muted-foreground">{emptyText}</Text>
                </View>
            )

    panel: list[Element] = []
    if open:
        panel.append(
            <View
                className={cn(
                    "flex flex-col",
                    "rounded-md border border-border bg-popover p-1" if variant == "popover" else "",
                )}
            >
                {options}
            </View>
        )
    return (
        <View className={cn("relative flex flex-col gap-1", className)}>
            <Input value={value} onChange={onValueChange} placeholder={placeholder} />
            {panel}
        </View>
    )
