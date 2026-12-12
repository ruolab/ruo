"""Avatar primitives, shadcn-style."""

from __future__ import annotations

from typing import Any

from ruo import Element, Image, Text, View
from utils.cn import cn
from utils.renderChildren import renderChildren


def Avatar(children: Any, className: str = "") -> Element:
    return (
        <View
            className={cn(
                "flex h-8 w-8 shrink-0 items-center justify-center overflow-hidden rounded-full bg-muted",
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
