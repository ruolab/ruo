"""Dialog primitives, shadcn-style."""

from __future__ import annotations

from collections.abc import Callable
from typing import Any

from ruo import Element, Text, View, useState
from component.ui.button import Button
from component.ui.icons import X
from utils.cn import cn
from utils.renderChildren import renderChildren


DIALOG_SIZES = {
    "sm": "max-w-sm",
    "default": "max-w-md",
    "lg": "max-w-2xl",
    "full": "max-w-full h-full",
}


def Dialog(
    open: bool | None = None,
    defaultOpen: bool = False,
    onClose: Callable[[], None] | None = None,
    children: Any = None,
    size: str = "default",
    className: str = "",
) -> Element:
    """A modal panel; controlled with *open*, or opened by default."""
    internal, setInternal = useState(defaultOpen)
    isOpen = open if open is not None else internal

    def close() -> None:
        if open is None:
            setInternal(False)
        if onClose is not None:
            onClose()

    if not isOpen:
        return <View className="hidden" />
    return (
        <View
            className={cn(
                "absolute inset-0 z-50 flex items-center justify-center bg-black/50",
                className,
            )}
        >
            <View
                className={cn(
                    "flex w-full flex-col gap-4 rounded-lg border border-border bg-card p-6 text-card-foreground",
                    DIALOG_SIZES.get(size, DIALOG_SIZES["default"]),
                    className,
                )}
            >
                <View className="flex flex-row items-start justify-between gap-2">
                    <View className="flex flex-1 flex-col gap-1.5">{renderChildren(children)}</View>
                    <DialogClose onPress={close} />
                </View>
            </View>
        </View>
    )


def DialogHeader(children: Any, className: str = "") -> Element:
    return (
        <View className={cn("flex flex-col gap-1.5", className)}>{renderChildren(children)}</View>
    )


def DialogTitle(children: Any, className: str = "") -> Element:
    return (
        <Text className={cn("text-lg font-semibold", className)}>{renderChildren(children)}</Text>
    )


def DialogDescription(children: Any, className: str = "") -> Element:
    return (
        <Text className={cn("text-sm text-muted-foreground", className)}>
            {renderChildren(children)}
        </Text>
    )


def DialogFooter(children: Any, className: str = "") -> Element:
    return (
        <View className={cn("flex flex-row justify-end gap-2", className)}>
            {renderChildren(children)}
        </View>
    )


def DialogClose(
    onPress: Callable[[], None] | None = None,
    className: str = "",
) -> Element:
    return (
        <Button variant="ghost" size="icon-sm" onPress={onPress} className={cn(className)}>
            <X size={16} />
        </Button>
    )
