"""Alert dialog primitives, shadcn-style."""

from collections.abc import Callable
from typing import Any

from ruo import Element, Text, View
from component.ui.button import Button
from utils.cn import cn
from utils.renderChildren import renderChildren


ALERT_DIALOG_VARIANTS = {
    "default": "",
    "destructive": "border-destructive",
}


def AlertDialog(
    open: bool = False,
    onClose: Callable[[], None] | None = None,
    children: Any = None,
    variant: str = "default",
    className: str = "",
) -> Element:
    """A controlled dialog that requires an explicit response."""
    if not open:
        return <View className="hidden" />
    return (
        <View className="absolute inset-0 z-50 flex items-center justify-center bg-black/50">
            <View
                role="alertdialog"
                className={cn(
                    "flex w-full max-w-md flex-col gap-4 rounded-lg border border-border bg-card p-6 text-card-foreground",
                    ALERT_DIALOG_VARIANTS.get(variant, ALERT_DIALOG_VARIANTS["default"]),
                    className,
                )}
            >
                {renderChildren(children)}
            </View>
        </View>
    )


def AlertDialogHeader(children: Any, className: str = "") -> Element:
    return (
        <View className={cn("flex flex-col gap-1.5", className)}>{renderChildren(children)}</View>
    )


def AlertDialogTitle(children: Any, className: str = "") -> Element:
    return (
        <Text className={cn("text-lg font-semibold", className)}>{renderChildren(children)}</Text>
    )


def AlertDialogDescription(children: Any, className: str = "") -> Element:
    return (
        <Text className={cn("text-sm text-muted-foreground", className)}>
            {renderChildren(children)}
        </Text>
    )


def AlertDialogFooter(children: Any, className: str = "") -> Element:
    return (
        <View className={cn("flex flex-row justify-end gap-2", className)}>
            {renderChildren(children)}
        </View>
    )


def AlertDialogAction(
    children: Any = "Continue",
    onPress: Callable[[], None] | None = None,
    className: str = "",
) -> Element:
    return (
        <Button variant="default" onPress={onPress} className={cn(className)}>
            {renderChildren(children)}
        </Button>
    )


def AlertDialogCancel(
    children: Any = "Cancel",
    onPress: Callable[[], None] | None = None,
    className: str = "",
) -> Element:
    return (
        <Button variant="outline" onPress={onPress} className={cn(className)}>
            {renderChildren(children)}
        </Button>
    )
