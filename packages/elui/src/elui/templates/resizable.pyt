"""Resizable panels, shadcn-style."""

from typing import Any

from ruo import Element, View
from utils.cn import cn
from utils.renderChildren import renderChildren


RESIZABLE_VARIANTS = {
    "default": "border border-border",
    "outline": "border-2 border-border",
    "ghost": "",
}


def ResizablePanelGroup(
    children: Any = None,
    direction: str = "horizontal",
    variant: str = "default",
    className: str = "",
) -> Element:
    return (
        <View
            className={cn(
                "flex h-full w-full overflow-hidden rounded-md",
                RESIZABLE_VARIANTS.get(variant, RESIZABLE_VARIANTS["default"]),
                "flex-row" if direction == "horizontal" else "flex-col",
                className,
            )}
        >
            {renderChildren(children)}
        </View>
    )


def ResizablePanel(children: Any = None, size: float = 1, className: str = "") -> Element:
    return (
        <View className={cn("flex flex-col overflow-hidden", className)} style={{"flex": size}}>
            {renderChildren(children)}
        </View>
    )


RESIZABLE_HANDLE_VARIANTS = {"default": "bg-border", "subtle": "bg-muted"}


def ResizableHandle(
    direction: str = "horizontal",
    withHandle: bool = False,
    variant: str = "default",
    className: str = "",
) -> Element:
    grip: list[Element] = []
    if withHandle or variant == "grip":
        grip.append(<View className="h-6 w-1 rounded-full bg-border" />)
    shape = "h-full w-px" if direction == "horizontal" else "w-full h-px"
    return (
        <View
            className={cn(
                "flex items-center justify-center",
                RESIZABLE_HANDLE_VARIANTS.get(variant, RESIZABLE_HANDLE_VARIANTS["default"])
                if variant != "grip"
                else "bg-border",
                shape,
                className,
            )}
        >
            {grip}
        </View>
    )
