"""Popover primitive, shadcn-style."""

from __future__ import annotations

from collections.abc import Callable
from typing import Any

from ruo import Element, View, useState
from utils.cn import cn
from utils.renderChildren import renderChildren


def Popover(
    children: Any = None,
    content: Any = None,
    open: bool | None = None,
    defaultOpen: bool = False,
    onClose: Callable[[], None] | None = None,
    className: str = "",
) -> Element:
    """A panel anchored below its trigger; controlled or default-open."""
    internal, setInternal = useState(defaultOpen)
    isOpen = open if open is not None else internal
    panel: list[Element] = []
    if isOpen:
        panel.append(
            <View
                className="absolute top-full z-50 mt-2 flex w-full flex-col gap-2 rounded-md border border-border bg-popover p-4 text-popover-foreground shadow-md"
            >
                {renderChildren(content)}
            </View>
        )
    return (
        <View className={cn("relative flex flex-col", className)}>
            {renderChildren(children)}
            {panel}
        </View>
    )
