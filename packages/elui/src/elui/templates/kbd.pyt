"""Keyboard key primitives, shadcn/coss-style."""

from __future__ import annotations

from typing import Any

from ruo import Element, View, component
from utils.cn import cn
from utils.renderChildren import renderChildren


@component
def Kbd(children: Any, className: str = "") -> Element:
    return (
        <View
            className={cn(
                "inline-flex h-5 min-w-5 items-center justify-center gap-1 rounded-sm bg-muted px-1 text-xs font-medium text-muted-foreground",
                className,
            )}
        >
            {renderChildren(children)}
        </View>
    )


@component
def KbdGroup(children: Any, className: str = "") -> Element:
    return (
        <View className={cn("inline-flex items-center gap-1", className)}>
            {renderChildren(children)}
        </View>
    )
