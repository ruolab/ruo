"""Keyboard key primitives, shadcn/coss-style."""

from __future__ import annotations

from typing import Any

from ruo import Element, View
from utils.cn import cn
from utils.renderChildren import renderChildren


KBD_VARIANTS = {
    "default": "bg-muted text-muted-foreground",
    "outline": "border border-border bg-transparent text-foreground",
    "ghost": "bg-transparent text-foreground",
}

KBD_SIZES = {
    "sm": "h-4 min-w-4 px-0.5 text-[10px]",
    "default": "h-5 min-w-5 px-1 text-xs",
    "lg": "h-6 min-w-6 px-1.5 text-sm",
}


def Kbd(
    children: Any,
    variant: str = "default",
    size: str = "default",
    className: str = "",
) -> Element:
    return (
        <View
            className={cn(
                "inline-flex items-center justify-center gap-1 rounded-sm font-medium",
                KBD_VARIANTS.get(variant, KBD_VARIANTS["default"]),
                KBD_SIZES.get(size, KBD_SIZES["default"]),
                className,
            )}
        >
            {renderChildren(children)}
        </View>
    )


def KbdGroup(children: Any, className: str = "") -> Element:
    return (
        <View className={cn("inline-flex items-center gap-1", className)}>
            {renderChildren(children)}
        </View>
    )
