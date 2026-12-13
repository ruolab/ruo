"""Button group primitives, shadcn-style."""

from __future__ import annotations

from typing import Any

from ruo import Element, View
from utils.cn import cn
from utils.renderChildren import renderChildren


BUTTON_GROUP_ORIENTATIONS = {
    "horizontal": "flex-row",
    "vertical": "flex-col",
}


def ButtonGroup(
    children: Any,
    orientation: str = "horizontal",
    className: str = "",
) -> Element:
    return (
        <View
            role="group"
            className={cn(
                "flex w-fit items-stretch",
                BUTTON_GROUP_ORIENTATIONS.get(orientation, BUTTON_GROUP_ORIENTATIONS["horizontal"]),
                className,
            )}
        >
            {renderChildren(children)}
        </View>
    )


def ButtonGroupText(children: Any, className: str = "") -> Element:
    return (
        <View
            className={cn(
                "flex items-center gap-2 rounded-md border border-border bg-muted px-4 text-sm font-medium shadow-xs",
                className,
            )}
        >
            {renderChildren(children)}
        </View>
    )


def ButtonGroupSeparator(orientation: str = "vertical", className: str = "") -> Element:
    size = "w-px self-stretch" if orientation == "vertical" else "h-px w-full"
    return <View role="separator" className={cn("bg-input", size, className)} />
