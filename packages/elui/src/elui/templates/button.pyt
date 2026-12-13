"""Button primitive, shadcn-style."""

from __future__ import annotations

from collections.abc import Callable
from typing import Any

from ruo import Button as RuoButton
from ruo import Element
from utils.cn import cn
from utils.renderChildren import renderChildren

BUTTON_BASE = (
    "flex shrink-0 items-center justify-center gap-2 rounded-md outline-none "
    "text-sm font-medium leading-none whitespace-nowrap transition-all select-none "
    "focus-visible:border-ring focus-visible:ring-2 "
    "disabled:pointer-events-none disabled:opacity-50"
)

BUTTON_VARIANTS = {
    "default": "bg-primary text-primary-foreground hover:bg-primary/90",
    "destructive": "bg-destructive text-white hover:bg-destructive/90",
    "outline": "border border-input bg-background shadow-xs hover:bg-accent hover:text-accent-foreground",
    "secondary": "bg-secondary text-secondary-foreground hover:bg-secondary/80",
    "ghost": "hover:bg-accent hover:text-accent-foreground",
    "link": "text-primary underline-offset-4 hover:underline",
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
