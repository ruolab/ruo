"""Fieldset primitives, shadcn/coss-style."""

from typing import Any

from ruo import Element, Text, View
from utils.cn import cn
from utils.renderChildren import renderChildren


def Fieldset(children: Any = None, disabled: bool = False, className: str = "") -> Element:
    return (
        <View
            className={cn(
                "flex flex-col gap-3 rounded-md border border-border p-3",
                disabled and "opacity-50" or "",
                className,
            )}
        >
            {renderChildren(children)}
        </View>
    )


def FieldsetLegend(children: Any = None, className: str = "") -> Element:
    return (
        <Text className={cn("text-sm font-semibold", className)}>{renderChildren(children)}</Text>
    )


def FieldsetDescription(children: Any = None, className: str = "") -> Element:
    return (
        <Text className={cn("text-sm text-muted-foreground", className)}>
            {renderChildren(children)}
        </Text>
    )
