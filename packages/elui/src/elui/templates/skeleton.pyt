"""Skeleton primitive, shadcn-style."""

from __future__ import annotations

from ruo import Element, View
from utils.cn import cn


def Skeleton(className: str = "") -> Element:
    return <View className={cn("h-4 w-full rounded-md bg-accent animate-pulse", className)} />
