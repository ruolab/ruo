"""Button group primitives, shadcn-style."""

from __future__ import annotations

import dataclasses
from typing import Any

from ruo import Element, View
from utils.cn import cn
from utils.renderChildren import renderChildren


BUTTON_GROUP_ORIENTATIONS = {
    "horizontal": "flex-row",
    "vertical": "flex-col",
}


#: Classes that join adjacent children into one control (first, middle, last).
_JOIN = {
    "horizontal": ("rounded-r-none", "rounded-none border-l-0", "rounded-l-none border-l-0"),
    "vertical": ("rounded-b-none", "rounded-none border-t-0", "rounded-t-none border-t-0"),
}


def _joined(children: Any, orientation: str) -> list[Any]:
    """Children with the inner corners and the shared borders removed."""
    items = list(children) if isinstance(children, (list, tuple)) else [children]
    elements = [index for index, item in enumerate(items) if isinstance(item, Element)]
    if len(elements) < 2:
        return items
    first, middle, last = _JOIN.get(orientation, _JOIN["horizontal"])
    for position, index in enumerate(elements):
        extra = first if position == 0 else last if position == len(elements) - 1 else middle
        item = items[index]
        items[index] = dataclasses.replace(
            item, props={**item.props, "className": cn(item.props.get("className", ""), extra)}
        )
    return items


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
            {renderChildren(_joined(children, orientation))}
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
