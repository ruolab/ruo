"""Scroll area primitive, shadcn-style."""

from typing import Any

from ruo import Element, View
from utils.cn import cn
from utils.renderChildren import renderChildren

SCROLL_ORIENTATIONS = {
    "vertical": "overflow-y-auto",
    "horizontal": "overflow-x-auto",
    "both": "overflow-auto",
}


def ScrollArea(
    children: Any = None,
    orientation: str = "vertical",
    className: str = "",
) -> Element:
    """A bounded scroll container."""
    return (
        <View
            className={cn(
                "flex flex-col",
                SCROLL_ORIENTATIONS.get(orientation, SCROLL_ORIENTATIONS["vertical"]),
                className,
            )}
        >
            {renderChildren(children)}
        </View>
    )


def ScrollBar(orientation: str = "vertical", className: str = "") -> Element:
    """A thin visual scrollbar for layouts that draw their own."""
    base = "rounded-full bg-border"
    shape = "h-full w-1.5" if orientation == "vertical" else "h-1.5 w-full"
    return <View className={cn(base, shape, className)} />
