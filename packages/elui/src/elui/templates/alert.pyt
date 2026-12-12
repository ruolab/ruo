"""Alert primitives, shadcn-style."""

from __future__ import annotations

from typing import Any

from ruo import Element, Text, View, component
from utils.cn import cn
from utils.renderChildren import renderChildren

ALERT_VARIANTS = {
    "default": "bg-background text-foreground border-border",
    "destructive": "bg-background text-destructive border-destructive",
}


@component
def Alert(children: Any, variant: str = "default", className: str = "") -> Element:
    return (
        <View
            className={cn(
                "flex flex-col gap-1 rounded-md border px-3 py-2",
                ALERT_VARIANTS.get(variant, ALERT_VARIANTS["default"]),
                className,
            )}
        >
            {renderChildren(children)}
        </View>
    )


@component
def AlertTitle(children: Any, className: str = "") -> Element:
    return (
        <Text className={cn("text-sm font-semibold", className)}>
            {renderChildren(children)}
        </Text>
    )


@component
def AlertDescription(children: Any, className: str = "") -> Element:
    return (
        <Text className={cn("text-sm text-muted-foreground", className)}>
            {renderChildren(children)}
        </Text>
    )
