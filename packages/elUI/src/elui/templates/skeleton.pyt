"""Skeleton primitive, shadcn-style."""

from __future__ import annotations

from ruo import Element, View, component
from utils.cn import cn


@component
def Skeleton(className: str = "") -> Element:
    return <View className={cn("h-4 w-full rounded-md bg-muted opacity-60", className)} />
