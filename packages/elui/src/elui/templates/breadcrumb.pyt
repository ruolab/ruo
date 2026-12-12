"""Breadcrumb primitives, shadcn-style."""

from __future__ import annotations

from collections.abc import Callable
from typing import Any

from ruo import Element, Text, View, component
from utils.cn import cn
from utils.renderChildren import renderChildren


@component
def Breadcrumb(children: Any, className: str = "") -> Element:
    return (
        <View className={cn("flex flex-row items-center", className)}>
            {renderChildren(children)}
        </View>
    )


@component
def BreadcrumbList(children: Any, className: str = "") -> Element:
    return (
        <View
            className={cn(
                "flex flex-row flex-wrap items-center gap-1.5 text-sm text-muted-foreground",
                className,
            )}
        >
            {renderChildren(children)}
        </View>
    )


@component
def BreadcrumbItem(children: Any, className: str = "") -> Element:
    return (
        <View className={cn("flex flex-row items-center gap-1.5", className)}>
            {renderChildren(children)}
        </View>
    )


@component
def BreadcrumbLink(
    children: Any,
    onPress: Callable[[], None] | None = None,
    className: str = "",
) -> Element:
    return (
        <View
            onPress={onPress}
            className={cn("text-foreground underline-offset-4", className)}
        >
            {renderChildren(children)}
        </View>
    )


@component
def BreadcrumbPage(children: Any, className: str = "") -> Element:
    return (
        <Text className={cn("font-normal text-foreground", className)}>
            {renderChildren(children)}
        </Text>
    )


@component
def BreadcrumbSeparator(children: Any = None, className: str = "") -> Element:
    content = children if children is not None else "/"
    return (
        <View className={cn("text-muted-foreground", className)}>{renderChildren(content)}</View>
    )
