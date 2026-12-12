"""Table primitives, shadcn-style."""

from __future__ import annotations

from collections.abc import Callable
from typing import Any

from ruo import Element, Text, View
from utils.cn import cn
from utils.renderChildren import renderChildren


TABLE_VARIANTS = {
    "default": "",
    "bordered": "rounded-md border border-border",
}

ROW_VARIANTS = {
    "default": "",
    "muted": "bg-muted/50",
    "selected": "bg-accent",
}

CELL_VARIANTS = {
    "default": "",
    "muted": "text-muted-foreground",
}


def Table(children: Any, variant: str = "default", className: str = "") -> Element:
    return (
        <View className={cn("flex w-full flex-col text-sm", TABLE_VARIANTS.get(variant, ""), className)}>
            {renderChildren(children)}
        </View>
    )


def TableHeader(children: Any, className: str = "") -> Element:
    return (
        <View className={cn("flex flex-col border-b border-border", className)}>
            {renderChildren(children)}
        </View>
    )


def TableBody(children: Any, className: str = "") -> Element:
    return <View className={cn("flex flex-col", className)}>{renderChildren(children)}</View>


def TableFooter(children: Any, className: str = "") -> Element:
    return (
        <View className={cn("flex flex-col border-t border-border bg-muted/50", className)}>
            {renderChildren(children)}
        </View>
    )


def TableRow(
    children: Any,
    onPress: Callable[[], None] | None = None,
    variant: str = "default",
    className: str = "",
) -> Element:
    return (
        <View
            onPress={onPress}
            className={cn(
                "flex flex-row items-center border-b border-border last:border-b-0",
                ROW_VARIANTS.get(variant, ROW_VARIANTS["default"]),
                className,
            )}
        >
            {renderChildren(children)}
        </View>
    )


def TableHead(children: Any, className: str = "") -> Element:
    return (
        <View className={cn("flex flex-1 flex-row items-center px-3 py-2", className)}>
            <Text className="text-xs font-medium text-muted-foreground">
                {renderChildren(children)}
            </Text>
        </View>
    )


def TableCell(children: Any, variant: str = "default", className: str = "") -> Element:
    return (
        <View
            className={cn(
                "flex flex-1 flex-row items-center px-3 py-2",
                CELL_VARIANTS.get(variant, CELL_VARIANTS["default"]),
                className,
            )}
        >
            {renderChildren(children)}
        </View>
    )


def TableCaption(children: Any, className: str = "") -> Element:
    return (
        <Text className={cn("py-2 text-xs text-muted-foreground", className)}>
            {renderChildren(children)}
        </Text>
    )
