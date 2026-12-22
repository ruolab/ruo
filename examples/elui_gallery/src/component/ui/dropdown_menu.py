"""Dropdown menu primitives, shadcn-style."""

from collections.abc import Callable
from typing import Any

from ruo import Element, Text, View, useState
from utils.cn import cn
from utils.renderChildren import renderChildren


def DropdownMenu(
    trigger: Any = None,
    children: Any = None,
    open: bool | None = None,
    defaultOpen: bool = False,
    onOpenChange: Callable[[bool], None] | None = None,
    className: str = "",
) -> Element:
    """A menu anchored below its trigger; controlled or default-open."""
    internal, setInternal = useState(defaultOpen)
    isOpen = open if open is not None else internal

    def toggle() -> None:
        nextOpen = not isOpen
        if open is None:
            setInternal(nextOpen)
        if onOpenChange is not None:
            onOpenChange(nextOpen)

    panel: list[Element] = []
    if isOpen:
        panel.append(
            <View
                className="absolute top-full z-50 mt-1 flex w-48 flex-col rounded-md border border-border bg-popover p-1 text-popover-foreground shadow-md"
            >
                {renderChildren(children)}
            </View>
        )
    return (
        <View className={cn("relative inline-flex flex-col", className)}>
            <View onPress={toggle}>{renderChildren(trigger)}</View>
            {panel}
        </View>
    )


DROPDOWN_ITEM_VARIANTS = {
    "default": "",
    "destructive": "text-destructive",
}


def DropdownMenuItem(
    children: Any,
    onPress: Callable[[], None] | None = None,
    variant: str = "default",
    className: str = "",
) -> Element:
    return (
        <View
            onPress={onPress}
            className={cn(
                "flex flex-row items-center gap-2 rounded-sm px-2 py-1.5",
                DROPDOWN_ITEM_VARIANTS.get(variant, DROPDOWN_ITEM_VARIANTS["default"]),
                className,
            )}
        >
            {renderChildren(children)}
        </View>
    )


def DropdownMenuLabel(children: Any, className: str = "") -> Element:
    return (
        <Text className={cn("px-2 py-1 text-xs font-medium text-muted-foreground", className)}>
            {renderChildren(children)}
        </Text>
    )


def DropdownMenuSeparator(className: str = "") -> Element:
    return <View className={cn("my-1 h-px w-full bg-border", className)} />


def DropdownMenuShortcut(children: Any, className: str = "") -> Element:
    return (
        <Text className={cn("ml-auto text-xs text-muted-foreground", className)}>
            {renderChildren(children)}
        </Text>
    )
