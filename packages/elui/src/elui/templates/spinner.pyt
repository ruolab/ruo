"""Spinner primitive, shadcn/coss-style."""

from __future__ import annotations

from ruo import Element, View
from component.ui.icons import Loader
from utils.cn import cn


def Spinner(size: int = 16, className: str = "") -> Element:
    return (
        <View className={cn("animate-spin", className)}>
            <Loader size={size} />
        </View>
    )
