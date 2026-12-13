"""Combobox primitive, shadcn-style."""

from collections.abc import Callable
from typing import Any

from ruo import Element, Text, View, useState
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
    value: str | None = None,
    defaultValue: str = "",
    query: str | None = None,
    defaultQuery: str = "",
    open: bool | None = None,
    defaultOpen: bool = False,
    onQueryChange: Callable[[str], None] | None = None,
    onOpenChange: Callable[[bool], None] | None = None,
    onSelect: Callable[[str], None] | None = None,
    placeholder: str = "Search...",
    variant: str = "default",
    className: str = "",
) -> Element:
    """A searchable select; filtering is driven by the *query* prop."""
    entries = items or []
    internalOpen, setInternalOpen = useState(defaultOpen)
    internalValue, setInternalValue = useState(defaultValue)
    internalQuery, setInternalQuery = useState(defaultQuery)
    isOpen = open if open is not None else internalOpen
    currentValue = value if value is not None else internalValue
    currentQuery = query if query is not None else internalQuery
    filtered = [
        entry
        for entry in entries
        if currentQuery.lower() in str(entry.get("label", entry["value"])).lower()
    ]

    def changeOpen(nextOpen: bool) -> None:
        if open is None:
            setInternalOpen(nextOpen)
        if onOpenChange is not None:
            onOpenChange(nextOpen)

    def changeQuery(nextQuery: str) -> None:
        if query is None:
            setInternalQuery(nextQuery)
        if onQueryChange is not None:
            onQueryChange(nextQuery)

    def toggle() -> None:
        changeOpen(not isOpen)

    def choose(nextValue: str) -> None:
        if value is None:
            setInternalValue(nextValue)
        if onSelect is not None:
            onSelect(nextValue)
        changeOpen(False)

    options: list[Element] = []
    if isOpen:
        for entry in filtered:
            entryValue = str(entry["value"])
            selected = entryValue == currentValue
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
                <Input value={currentQuery} onChange={changeQuery} placeholder={placeholder} />
            </View>
            {panel}
        </View>
    )
