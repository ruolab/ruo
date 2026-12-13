"""Sheet primitives, shadcn-style."""

from collections.abc import Callable
from typing import Any

from ruo import Element, Text, View, useState
from component.ui.button import Button
from component.ui.icons import X
from utils.cn import cn
from utils.renderChildren import renderChildren

SHEET_SIDES = {
    "right": "right-0 top-0 bottom-0 h-full w-80 border-l",
    "left": "left-0 top-0 bottom-0 h-full w-80 border-r",
    "top": "top-0 left-0 right-0 w-full h-64 border-b",
    "bottom": "bottom-0 left-0 right-0 w-full h-64 border-t",
}


def Sheet(
    open: bool | None = None,
    defaultOpen: bool = False,
    onClose: Callable[[], None] | None = None,
    side: str = "right",
    children: Any = None,
    className: str = "",
) -> Element:
    """A panel docked to one edge; controlled with *open*, or default-open."""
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
        <View className="absolute inset-0 z-50 flex bg-black/50">
            <View
                className={cn(
                    "absolute flex flex-col gap-3 border-border bg-card p-4 text-card-foreground",
                    SHEET_SIDES.get(side, SHEET_SIDES["right"]),
                    className,
                )}
            >
                <View className="flex flex-row items-start justify-between gap-2">
                    <View className="flex flex-1 flex-col gap-1.5">{renderChildren(children)}</View>
                    <Button variant="ghost" size="icon-sm" onPress={close}>
                        <X size={16} />
                    </Button>
                </View>
            </View>
        </View>
    )


def SheetHeader(children: Any, className: str = "") -> Element:
    return (
        <View className={cn("flex flex-col gap-1.5", className)}>{renderChildren(children)}</View>
    )


def SheetTitle(children: Any, className: str = "") -> Element:
    return (
        <Text className={cn("text-lg font-semibold", className)}>{renderChildren(children)}</Text>
    )


def SheetDescription(children: Any, className: str = "") -> Element:
    return (
        <Text className={cn("text-sm text-muted-foreground", className)}>
            {renderChildren(children)}
        </Text>
    )


def SheetFooter(children: Any, className: str = "") -> Element:
    return (
        <View className={cn("flex flex-row justify-end gap-2", className)}>
            {renderChildren(children)}
        </View>
    )
