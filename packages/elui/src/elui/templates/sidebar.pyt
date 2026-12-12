"""Sidebar primitives, shadcn-style."""

from collections.abc import Callable
from typing import Any

from ruo import Element, Text, View
from utils.cn import cn
from utils.renderChildren import renderChildren


def Sidebar(
    children: Any = None,
    open: bool = True,
    collapsible: str = "icon",
    className: str = "",
) -> Element:
    """A sidebar that collapses to icons, slides away or keeps its width."""
    if open or collapsible == "none":
        width = "w-56"
    elif collapsible == "offcanvas":
        width = "hidden"
    else:
        width = "w-14"
    return (
        <View
            className={cn(
                "flex flex-col gap-2 border-r border-border bg-background p-2",
                width,
                className,
            )}
        >
            {renderChildren(children)}
        </View>
    )


def SidebarHeader(children: Any = None, className: str = "") -> Element:
    return (
        <View className={cn("flex flex-col gap-1 p-1", className)}>{renderChildren(children)}</View>
    )


def SidebarContent(children: Any = None, className: str = "") -> Element:
    return (
        <View className={cn("flex flex-1 flex-col gap-1 overflow-y-auto", className)}>
            {renderChildren(children)}
        </View>
    )


def SidebarFooter(children: Any = None, className: str = "") -> Element:
    return (
        <View className={cn("flex flex-col gap-1 border-t border-border pt-2", className)}>
            {renderChildren(children)}
        </View>
    )


def SidebarGroup(children: Any = None, className: str = "") -> Element:
    return (
        <View className={cn("flex flex-col gap-1", className)}>{renderChildren(children)}</View>
    )


def SidebarGroupLabel(children: Any = None, className: str = "") -> Element:
    return (
        <Text className={cn("px-2 py-1 text-xs font-medium text-muted-foreground", className)}>
            {renderChildren(children)}
        </Text>
    )


def SidebarItem(
    children: Any = None,
    icon: Any = None,
    active: bool = False,
    onPress: Callable[[], None] | None = None,
    className: str = "",
) -> Element:
    iconSlot: list[Element] = []
    if icon is not None:
        iconSlot.append(icon)
    return (
        <View
            onPress={onPress}
            className={cn(
                "flex flex-row items-center gap-2 rounded-md px-2 py-1.5 text-sm",
                active and "bg-accent text-accent-foreground" or "",
                className,
            )}
        >
            {iconSlot}
            {renderChildren(children)}
        </View>
    )
