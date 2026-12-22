"""Group primitives, shadcn/coss-style."""

from typing import Any

from ruo import Element, View
from utils.cn import cn
from utils.renderChildren import renderChildren

GROUP_VARIANTS = {
    "default": "rounded-md border border-border",
    "muted": "rounded-md bg-muted",
    "ghost": "",
}


def Group(
    children: Any = None,
    orientation: str = "horizontal",
    variant: str = "default",
    className: str = "",
) -> Element:
    """A set of controls visually grouped together."""
    return (
        <View
            className={cn(
                "flex items-stretch",
                "flex-row" if orientation == "horizontal" else "flex-col",
                GROUP_VARIANTS.get(variant, GROUP_VARIANTS["default"]),
                className,
            )}
        >
            {renderChildren(children)}
        </View>
    )


def GroupItem(children: Any = None, className: str = "") -> Element:
    return (
        <View className={cn("flex flex-1 flex-col gap-1 px-3 py-2", className)}>
            {renderChildren(children)}
        </View>
    )


def GroupText(children: Any = None, className: str = "") -> Element:
    return (
        <View className={cn("flex items-center px-3 py-2", className)}>
            {renderChildren(children)}
        </View>
    )


def GroupSeparator(orientation: str = "vertical", className: str = "") -> Element:
    shape = "h-full w-px" if orientation == "vertical" else "w-full h-px"
    return <View className={cn("bg-border", shape, className)} />
