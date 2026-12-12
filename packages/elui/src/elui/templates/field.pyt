"""Form field primitives, shadcn/coss-style."""

from __future__ import annotations

from typing import Any

from ruo import Element, Text, View
from component.ui.label import Label
from utils.cn import cn
from utils.renderChildren import renderChildren


def Field(children: Any, className: str = "") -> Element:
    return (
        <View className={cn("flex flex-col gap-1.5", className)}>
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
