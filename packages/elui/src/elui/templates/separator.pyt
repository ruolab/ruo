"""Separator primitive, shadcn-style."""

from __future__ import annotations

from ruo import Element, View
from utils.cn import cn


def Separator(orientation: str = "horizontal", className: str = "") -> Element:
    return (
        <View
            className={cn(
                "shrink-0 bg-border",
                "h-px w-full" if orientation == "horizontal" else "h-full w-px",
                className,
            )}
        />
    )
