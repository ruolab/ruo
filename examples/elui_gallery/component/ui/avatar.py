"""Avatar primitives, shadcn-style."""

from __future__ import annotations

from typing import Any

from ruo import Element, Image, Text, View
from utils.cn import cn
from utils.renderChildren import renderChildren


AVATAR_VARIANTS = {
    "default": "bg-muted",
    "outline": "border border-border bg-transparent",
    "ghost": "bg-transparent",
}

AVATAR_SIZES = {"sm": "h-6 w-6", "default": "h-8 w-8", "lg": "h-10 w-10"}


def Avatar(
    children: Any,
    variant: str = "default",
    size: str = "default",
    className: str = "",
) -> Element:
    return (
        <View
            className={cn(
                "flex shrink-0 items-center justify-center overflow-hidden rounded-full",
                AVATAR_VARIANTS.get(variant, AVATAR_VARIANTS["default"]),
                AVATAR_SIZES.get(size, AVATAR_SIZES["default"]),
                className,
            )}
        >
            {renderChildren(children)}
        </View>
    )


def AvatarImage(src: str, className: str = "") -> Element:
    return <Image src={src} className={cn("h-full w-full object-cover", className)} />


def AvatarFallback(children: Any, className: str = "") -> Element:
    return (
        <Text className={cn("text-xs font-medium text-muted-foreground", className)}>
            {renderChildren(children)}
        </Text>
    )
