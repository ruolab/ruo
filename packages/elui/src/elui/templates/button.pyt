"""Button primitive, shadcn-style."""

from __future__ import annotations

from collections.abc import Callable
from typing import Any

from ruo import Button as RuoButton
from ruo import Element
from utils.cn import cn
from utils.renderChildren import renderChildren

BUTTON_BASE = (
    "flex shrink-0 items-center justify-center gap-2 rounded-md "
    "text-sm font-medium whitespace-nowrap transition-all select-none"
)

BUTTON_VARIANTS = {
    "default": "bg-primary text-primary-foreground",
    "destructive": "bg-destructive text-white",
    "outline": "border border-input bg-background shadow-xs",
    "secondary": "bg-secondary text-secondary-foreground",
    "ghost": "bg-transparent text-foreground",
    "link": "bg-transparent text-primary underline",
}

BUTTON_SIZES = {
    "default": "h-9 px-4 py-2",
    "xs": "h-6 px-2 text-xs",
    "sm": "h-8 px-3",
    "lg": "h-10 px-6",
    "icon": "h-9 w-9 px-0",
    "icon-xs": "h-6 w-6 px-0",
    "icon-sm": "h-8 w-8 px-0",
    "icon-lg": "h-10 w-10 px-0",
}


def Button(
    children: Any = None,
    onPress: Callable[[], None] | None = None,
    variant: str = "default",
    size: str = "default",
    disabled: bool = False,
    className: str = "",
) -> Element:
    return (
        <RuoButton
            className={cn(
                BUTTON_BASE,
                BUTTON_VARIANTS.get(variant, BUTTON_VARIANTS["default"]),
                BUTTON_SIZES.get(size, BUTTON_SIZES["default"]),
                disabled and "opacity-50" or "",
                className,
            )}
            onPress={onPress}
            disabled={disabled}
        >
            {renderChildren(children)}
        </RuoButton>
    )


def buttonVariants(variant: str = "default", size: str = "default", className: str = "") -> str:
    """Return shadcn-style button classes, Ruo subset."""
    return cn(
        BUTTON_BASE,
        BUTTON_VARIANTS.get(variant, BUTTON_VARIANTS["default"]),
        BUTTON_SIZES.get(size, BUTTON_SIZES["default"]),
        className,
    )
