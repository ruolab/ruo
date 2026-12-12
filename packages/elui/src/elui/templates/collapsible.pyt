"""Collapsible primitive, shadcn-style."""

from collections.abc import Callable
from typing import Any

from ruo import Element, View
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
    open: bool = False,
    onOpenChange: Callable[[bool], None] | None = None,
    variant: str = "default",
    className: str = "",
) -> Element:
    """A controlled panel toggled by its trigger."""
    def toggle() -> None:
        if onOpenChange is not None:
            onOpenChange(not open)

    body: list[Element] = []
    if open:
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
