"""Menubar primitives, shadcn-style."""

from collections.abc import Callable
from typing import Any

from ruo import Element, Text, View, useState
from utils.cn import cn
from utils.renderChildren import renderChildren


MENUBAR_VARIANTS = {
    "default": "h-9 rounded-md border border-border bg-background p-1 shadow-xs",
    "ghost": "bg-transparent p-1",
    "floating": "rounded-md border border-border bg-background p-1 shadow-md",
}

MENUBAR_ITEM_VARIANTS = {"default": "", "destructive": "text-destructive"}


def Menubar(children: Any = None, variant: str = "default", className: str = "") -> Element:
    return (
        <View
            className={cn(
                "flex flex-row items-center gap-1",
                MENUBAR_VARIANTS.get(variant, MENUBAR_VARIANTS["default"]),
                className,
            )}
        >
            {renderChildren(children)}
        </View>
    )


def MenubarMenu(
    trigger: Any = None,
    children: Any = None,
    open: bool | None = None,
    defaultOpen: bool = False,
    onOpenChange: Callable[[bool], None] | None = None,
    className: str = "",
) -> Element:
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
                className="absolute top-full z-50 mt-1 flex w-48 flex-col rounded-md border border-border bg-popover p-1 text-popover-foreground"
            >
                {renderChildren(children)}
            </View>
        )
    return (
        <View className={cn("relative flex flex-col", className)}>
            <View onPress={toggle} className="px-2 py-1">
                {renderChildren(trigger)}
            </View>
            {panel}
        </View>
    )


def MenubarItem(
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
                MENUBAR_ITEM_VARIANTS.get(variant, MENUBAR_ITEM_VARIANTS["default"]),
                className,
            )}
        >
            {renderChildren(children)}
        </View>
    )


def MenubarLabel(children: Any, className: str = "") -> Element:
    return (
        <Text className={cn("px-2 py-1 text-xs font-medium text-muted-foreground", className)}>
            {renderChildren(children)}
        </Text>
    )


def MenubarSeparator(className: str = "") -> Element:
    return <View className={cn("my-1 h-px w-full bg-border", className)} />


def MenubarShortcut(children: Any, className: str = "") -> Element:
    return (
        <Text className={cn("ml-auto text-xs text-muted-foreground", className)}>
            {renderChildren(children)}
        </Text>
    )
