"""Switch primitive, shadcn-style."""

from __future__ import annotations

from collections.abc import Callable

from ruo import Element, View, component
from utils.cn import cn


@component
def Switch(
    checked: bool = False,
    onCheckedChange: Callable[[bool], None] | None = None,
    disabled: bool = False,
    className: str = "",
) -> Element:
    def toggle() -> None:
        if not disabled and onCheckedChange is not None:
            onCheckedChange(not checked)

    return (
        <View
            onPress={toggle}
            className={cn(
                "flex h-5 w-9 items-center rounded-full p-0.5",
                "justify-end" if checked else "justify-start",
                checked and "bg-primary" or "bg-input",
                disabled and "opacity-50",
                className,
            )}
        >
            <View className="h-4 w-4 rounded-full bg-background" />
        </View>
    )
