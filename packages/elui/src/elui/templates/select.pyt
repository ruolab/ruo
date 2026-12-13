"""Select primitive, shadcn-style."""

from __future__ import annotations

from collections.abc import Callable
from typing import Any

from ruo import Element, Text, View, useState
from component.ui.icons import Check, ChevronDown
from utils.cn import cn


def Select(
    items: list[dict[str, Any]] | None = None,
    value: str | None = None,
    defaultValue: str = "",
    placeholder: str = "Select...",
    open: bool | None = None,
    defaultOpen: bool = False,
    onOpenChange: Callable[[bool], None] | None = None,
    onChange: Callable[[str], None] | None = None,
    className: str = "",
) -> Element:
    """A dropdown list; controlled with *value* / *open*, or self-managed."""
    entries = items or []
    internalOpen, setInternalOpen = useState(defaultOpen)
    internalValue, setInternalValue = useState(defaultValue)
    isOpen = open if open is not None else internalOpen
    currentValue = value if value is not None else internalValue
    current = next((entry for entry in entries if str(entry["value"]) == currentValue), None)

    def toggle() -> None:
        nextOpen = not isOpen
        if open is None:
            setInternalOpen(nextOpen)
        if onOpenChange is not None:
            onOpenChange(nextOpen)

    def choose(nextValue: str) -> None:
        if value is None:
            setInternalValue(nextValue)
            setInternalOpen(False)
        if onChange is not None:
            onChange(nextValue)
        if onOpenChange is not None:
            onOpenChange(False)

    options: list[Element] = []
    if isOpen:
        for entry in entries:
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

    return (
        <View className={cn("relative flex flex-col gap-1", className)}>
            <View
                onPress={toggle}
                className="flex h-9 flex-row items-center justify-between rounded-md border border-input px-3"
            >
                <Text
                    className={cn(
                        "text-sm",
                        current is None and "text-muted-foreground" or "text-foreground",
                    )}
                >
                    {str(current.get("label", currentValue)) if current is not None else placeholder}
                </Text>
                <ChevronDown size={16} />
            </View>
            <View
                className={cn(
                    "flex flex-col",
                    isOpen and "rounded-md border border-border bg-popover p-1 shadow-md" or "",
                )}
            >
                {options}
            </View>
        </View>
    )
