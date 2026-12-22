"""Input group primitives, shadcn/coss-style."""

from __future__ import annotations

from collections.abc import Callable
from typing import Any

from ruo import Element, View
from component.ui.input import Input
from utils.cn import cn
from utils.renderChildren import renderChildren


INPUT_GROUP_VARIANTS = {
    "default": "border-input bg-transparent",
    "filled": "border-transparent bg-muted",
    "ghost": "border-transparent bg-transparent",
}

INPUT_GROUP_SIZES = {"sm": "h-8", "default": "h-9", "lg": "h-10"}


def InputGroup(
    children: Any,
    variant: str = "default",
    size: str = "default",
    className: str = "",
) -> Element:
    return (
        <View
            className={cn(
                "flex w-full items-center overflow-hidden rounded-md border shadow-xs",
                INPUT_GROUP_VARIANTS.get(variant, INPUT_GROUP_VARIANTS["default"]),
                INPUT_GROUP_SIZES.get(size, INPUT_GROUP_SIZES["default"]),
                className,
            )}
        >
            {renderChildren(children)}
        </View>
    )


def InputGroupAddon(children: Any, className: str = "") -> Element:
    return (
        <View
            className={cn(
                "flex h-full shrink-0 items-center px-3 text-sm text-muted-foreground",
                className,
            )}
        >
            {renderChildren(children)}
        </View>
    )


def InputGroupInput(
    value: str = "",
    onChange: Callable[[str], None] | None = None,
    placeholder: str = "",
    className: str = "",
) -> Element:
    return (
        <Input
            value={value}
            onChange={onChange}
            placeholder={placeholder}
            className={cn("h-full flex-1 border-0 bg-transparent shadow-none", className)}
        />
    )
