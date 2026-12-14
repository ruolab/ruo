"""Item list primitives, shadcn-style."""

from __future__ import annotations

from typing import Any

from ruo import Element, Text, View
from utils.cn import cn
from utils.renderChildren import renderChildren


ITEM_VARIANTS = {
    "default": "bg-transparent",
    "outline": "border border-border",
    "muted": "bg-muted",
}

ITEM_SIZES = {
    "default": "gap-4 p-4",
    "sm": "gap-2.5 px-4 py-3",
}

ITEM_MEDIA_VARIANTS = {
    "default": "bg-transparent",
    "icon": "size-8 rounded-sm border border-border bg-muted",
    "image": "size-10 overflow-hidden rounded-sm",
}


def Item(
    children: Any,
    variant: str = "default",
    size: str = "default",
    className: str = "",
) -> Element:
    return (
        <View
            className={cn(
                "flex flex-wrap items-center rounded-md border border-transparent text-sm transition-colors",
                ITEM_VARIANTS.get(variant, ITEM_VARIANTS["default"]),
                ITEM_SIZES.get(size, ITEM_SIZES["default"]),
                className,
            )}
        >
            {renderChildren(children)}
        </View>
    )


def ItemGroup(children: Any, className: str = "") -> Element:
    return (
        <View role="list" className={cn("flex flex-col", className)}>
            {renderChildren(children)}
        </View>
    )


def ItemSeparator(className: str = "") -> Element:
    return <View role="separator" className={cn("my-0 h-px w-full bg-border", className)} />


def ItemMedia(children: Any, variant: str = "default", className: str = "") -> Element:
    return (
        <View
            className={cn(
                "flex shrink-0 items-center justify-center gap-2",
                ITEM_MEDIA_VARIANTS.get(variant, ITEM_MEDIA_VARIANTS["default"]),
                className,
            )}
        >
            {renderChildren(children)}
        </View>
    )


def ItemContent(children: Any, className: str = "") -> Element:
    return (
        <View className={cn("flex flex-1 flex-col gap-1", className)}>
            {renderChildren(children)}
        </View>
    )


def ItemTitle(children: Any, className: str = "") -> Element:
    return (
        <Text className={cn("flex w-fit items-center gap-2 text-sm font-medium leading-snug", className)}>
            {children}
        </Text>
    )


def ItemDescription(children: Any, className: str = "") -> Element:
    return (
        <Text className={cn("text-sm font-normal leading-normal text-muted-foreground", className)}>
            {children}
        </Text>
    )


def ItemActions(children: Any, className: str = "") -> Element:
    return (
        <View className={cn("flex items-center gap-2", className)}>
            {renderChildren(children)}
        </View>
    )


def ItemHeader(children: Any, className: str = "") -> Element:
    return (
        <View className={cn("flex basis-full items-center justify-between gap-2", className)}>
            {renderChildren(children)}
        </View>
    )


def ItemFooter(children: Any, className: str = "") -> Element:
    return (
        <View className={cn("flex basis-full items-center justify-between gap-2", className)}>
            {renderChildren(children)}
        </View>
    )
