"""Toolbar primitives, shadcn/coss-style."""

from collections.abc import Callable
from typing import Any

from ruo import Element, View
from utils.cn import cn
from utils.renderChildren import renderChildren


TOOLBAR_VARIANTS = {
    "default": "border border-border bg-background",
    "floating": "border border-border bg-background shadow-md",
    "ghost": "bg-transparent",
}


def Toolbar(children: Any = None, variant: str = "default", className: str = "") -> Element:
    return (
        <View
            className={cn(
                "flex flex-row items-center gap-1 rounded-md p-1",
                TOOLBAR_VARIANTS.get(variant, TOOLBAR_VARIANTS["default"]),
                className,
            )}
        >
            {renderChildren(children)}
        </View>
    )


def ToolbarGroup(children: Any = None, className: str = "") -> Element:
    return (
        <View className={cn("flex flex-row items-center gap-1", className)}>
            {renderChildren(children)}
        </View>
    )


def ToolbarButton(
    children: Any = None,
    onPress: Callable[[], None] | None = None,
    pressed: bool = False,
    className: str = "",
) -> Element:
    return (
        <View
            onPress={onPress}
            className={cn(
                "flex h-8 flex-row items-center gap-1 rounded-sm px-2",
                pressed and "bg-accent text-accent-foreground" or "",
                className,
            )}
        >
            {renderChildren(children)}
        </View>
    )


def ToolbarToggleGroup(children: Any = None, className: str = "") -> Element:
    return (
        <View className={cn("flex flex-row items-center gap-1", className)}>
            {renderChildren(children)}
        </View>
    )


def ToolbarSeparator(className: str = "") -> Element:
    return <View className={cn("mx-1 h-6 w-px bg-border", className)} />


def ToolbarLink(
    children: Any = None,
    onPress: Callable[[], None] | None = None,
    className: str = "",
) -> Element:
    return (
        <View onPress={onPress} className={cn("px-2 underline-offset-4", className)}>
            {renderChildren(children)}
        </View>
    )
