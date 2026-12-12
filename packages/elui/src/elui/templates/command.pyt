"""Command palette primitive, shadcn/coss-style."""

from collections.abc import Callable
from typing import Any

from ruo import Element, Text, View
from component.ui.input import Input
from utils.cn import cn


COMMAND_VARIANTS = {
    "default": "border border-border bg-popover",
    "floating": "border border-border bg-popover shadow-md",
    "inline": "bg-transparent",
}


def Command(
    items: list[dict[str, Any]] | None = None,
    query: str = "",
    onQueryChange: Callable[[str], None] | None = None,
    onSelect: Callable[[str], None] | None = None,
    placeholder: str = "Type a command...",
    emptyText: str = "No results.",
    variant: str = "default",
    className: str = "",
) -> Element:
    """A controlled command palette: search field, grouped results, empty state."""
    entries = items or []
    filtered = [
        entry
        for entry in entries
        if query.lower() in str(entry.get("label", entry["value"])).lower()
    ]
    rows: list[Element] = []
    lastGroup: str | None = None
    for entry in filtered:
        group = entry.get("group")
        if group is not None and group != lastGroup:
            rows.append(
                <View key={f"group-{group}"} className="px-2 py-1">
                    <Text className="text-xs font-medium text-muted-foreground">
                        {str(group)}
                    </Text>
                </View>
            )
            lastGroup = str(group)
        entryValue = str(entry["value"])
        rows.append(
            <View
                key={entryValue}
                onPress={lambda v=entryValue: onSelect(v) if onSelect is not None else None}
                className="flex flex-row items-center gap-2 rounded-sm px-2 py-1.5"
            >
                <Text className="text-sm">{str(entry.get("label", entryValue))}</Text>
            </View>
        )
    if not rows:
        rows.append(
            <View className="px-2 py-6">
                <Text className="text-sm text-muted-foreground">{emptyText}</Text>
            </View>
        )
    return (
        <View
            className={cn(
                "flex flex-col gap-1 rounded-md p-1 text-popover-foreground",
                COMMAND_VARIANTS.get(variant, COMMAND_VARIANTS["default"]),
                className,
            )}
        >
            <Input value={query} onChange={onQueryChange} placeholder={placeholder} />
            {rows}
        </View>
    )
