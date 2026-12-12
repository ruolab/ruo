"""Spinner primitive, shadcn/coss-style."""

from __future__ import annotations

from ruo import Element, View, component
from component.ui.icon import Icon
from utils.cn import cn


@component
def Spinner(size: int = 16, className: str = "") -> Element:
    return (
        <View className={cn("animate-spin", className)}>
            <Icon name="loader" size={size} />
        </View>
    )
