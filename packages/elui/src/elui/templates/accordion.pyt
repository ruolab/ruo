"""Accordion primitive, shadcn-style."""

from __future__ import annotations

from collections.abc import Callable
from typing import Any

from ruo import Element, Text, View, useState
from component.ui.icons import ChevronDown, ChevronUp
from utils.cn import cn
from utils.renderChildren import renderChildren


def Accordion(
    items: list[dict[str, Any]] | None = None,
    value: str | None = None,
    defaultValue: str | None = None,
    onChange: Callable[[str | None], None] | None = None,
    className: str = "",
) -> Element:
    """Accordion; controlled with *value* ("" closes all), else *defaultValue*."""
    entries = items or []
    internal, setInternal = useState(defaultValue or "")
    active = value if value is not None else internal
    rows: list[Element] = []
    for entry in entries:
        entryValue = str(entry["value"])
        opened = entryValue == active

        def select(v: str = entryValue, o: bool = opened) -> None:
            nextValue = None if o else v
            if value is None:
                setInternal(nextValue or "")
            if onChange is not None:
                onChange(nextValue)

        marker: list[Any] = [ChevronUp(size=16)] if opened else [ChevronDown(size=16)]
        body: list[Element] = []
        if opened:
            body.append(
                <View className="pb-3">{renderChildren(entry.get("content", []))}</View>
            )
        rows.append(
            <View key={entryValue} className="flex flex-col border-b border-border">
                <View
                    onPress={select}
                    className="flex flex-row items-center justify-between py-3"
                >
                    <Text className="text-sm font-medium">
                        {str(entry.get("title", entryValue))}
                    </Text>
                    {marker}
                </View>
                {body}
            </View>
        )
    return <View className={cn("flex w-full flex-col", className)}>{rows}</View>
