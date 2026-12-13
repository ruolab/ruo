"""Alert primitives, shadcn-style."""

from __future__ import annotations

from typing import Any

from ruo import Element, Text, View
from utils.cn import cn
from utils.renderChildren import renderChildren

ALERT_VARIANTS = {
    "default": "bg-card text-card-foreground border-border",
    "destructive": "bg-card text-destructive border-destructive",
}


def Alert(children: Any, variant: str = "default", className: str = "") -> Element:
    return (
        <View
            className={cn(
                "flex flex-col gap-1 rounded-lg border px-4 py-3 text-sm",
                ALERT_VARIANTS.get(variant, ALERT_VARIANTS["default"]),
                className,
            )}
        >
            {renderChildren(children)}
        </View>
    )


def AlertTitle(children: Any, className: str = "") -> Element:
    return (
        <Text className={cn("text-sm font-medium tracking-tight", className)}>
            {renderChildren(children)}
        </Text>
    )


def AlertDescription(children: Any, className: str = "") -> Element:
    return (
        <Text className={cn("text-sm text-muted-foreground", className)}>
            {renderChildren(children)}
        </Text>
    )
