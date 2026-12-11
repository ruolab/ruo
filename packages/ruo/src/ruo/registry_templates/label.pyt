"""Label primitive, shadcn-style."""

from __future__ import annotations

from typing import Any

from ruo import Element, View, component
from utils.cn import cn
from utils.renderChildren import renderChildren


@component
def Label(children: Any, className: str = "") -> Element:
    return (
        <View className={cn("text-sm font-medium", className)}>
            {renderChildren(children)}
        </View>
    )
