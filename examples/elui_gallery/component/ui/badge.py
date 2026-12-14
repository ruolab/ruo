"""Badge primitive, shadcn-style."""

from __future__ import annotations

from typing import Any

from ruo import Element, View
from utils.cn import cn
from utils.renderChildren import renderChildren

BADGE_BASE = (
    "flex w-fit shrink-0 items-center justify-center gap-1 overflow-hidden "
    "rounded-full border border-transparent px-2 py-0.5 text-xs font-medium "
    "whitespace-nowrap transition-colors focus-visible:border-ring focus-visible:ring-2"
)

BADGE_VARIANTS = {
    "default": "bg-primary text-primary-foreground",
    "secondary": "bg-secondary text-secondary-foreground",
    "destructive": "bg-destructive text-white",
    "outline": "border-border text-foreground hover:bg-accent hover:text-accent-foreground",
    "ghost": "text-foreground hover:bg-accent hover:text-accent-foreground",
    "link": "text-primary underline-offset-4 hover:underline",
}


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
