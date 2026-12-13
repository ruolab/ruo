"""Switch primitive, shadcn-style."""

from __future__ import annotations

from collections.abc import Callable

from ruo import Element, View, useState
from utils.cn import cn


def Switch(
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

    return (
        <View
            onPress={toggle}
            className={cn(
                "flex h-5 w-8 items-center rounded-full p-0.5",
                "justify-end" if active else "justify-start",
                active and "bg-primary" or "bg-input",
                disabled and "opacity-50",
                className,
            )}
        >
            <View className="h-4 w-4 rounded-full bg-background shadow-xs" />
        </View>
    )
