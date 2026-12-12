"""Input group primitives, shadcn/coss-style."""

from __future__ import annotations

from collections.abc import Callable
from typing import Any

from ruo import Element, View, component
from component.ui.input import Input
from utils.cn import cn
from utils.renderChildren import renderChildren


@component
def InputGroup(children: Any, className: str = "") -> Element:
    return (
        <View
            className={cn(
                "flex h-9 w-full items-center overflow-hidden rounded-md border border-input bg-transparent shadow-xs",
                className,
            )}
        >
            {renderChildren(children)}
        </View>
    )


@component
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


@component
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
