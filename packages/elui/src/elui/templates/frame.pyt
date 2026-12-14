"""Frame primitives, shadcn/coss-style."""

from typing import Any

from ruo import Element, Text, View
from utils.cn import cn
from utils.renderChildren import renderChildren

FRAME_VARIANTS = {
    "default": "rounded-lg border border-border",
    "elevated": "rounded-lg border border-border shadow-sm",
    "ghost": "",
}


def Frame(children: Any = None, variant: str = "default", className: str = "") -> Element:
    """A framed container grouping related information."""
    return (
        <View className={cn("flex flex-col", FRAME_VARIANTS.get(variant, FRAME_VARIANTS["default"]), className)}>
            {renderChildren(children)}
        </View>
    )


def FrameHeader(children: Any = None, className: str = "") -> Element:
    return (
        <View className={cn("flex flex-col gap-1 p-3", className)}>{renderChildren(children)}</View>
    )


def FrameTitle(children: Any = None, className: str = "") -> Element:
    return (
        <Text className={cn("text-sm font-semibold", className)}>{renderChildren(children)}</Text>
    )


def FrameDescription(children: Any = None, className: str = "") -> Element:
    return (
        <Text className={cn("text-sm text-muted-foreground", className)}>
            {renderChildren(children)}
        </Text>
    )


def FramePanel(children: Any = None, className: str = "") -> Element:
    return (
        <View className={cn("flex flex-col gap-2 border-t border-border p-3", className)}>
            {renderChildren(children)}
        </View>
    )


def FrameFooter(children: Any = None, className: str = "") -> Element:
    return (
        <View className={cn("flex flex-row justify-end gap-2 border-t border-border p-3", className)}>
            {renderChildren(children)}
        </View>
    )
