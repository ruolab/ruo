"""Form field primitives, shadcn/coss-style."""

from __future__ import annotations

from typing import Any

from ruo import Element, Text, View
from component.ui.label import Label
from utils.cn import cn
from utils.renderChildren import renderChildren


FIELD_VARIANTS = {
    "default": "flex-col gap-1.5",
    "inline": "flex-row items-center gap-2",
    "card": "flex-col gap-1.5 rounded-md border border-border p-3",
}


def Field(children: Any, variant: str = "default", className: str = "") -> Element:
    return (
        <View className={cn("flex", FIELD_VARIANTS.get(variant, FIELD_VARIANTS["default"]), className)}>
            {renderChildren(children)}
        </View>
    )


def FieldLabel(children: Any, className: str = "") -> Element:
    return <Label className={cn(className)}>{renderChildren(children)}</Label>


def FieldDescription(children: Any, className: str = "") -> Element:
    return (
        <Text className={cn("text-sm text-muted-foreground", className)}>
            {renderChildren(children)}
        </Text>
    )


def FieldError(children: Any, className: str = "") -> Element:
    return (
        <Text className={cn("text-sm text-destructive", className)}>
            {renderChildren(children)}
        </Text>
    )
