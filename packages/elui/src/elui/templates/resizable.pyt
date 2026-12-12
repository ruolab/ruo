"""Resizable panels, shadcn-style."""

from typing import Any

from ruo import Element, View
from utils.cn import cn
from utils.renderChildren import renderChildren


def ResizablePanelGroup(
    children: Any = None,
    direction: str = "horizontal",
    className: str = "",
) -> Element:
    return (
        <View
            className={cn(
                "flex h-full w-full overflow-hidden rounded-md border border-border",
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


def ResizableHandle(
    direction: str = "horizontal",
    withHandle: bool = False,
    className: str = "",
) -> Element:
    grip: list[Element] = []
    if withHandle:
        grip.append(<View className="h-6 w-1 rounded-full bg-border" />)
    shape = "h-full w-px" if direction == "horizontal" else "w-full h-px"
    return (
        <View className={cn("flex items-center justify-center bg-border", shape, className)}>
            {grip}
        </View>
    )
