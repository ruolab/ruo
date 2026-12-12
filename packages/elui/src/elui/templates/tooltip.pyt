"""Tooltip primitive, shadcn-style."""

from __future__ import annotations

from typing import Any

from ruo import Element, Text, View
from utils.cn import cn
from utils.renderChildren import renderChildren


def Tooltip(
    children: Any = None,
    content: Any = None,
    open: bool = False,
    className: str = "",
) -> Element:
    """A controlled hint bubble shown above its trigger."""
    bubble: list[Element] = []
    if open and content is not None:
        bubble.append(
            <View
                className="absolute bottom-full mb-2 flex flex-row items-center rounded-md bg-foreground px-2 py-1"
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
