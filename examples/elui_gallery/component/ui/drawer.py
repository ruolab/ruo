"""Drawer primitives, shadcn/coss-style."""

from collections.abc import Callable
from typing import Any

from ruo import Element, Text, View
from utils.cn import cn
from utils.renderChildren import renderChildren


DRAWER_VARIANTS = {
    "default": "rounded-t-xl border-t border-border",
    "inset": "m-2 rounded-xl border border-border",
    "flush": "border-0",
}

DRAWER_SIZES = {"sm": "min-h-32", "default": "min-h-48", "lg": "min-h-72"}


def Drawer(
    open: bool = False,
    onClose: Callable[[], None] | None = None,
    children: Any = None,
    variant: str = "default",
    size: str = "default",
    className: str = "",
) -> Element:
    """A controlled bottom sheet with a grabber."""
    if not open:
        return <View className="hidden" />
    return (
        <View className="absolute inset-0 z-50 flex flex-col justify-end bg-black/50">
            <View
                className={cn(
                    "flex flex-col gap-3 bg-card p-4 text-card-foreground",
                    DRAWER_VARIANTS.get(variant, DRAWER_VARIANTS["default"]),
                    DRAWER_SIZES.get(size, DRAWER_SIZES["default"]),
                    className,
                )}
            >
                <View className="flex items-center justify-center pb-1">
                    <View className="h-1.5 w-10 rounded-full bg-muted" />
                </View>
                {renderChildren(children)}
            </View>
        </View>
    )


def DrawerHeader(children: Any, className: str = "") -> Element:
    return (
        <View className={cn("flex flex-col gap-1.5", className)}>{renderChildren(children)}</View>
    )


def DrawerTitle(children: Any, className: str = "") -> Element:
    return (
        <Text className={cn("text-lg font-semibold", className)}>{renderChildren(children)}</Text>
    )


def DrawerDescription(children: Any, className: str = "") -> Element:
    return (
        <Text className={cn("text-sm text-muted-foreground", className)}>
            {renderChildren(children)}
        </Text>
    )


def DrawerFooter(children: Any, className: str = "") -> Element:
    return (
        <View className={cn("flex flex-row justify-end gap-2", className)}>
            {renderChildren(children)}
        </View>
    )
