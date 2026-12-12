"""Pagination primitives, shadcn-style."""

from __future__ import annotations

from collections.abc import Callable
from typing import Any

from ruo import Element, Text, View
from component.ui.icons import ChevronLeft, ChevronRight
from utils.cn import cn
from utils.renderChildren import renderChildren


def Pagination(children: Any, className: str = "") -> Element:
    return (
        <View
            className={cn("flex flex-row items-center justify-center gap-1", className)}
        >
            {renderChildren(children)}
        </View>
    )


def PaginationLink(
    page: int,
    active: bool = False,
    onPress: Callable[[], None] | None = None,
    className: str = "",
) -> Element:
    return (
        <View
            onPress={onPress}
            className={cn(
                "flex h-9 w-9 items-center justify-center rounded-md text-sm",
                "border border-input bg-background" if active else "bg-transparent",
                className,
            )}
        >
            <Text>{page}</Text>
        </View>
    )


def PaginationPrevious(
    onPress: Callable[[], None] | None = None,
    className: str = "",
) -> Element:
    return (
        <View
            onPress={onPress}
            className={cn("flex h-9 flex-row items-center gap-1 px-2 text-sm", className)}
        >
            <ChevronLeft size={16} />
            <Text>Previous</Text>
        </View>
    )


def PaginationNext(
    onPress: Callable[[], None] | None = None,
    className: str = "",
) -> Element:
    return (
        <View
            onPress={onPress}
            className={cn("flex h-9 flex-row items-center gap-1 px-2 text-sm", className)}
        >
            <Text>Next</Text>
            <ChevronRight size={16} />
        </View>
    )


def PaginationEllipsis(className: str = "") -> Element:
    return (
        <View
            className={cn(
                "flex h-9 w-9 items-center justify-center text-muted-foreground",
                className,
            )}
        >
            <Text>...</Text>
        </View>
    )
