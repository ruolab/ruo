"""Card primitives, shadcn-style."""

from __future__ import annotations

from typing import Any

from ruo import Element, View, component
from utils.cn import cn
from utils.renderChildren import renderChildren


@component
def Card(children: Any, className: str = "") -> Element:
    return (
        <View
            className={cn(
                "flex flex-col gap-4 rounded-xl border border-border bg-card py-4 text-card-foreground shadow-sm",
                className,
            )}
        >
            {renderChildren(children)}
        </View>
    )


@component
def CardHeader(children: Any, className: str = "") -> Element:
    return (
        <View className={cn("flex flex-col gap-2 px-4", className)}>
            {renderChildren(children)}
        </View>
    )


@component
def CardTitle(children: Any, className: str = "") -> Element:
    return <View className={cn("font-semibold leading-none", className)}>{renderChildren(children)}</View>


@component
def CardDescription(children: Any, className: str = "") -> Element:
    return <View className={cn("text-sm text-muted-foreground", className)}>{renderChildren(children)}</View>


@component
def CardAction(children: Any, className: str = "") -> Element:
    return <View className={cn("flex items-center justify-end", className)}>{renderChildren(children)}</View>


@component
def CardContent(children: Any, className: str = "") -> Element:
    return <View className={cn("px-4", className)}>{renderChildren(children)}</View>


@component
def CardFooter(children: Any, className: str = "") -> Element:
    return <View className={cn("flex items-center px-4", className)}>{renderChildren(children)}</View>
