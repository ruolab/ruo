"""Navigation menu primitives, shadcn-style."""

from collections.abc import Callable
from typing import Any

from ruo import Element, View
from component.ui.icons import ChevronDown
from utils.cn import cn
from utils.renderChildren import renderChildren


NAVIGATION_MENU_VARIANTS = {
    "default": "",
    "pills": "rounded-full bg-muted p-1",
    "underline": "border-b border-border",
}


def NavigationMenu(
    children: Any = None,
    variant: str = "default",
    className: str = "",
) -> Element:
    return (
        <View
            className={cn(
                "flex max-w-max flex-1 flex-row items-center justify-center",
                NAVIGATION_MENU_VARIANTS.get(variant, NAVIGATION_MENU_VARIANTS["default"]),
                className,
            )}
        >
            {renderChildren(children)}
        </View>
    )


def NavigationMenuList(children: Any = None, className: str = "") -> Element:
    return (
        <View className={cn("flex flex-1 flex-row items-center justify-center gap-1", className)}>
            {renderChildren(children)}
        </View>
    )


def NavigationMenuItem(children: Any = None, className: str = "") -> Element:
    return (
        <View className={cn("relative flex flex-col", className)}>
            {renderChildren(children)}
        </View>
    )


def NavigationMenuTrigger(
    children: Any = None,
    open: bool = False,
    onPress: Callable[[], None] | None = None,
    className: str = "",
) -> Element:
    return (
        <View
            onPress={onPress}
            className={cn("flex flex-row items-center gap-1 px-3 py-1.5", className)}
        >
            {renderChildren(children)}
            <ChevronDown size={14} />
        </View>
    )


def NavigationMenuContent(
    children: Any = None,
    open: bool = False,
    className: str = "",
) -> Element:
    return (
        <View
            className={cn(
                "absolute top-full z-50 mt-1 w-56 flex-col gap-1 rounded-md border border-border bg-popover p-2 text-popover-foreground",
                open and "flex" or "hidden",
                className,
            )}
        >
            {renderChildren(children)}
        </View>
    )


def NavigationMenuLink(
    children: Any = None,
    onPress: Callable[[], None] | None = None,
    active: bool = False,
    className: str = "",
) -> Element:
    return (
        <View
            onPress={onPress}
            className={cn(
                "flex flex-col gap-1 rounded-sm px-2 py-1.5",
                active and "bg-accent text-accent-foreground" or "",
                className,
            )}
        >
            {renderChildren(children)}
        </View>
    )
