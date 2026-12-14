"""Hover card primitive, shadcn-style."""

from typing import Any

from ruo import Element, View, useState
from utils.cn import cn
from utils.renderChildren import renderChildren


HOVER_CARD_VARIANTS = {
    "default": "border border-border bg-popover shadow-md",
    "outline": "border border-border bg-transparent",
    "elevated": "border border-border bg-popover shadow-md",
}


def HoverCard(
    children: Any = None,
    content: Any = None,
    open: bool | None = None,
    defaultOpen: bool = False,
    variant: str = "default",
    className: str = "",
) -> Element:
    """A rich preview under its trigger; controlled or default-open."""
    internal, setInternal = useState(defaultOpen)
    isOpen = open if open is not None else internal

    def toggle() -> None:
        if open is None:
            setInternal(not isOpen)

    bubble: list[Element] = []
    if isOpen:
        bubble.append(
            <View
                className={cn(
                    "absolute top-full z-50 mt-2 flex w-64 flex-col gap-2 rounded-md p-4 text-popover-foreground",
                    HOVER_CARD_VARIANTS.get(variant, HOVER_CARD_VARIANTS["default"]),
                )}
            >
                {renderChildren(content)}
            </View>
        )
    return (
        <View className={cn("relative inline-flex flex-col", className)}>
            <View onPress={toggle}>{renderChildren(children)}</View>
            {bubble}
        </View>
    )
