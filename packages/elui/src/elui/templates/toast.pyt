"""Toast primitives, shadcn-style."""

from __future__ import annotations

from collections.abc import Callable
from typing import Any

from ruo import Element, Text, View
from component.ui.icons import X
from utils.cn import cn
from utils.renderChildren import renderChildren

TOAST_VARIANTS = {
    "default": "border-border bg-background text-foreground",
    "destructive": "border-destructive bg-background text-destructive",
    "success": "border-border bg-background text-foreground",
}


def Toast(
    children: Any = None,
    variant: str = "default",
    open: bool = True,
    onClose: Callable[[], None] | None = None,
    className: str = "",
) -> Element:
    """A controlled notification banner."""
    if not open:
        return <View className="hidden" />
    close: list[Element] = []
    if onClose is not None:
        close.append(
            <View onPress={onClose} className="p-1">
                <X size={14} />
            </View>
        )
    return (
        <View
            className={cn(
                "flex flex-row items-start gap-3 rounded-md border p-3",
                TOAST_VARIANTS.get(variant, TOAST_VARIANTS["default"]),
                className,
            )}
        >
            <View className="flex flex-1 flex-col gap-1">{renderChildren(children)}</View>
            {close}
        </View>
    )


def ToastTitle(children: Any, className: str = "") -> Element:
    return <Text className={cn("text-sm font-semibold", className)}>{renderChildren(children)}</Text>


def ToastDescription(children: Any, className: str = "") -> Element:
    return (
        <Text className={cn("text-sm text-muted-foreground", className)}>
            {renderChildren(children)}
        </Text>
    )


def ToastAction(
    children: Any,
    onPress: Callable[[], None] | None = None,
    className: str = "",
) -> Element:
    return (
        <View
            onPress={onPress}
            className={cn("rounded-md border border-border px-2 py-1", className)}
        >
            <Text className="text-xs font-medium">{renderChildren(children)}</Text>
        </View>
    )
