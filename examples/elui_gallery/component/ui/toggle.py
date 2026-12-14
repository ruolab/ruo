"""Toggle primitive, shadcn/coss-style."""

from __future__ import annotations

from collections.abc import Callable
from typing import Any

from ruo import Element, View, useState
from utils.cn import cn
from utils.renderChildren import renderChildren

TOGGLE_VARIANTS = {
    "default": "bg-transparent",
    "outline": "border border-input bg-transparent",
}


def Toggle(
    children: Any = None,
    pressed: bool | None = None,
    defaultPressed: bool = False,
    onPressedChange: Callable[[bool], None] | None = None,
    variant: str = "default",
    className: str = "",
) -> Element:
    internal, setInternal = useState(defaultPressed)
    active = pressed if pressed is not None else internal

    def toggle() -> None:
        nextPressed = not active
        if pressed is None:
            setInternal(nextPressed)
        if onPressedChange is not None:
            onPressedChange(nextPressed)

    state = "bg-accent text-accent-foreground" if active else ""
    return (
        <View
            onPress={toggle}
            className={cn(
                "inline-flex h-9 min-w-9 items-center justify-center gap-2 rounded-md px-2 text-sm font-medium",
                TOGGLE_VARIANTS.get(variant, TOGGLE_VARIANTS["default"]),
                state,
                className,
            )}
        >
            {renderChildren(children)}
        </View>
    )
