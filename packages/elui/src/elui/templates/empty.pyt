"""Empty state primitives, shadcn/coss-style."""

from __future__ import annotations

from typing import Any

from ruo import Element, Text, View
from utils.cn import cn
from utils.renderChildren import renderChildren


EMPTY_VARIANTS = {
    "default": "",
    "bordered": "rounded-lg border border-dashed border-border",
    "muted": "rounded-lg bg-muted/50",
}


def Empty(children: Any, variant: str = "default", className: str = "") -> Element:
    return (
        <View
            className={cn(
                "flex flex-1 flex-col items-center justify-center gap-6 px-6 py-12 text-center",
                EMPTY_VARIANTS.get(variant, EMPTY_VARIANTS["default"]),
                className,
            )}
        >
            {renderChildren(children)}
        </View>
    )


def EmptyHeader(children: Any, className: str = "") -> Element:
    return (
        <View className={cn("flex max-w-sm flex-col items-center gap-2 text-center", className)}>
            {renderChildren(children)}
        </View>
    )


def EmptyMedia(children: Any, variant: str = "default", className: str = "") -> Element:
    media = (
        "flex h-9 w-9 items-center justify-center rounded-md border bg-card"
        if variant == "icon"
        else "flex items-center justify-center"
    )
    return (
        <View className={cn("shrink-0", media, className)}>{renderChildren(children)}</View>
    )


def EmptyTitle(children: Any, className: str = "") -> Element:
    return (
        <Text className={cn("text-base font-semibold", className)}>
            {renderChildren(children)}
        </Text>
    )


def EmptyDescription(children: Any, className: str = "") -> Element:
    return (
        <Text className={cn("text-sm text-muted-foreground", className)}>
            {renderChildren(children)}
        </Text>
    )


def EmptyContent(children: Any, className: str = "") -> Element:
    return (
        <View className={cn("flex items-center gap-2", className)}>
            {renderChildren(children)}
        </View>
    )
