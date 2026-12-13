"""Context menu primitives, shadcn-style."""

from collections.abc import Callable
from typing import Any

from ruo import Element, Text, View, useState
from utils.cn import cn
from utils.renderChildren import renderChildren


def ContextMenu(
    trigger: Any = None,
    children: Any = None,
    open: bool | None = None,
    defaultOpen: bool = False,
    x: int = 0,
    y: int = 0,
    onClose: Callable[[], None] | None = None,
    className: str = "",
) -> Element:
    """A menu positioned at (*x*, *y*); controlled or default-open."""
    internal, setInternal = useState(defaultOpen)
    isOpen = open if open is not None else internal

    def toggle() -> None:
        nextOpen = not isOpen
        if open is None:
            setInternal(nextOpen)
        if onClose is not None and not nextOpen:
            onClose()

    panel: list[Element] = []
    if isOpen:
        panel.append(
            <View
                className="absolute z-50 flex w-48 flex-col rounded-md border border-border bg-popover p-1 text-popover-foreground"
                style={{"left": x, "top": y}}
            >
                {renderChildren(children)}
            </View>
        )
    return (
        <View onPress={toggle} className={cn("relative flex flex-col", className)}>
            {renderChildren(trigger)}
            {panel}
        </View>
    )


CONTEXT_MENU_ITEM_VARIANTS = {"default": "", "destructive": "text-destructive"}


def ContextMenuItem(
    children: Any,
    onPress: Callable[[], None] | None = None,
    variant: str = "default",
    className: str = "",
) -> Element:
    return (
        <View
            onPress={onPress}
            className={cn(
                "flex flex-row items-center gap-2 rounded-sm px-2 py-1.5 text-sm",
                CONTEXT_MENU_ITEM_VARIANTS.get(variant, CONTEXT_MENU_ITEM_VARIANTS["default"]),
                className,
            )}
        >
            {renderChildren(children)}
        </View>
    )


def ContextMenuLabel(children: Any, className: str = "") -> Element:
    return (
        <Text className={cn("px-2 py-1 text-xs font-medium text-muted-foreground", className)}>
            {renderChildren(children)}
        </Text>
    )


def ContextMenuSeparator(className: str = "") -> Element:
    return <View className={cn("my-1 h-px w-full bg-border", className)} />


def ContextMenuShortcut(children: Any, className: str = "") -> Element:
    return (
        <Text className={cn("ml-auto text-xs text-muted-foreground", className)}>
            {renderChildren(children)}
        </Text>
    )
