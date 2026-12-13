"""Breadcrumb primitives, shadcn-style."""

from __future__ import annotations

from collections.abc import Callable
from typing import Any

from ruo import Element, Text, View
from component.ui.icons import ChevronRight
from utils.cn import cn
from utils.renderChildren import renderChildren


def Breadcrumb(children: Any, className: str = "") -> Element:
    return (
        <View className={cn("flex flex-row items-center", className)}>
            {renderChildren(children)}
        </View>
    )


def BreadcrumbList(children: Any, className: str = "") -> Element:
    return (
        <View
            className={cn(
                "flex flex-row flex-wrap items-center gap-1.5 break-words text-sm text-muted-foreground",
                className,
            )}
        >
            {renderChildren(children)}
        </View>
    )


def BreadcrumbItem(children: Any, className: str = "") -> Element:
    return (
        <View className={cn("flex flex-row items-center gap-1.5", className)}>
            {renderChildren(children)}
        </View>
    )


BREADCRUMB_LINK_VARIANTS = {
    "default": "text-foreground",
    "underline": "text-foreground underline",
    "ghost": "text-muted-foreground",
}


def BreadcrumbLink(
    children: Any,
    onPress: Callable[[], None] | None = None,
    variant: str = "default",
    className: str = "",
) -> Element:
    return (
        <View
            onPress={onPress}
            className={cn(
                "underline-offset-4",
                BREADCRUMB_LINK_VARIANTS.get(variant, BREADCRUMB_LINK_VARIANTS["default"]),
                className,
            )}
        >
            {renderChildren(children)}
        </View>
    )


def BreadcrumbPage(children: Any, className: str = "") -> Element:
    return (
        <Text className={cn("font-normal text-foreground", className)}>
            {renderChildren(children)}
        </Text>
    )


def BreadcrumbSeparator(
    children: Any = None,
    variant: str = "slash",
    className: str = "",
) -> Element:
    content = children
    if content is None:
        if variant == "chevron":
            content = <ChevronRight size={14} />
        elif variant == "dot":
            content = "•"
        else:
            content = "/"
    return (
        <View className={cn("text-muted-foreground", className)}>{renderChildren(content)}</View>
    )
