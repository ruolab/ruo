"""Combobox primitive, shadcn-style."""

from collections.abc import Callable
from typing import Any

from ruo import Element, Text, View
from component.ui.icons import Check
from component.ui.input import Input
from utils.cn import cn


COMBOBOX_VARIANTS = {
    "default": "",
    "popover": "mt-1 rounded-md border border-border bg-popover p-1",
    "inline": "rounded-md bg-muted p-1",
}


def Combobox(
    items: list[dict[str, Any]] | None = None,
    value: str = "",
    query: str = "",
    open: bool = False,
    onQueryChange: Callable[[str], None] | None = None,
    onOpenChange: Callable[[bool], None] | None = None,
    onSelect: Callable[[str], None] | None = None,
    placeholder: str = "Search...",
    variant: str = "default",
    className: str = "",
) -> Element:
    """A searchable select; filtering is driven by the *query* prop."""
    entries = items or []
    filtered = [
        entry
        for entry in entries
        if query.lower() in str(entry.get("label", entry["value"])).lower()
    ]

    def toggle() -> None:
        if onOpenChange is not None:
            onOpenChange(not open)

    def choose(nextValue: str) -> None:
        if onSelect is not None:
            onSelect(nextValue)
        if onOpenChange is not None:
            onOpenChange(False)

    options: list[Element] = []
    if open:
        for entry in filtered:
            entryValue = str(entry["value"])
            selected = entryValue == value
            marker: list[Any] = [Check(size=14)] if selected else []
            options.append(
                <View
                    key={entryValue}
                    onPress={lambda v=entryValue: choose(v)}
                    className={cn(
                        "flex flex-row items-center justify-between px-3 py-2 text-sm",
                        selected and "bg-accent text-accent-foreground" or "",
                    )}
                >
                    <Text>{str(entry.get("label", entryValue))}</Text>
                    {marker}
                </View>
            )

    panel: list[Element] = []
    if options:
        panel.append(
            <View className={cn("flex flex-col", COMBOBOX_VARIANTS.get(variant, ""))}>
                {options}
            </View>
        )
    return (
        <View className={cn("relative flex flex-col gap-1", className)}>
            <View onPress={toggle}>
                <Input value={query} onChange={onQueryChange} placeholder={placeholder} />
            </View>
            {panel}
        </View>
    )
