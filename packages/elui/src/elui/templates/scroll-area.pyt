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


SCROLL_AREA_VARIANTS = {
    "default": "",
    "bordered": "rounded-md border border-border",
    "muted": "rounded-md bg-muted/30",
}

SCROLL_BAR_VARIANTS = {"default": "bg-border", "subtle": "bg-muted"}


def ScrollArea(
    children: Any = None,
    orientation: str = "vertical",
    variant: str = "default",
    className: str = "",
) -> Element:
    """A bounded scroll container."""
    return (
        <View
            className={cn(
                "flex flex-col transition-colors",
                SCROLL_ORIENTATIONS.get(orientation, SCROLL_ORIENTATIONS["vertical"]),
                SCROLL_AREA_VARIANTS.get(variant, SCROLL_AREA_VARIANTS["default"]),
                className,
            )}
        >
            {renderChildren(children)}
        </View>
    )


def ScrollBar(
    orientation: str = "vertical",
    variant: str = "default",
    className: str = "",
) -> Element:
    """A thin visual scrollbar for layouts that draw their own."""
    shape = "h-full w-1.5" if orientation == "vertical" else "h-1.5 w-full"
    return (
        <View
            className={cn(
                "rounded-full",
                SCROLL_BAR_VARIANTS.get(variant, SCROLL_BAR_VARIANTS["default"]),
                shape,
                className,
            )}
        />
    )
