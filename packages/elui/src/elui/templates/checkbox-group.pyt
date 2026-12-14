"""Checkbox group primitive, shadcn/coss-style."""

from collections.abc import Callable
from typing import Any

from ruo import Element, Text, View
from component.ui.checkbox import Checkbox
from utils.cn import cn


def CheckboxGroup(
    items: list[dict[str, Any]] | None = None,
    value: list[str] | None = None,
    onChange: Callable[[list[str]], None] | None = None,
    disabled: bool = False,
    variant: str = "default",
    className: str = "",
) -> Element:
    """A controlled group of checkboxes sharing one value list."""
    entries = items or []
    selected = list(value or [])
    rows: list[Element] = []
    for entry in entries:
        entryValue = str(entry["value"])

        def toggle(checked: bool, v: str = entryValue) -> None:
            if onChange is None:
                return
            nextValues = [item for item in selected if item != v]
            if checked:
                nextValues.append(v)
            onChange(nextValues)

        rows.append(
            <View
                key={entryValue}
                className={cn(
                    "flex flex-row items-center gap-2",
                    variant == "card" and "rounded-md border border-border p-2" or "",
                )}
            >
                <Checkbox
                    checked={entryValue in selected}
                    onCheckedChange={lambda checked, v=entryValue: toggle(checked, v)}
                    disabled={disabled}
                />
                <Text className="text-sm">{str(entry.get("label", entryValue))}</Text>
            </View>
        )
    return <View className={cn("flex flex-col gap-2", className)}>{rows}</View>
