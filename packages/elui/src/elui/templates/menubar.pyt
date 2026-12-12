"""Menubar primitives, shadcn-style."""

from collections.abc import Callable
from typing import Any

from ruo import Element, Text, View
from utils.cn import cn
from utils.renderChildren import renderChildren


def Menubar(children: Any = None, className: str = "") -> Element:
    return (
        <View
            className={cn(
                "flex flex-row items-center gap-1 rounded-md border border-border bg-background p-1",
                className,
            )}
        >
            {renderChildren(children)}
        </View>
    )


def MenubarMenu(
    trigger: Any = None,
    children: Any = None,
    open: bool = False,
    onOpenChange: Callable[[bool], None] | None = None,
    className: str = "",
) -> Element:
    def toggle() -> None:
        if onOpenChange is not None:
            onOpenChange(not open)

    panel: list[Element] = []
    if open:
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
    className: str = "",
) -> Element:
    return (
        <View
            onPress={onPress}
            className={cn("flex flex-row items-center gap-2 rounded-sm px-2 py-1.5", className)}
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
