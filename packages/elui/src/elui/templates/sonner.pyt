"""Sonner-style toaster, shadcn/coss-style."""

from typing import Any

from ruo import Element, View
from component.ui.toast import Toast, ToastDescription, ToastTitle
from utils.cn import cn

TOASTER_POSITIONS = {
    "top-left": "top-4 left-4 items-start",
    "top-right": "top-4 right-4 items-end",
    "bottom-left": "bottom-4 left-4 items-start",
    "bottom-right": "bottom-4 right-4 items-end",
}


SONNER_VARIANTS = {"default": "gap-2", "compact": "gap-1"}


def Sonner(
    toasts: list[dict[str, Any]] | None = None,
    position: str = "bottom-right",
    variant: str = "default",
    className: str = "",
) -> Element:
    """A controlled stack of toasts.

    Each toast is a mapping with ``title``, ``description``, ``variant`` and an
    optional ``open`` flag.
    """
    entries = toasts or []
    stack: list[Element] = []
    for index, entry in enumerate(entries):
        content: list[Element] = []
        if entry.get("title") is not None:
            content.append(ToastTitle(str(entry["title"])))
        if entry.get("description") is not None:
            content.append(ToastDescription(str(entry["description"])))
        stack.append(
            <Toast
                key={index}
                variant={str(entry.get("variant", "default"))}
                open={bool(entry.get("open", True))}
            >
                {content}
            </Toast>
        )
    return (
        <View
            style={{"width": 356}}
            className={cn(
                "absolute z-50 flex max-w-full flex-col",
                SONNER_VARIANTS.get(variant, SONNER_VARIANTS["default"]),
                TOASTER_POSITIONS.get(position, TOASTER_POSITIONS["bottom-right"]),
                className,
            )}
        >
            {stack}
        </View>
    )
