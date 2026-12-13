"""Checkbox primitive, shadcn-style."""

from __future__ import annotations

from collections.abc import Callable
from typing import Any

from ruo import Element, View, useState
from component.ui.icons import Check
from utils.cn import cn


def Checkbox(
    checked: bool | None = None,
    defaultChecked: bool = False,
    onCheckedChange: Callable[[bool], None] | None = None,
    disabled: bool = False,
    className: str = "",
) -> Element:
    internal, setInternal = useState(defaultChecked)
    active = checked if checked is not None else internal

    def toggle() -> None:
        if disabled:
            return
        nextChecked = not active
        if checked is None:
            setInternal(nextChecked)
        if onCheckedChange is not None:
            onCheckedChange(nextChecked)

    marker: list[Any] = []
    if active:
        marker.append(Check(size=12))
    return (
        <View
            onPress={toggle}
            className={cn(
                "flex h-4 w-4 shrink-0 items-center justify-center rounded-sm border border-input shadow-xs focus-visible:border-ring focus-visible:ring-2",
                active and "bg-primary text-primary-foreground",
                disabled and "opacity-50",
                className,
            )}
        >
            {marker}
        </View>
    )
