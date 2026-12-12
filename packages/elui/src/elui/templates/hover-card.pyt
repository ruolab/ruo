"""Hover card primitive, shadcn-style."""

from typing import Any

from ruo import Element, View
from utils.cn import cn
from utils.renderChildren import renderChildren


HOVER_CARD_VARIANTS = {
    "default": "border border-border bg-popover",
    "outline": "border border-border bg-transparent",
    "elevated": "border border-border bg-popover shadow-md",
}


def HoverCard(
    children: Any = None,
    content: Any = None,
    open: bool = False,
    variant: str = "default",
    className: str = "",
) -> Element:
    """A controlled rich preview shown under its trigger."""
    bubble: list[Element] = []
    if open:
        bubble.append(
            <View
                className={cn(
                    "absolute top-full z-50 mt-2 flex w-64 flex-col gap-2 rounded-md p-3 text-popover-foreground",
                    HOVER_CARD_VARIANTS.get(variant, HOVER_CARD_VARIANTS["default"]),
                )}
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
