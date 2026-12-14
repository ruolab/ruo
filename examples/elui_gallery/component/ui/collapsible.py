"""Collapsible primitive, shadcn-style."""

from collections.abc import Callable
from typing import Any

from ruo import Element, View, useState
from utils.cn import cn
from utils.renderChildren import renderChildren


COLLAPSIBLE_VARIANTS = {
    "default": "",
    "bordered": "rounded-md border border-border p-3",
    "ghost": "bg-transparent",
}


def Collapsible(
    trigger: Any = None,
    children: Any = None,
    open: bool | None = None,
    defaultOpen: bool = False,
    onOpenChange: Callable[[bool], None] | None = None,
    variant: str = "default",
    className: str = "",
) -> Element:
    """A panel toggled by its trigger; controlled with *open*."""
    internal, setInternal = useState(defaultOpen)
    opened = open if open is not None else internal

    def toggle() -> None:
        nextOpen = not opened
        if open is None:
            setInternal(nextOpen)
        if onOpenChange is not None:
            onOpenChange(nextOpen)

    body: list[Element] = []
    if opened:
        body.append(<View className="pt-2">{renderChildren(children)}</View>)
    return (
        <View
            className={cn(
                "flex flex-col",
                COLLAPSIBLE_VARIANTS.get(variant, COLLAPSIBLE_VARIANTS["default"]),
                className,
            )}
        >
            <View onPress={toggle}>{renderChildren(trigger)}</View>
            {body}
        </View>
    )
