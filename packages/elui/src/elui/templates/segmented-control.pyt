"""Segmented control, shadcn/coss-style."""

from collections.abc import Callable
from typing import Any

from ruo import Element, Text, View
from utils.cn import cn


def SegmentedControl(
    items: list[dict[str, Any]] | None = None,
    value: str = "",
    onChange: Callable[[str], None] | None = None,
    className: str = "",
) -> Element:
    """A controlled row of mutually exclusive options."""
    entries = items or []
    segments: list[Element] = []
    for entry in entries:
        entryValue = str(entry["value"])
        active = entryValue == value
        segments.append(
            <View
                key={entryValue}
                onPress={lambda v=entryValue: onChange(v) if onChange is not None else None}
                className={cn(
                    "flex flex-1 items-center justify-center rounded-sm px-3 py-1",
                    active and "bg-background text-foreground" or "text-muted-foreground",
                )}
            >
                <Text className="text-sm">{str(entry.get("label", entryValue))}</Text>
            </View>
        )
    return (
        <View className={cn("flex flex-row gap-1 rounded-md bg-muted p-1", className)}>
            {segments}
        </View>
    )
