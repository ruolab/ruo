"""Badge primitive, shadcn-style."""

from __future__ import annotations

from typing import Any

from ruo import Element, View, component
from utils.cn import cn
from utils.renderChildren import renderChildren

BADGE_BASE = (
    "flex w-fit shrink-0 items-center justify-center gap-1 overflow-hidden "
    "rounded-full border px-2 py-1 text-xs font-medium whitespace-nowrap"
)

BADGE_VARIANTS = {
    "default": "border-transparent bg-primary text-primary-foreground",
    "secondary": "border-transparent bg-secondary text-secondary-foreground",
    "destructive": "border-transparent bg-destructive text-white",
    "outline": "border-border text-foreground",
    "ghost": "border-transparent bg-transparent text-foreground",
    "link": "border-transparent bg-transparent text-primary underline",
}


@component
def Badge(children: Any, variant: str = "default", className: str = "") -> Element:
    return (
        <View
            className={cn(
                BADGE_BASE,
                BADGE_VARIANTS.get(variant, BADGE_VARIANTS["default"]),
                className,
            )}
        >
            {renderChildren(children)}
        </View>
    )


def badgeVariants(variant: str = "default", className: str = "") -> str:
    return cn(
        BADGE_BASE,
        BADGE_VARIANTS.get(variant, BADGE_VARIANTS["default"]),
        className,
    )
