"""Card primitives, shadcn-style."""

from __future__ import annotations

from typing import Any

from ruo import Element, View
from utils.cn import cn
from utils.renderChildren import renderChildren


CARD_VARIANTS = {
    "default": "border border-border bg-card text-card-foreground shadow-sm",
    "outline": "border border-border bg-transparent text-foreground",
    "elevated": "border border-border bg-card text-card-foreground shadow-md",
    "ghost": "bg-transparent text-foreground",
}


def Card(children: Any, variant: str = "default", className: str = "") -> Element:
    return (
        <View
            className={cn(
                "flex flex-col gap-4 rounded-xl py-4",
                CARD_VARIANTS.get(variant, CARD_VARIANTS["default"]),
                className,
            )}
        >
            {renderChildren(children)}
        </View>
    )


def CardHeader(children: Any, className: str = "") -> Element:
    return (
        <View className={cn("flex flex-col gap-2 px-4", className)}>
            {renderChildren(children)}
        </View>
    )


def CardTitle(children: Any, className: str = "") -> Element:
    return <View className={cn("font-semibold leading-none", className)}>{renderChildren(children)}</View>


def CardDescription(children: Any, className: str = "") -> Element:
    return <View className={cn("text-sm text-muted-foreground", className)}>{renderChildren(children)}</View>


def CardAction(children: Any, className: str = "") -> Element:
    return <View className={cn("flex items-center justify-end", className)}>{renderChildren(children)}</View>


def CardContent(children: Any, className: str = "") -> Element:
    return <View className={cn("px-4", className)}>{renderChildren(children)}</View>


def CardFooter(children: Any, className: str = "") -> Element:
    return <View className={cn("flex items-center px-4", className)}>{renderChildren(children)}</View>
