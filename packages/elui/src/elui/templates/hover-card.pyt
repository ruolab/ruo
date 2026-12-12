"""Hover card primitive, shadcn-style."""

from typing import Any

from ruo import Element, View
from utils.cn import cn
from utils.renderChildren import renderChildren


def HoverCard(
    children: Any = None,
    content: Any = None,
    open: bool = False,
    className: str = "",
) -> Element:
    """A controlled rich preview shown under its trigger."""
    bubble: list[Element] = []
    if open:
        bubble.append(
            <View
                className="absolute top-full z-50 mt-2 flex w-64 flex-col gap-2 rounded-md border border-border bg-popover p-3 text-popover-foreground"
            >
                {renderChildren(content)}
            </View>
        )
    return (
        <View className={cn("relative inline-flex flex-col", className)}>
            {renderChildren(children)}
            {bubble}
        </View>
    )
