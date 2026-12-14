"""Tooltip primitive, shadcn-style."""

from __future__ import annotations

from typing import Any

from ruo import Element, Text, View, useState
from utils.cn import cn
from utils.renderChildren import renderChildren


def Tooltip(
    children: Any = None,
    content: Any = None,
    open: bool | None = None,
    defaultOpen: bool = False,
    className: str = "",
) -> Element:
    """A hint bubble above its trigger; controlled or default-open."""
    internal, setInternal = useState(defaultOpen)
    isOpen = open if open is not None else internal
    bubble: list[Element] = []
    if isOpen and content is not None:
        bubble.append(
            <View
                className="absolute bottom-full mb-2 flex flex-row items-center rounded-md bg-foreground px-3 py-1.5"
            >
                <Text className="text-xs text-background">{renderChildren(content)}</Text>
            </View>
        )
    return (
        <View className={cn("relative inline-flex flex-col items-center", className)}>
            {renderChildren(children)}
            {bubble}
        </View>
    )
