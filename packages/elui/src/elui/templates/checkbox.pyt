"""Checkbox primitive, shadcn-style."""

from __future__ import annotations

from collections.abc import Callable
from typing import Any

from ruo import Element, View, component
from component.ui.icon import Icon
from utils.cn import cn


@component
def Checkbox(
    checked: bool = False,
    onCheckedChange: Callable[[bool], None] | None = None,
    disabled: bool = False,
    className: str = "",
) -> Element:
    def toggle() -> None:
        if not disabled and onCheckedChange is not None:
            onCheckedChange(not checked)

    marker: list[Any] = []
    if checked:
        marker.append(Icon(name="check", size=12))
    return (
        <View
            onPress={toggle}
            className={cn(
                "flex h-4 w-4 shrink-0 items-center justify-center rounded-sm border border-input",
                checked and "bg-primary text-primary-foreground",
                disabled and "opacity-50",
                className,
            )}
        >
            {marker}
        </View>
    )
