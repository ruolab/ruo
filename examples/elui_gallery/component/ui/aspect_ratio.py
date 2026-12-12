"""Aspect ratio primitive, shadcn-style."""

from typing import Any

from ruo import Element, View
from utils.cn import cn
from utils.renderChildren import renderChildren


ASPECT_RATIO_VARIANTS = {
    "default": "",
    "bordered": "rounded-md border border-border",
    "muted": "rounded-md bg-muted",
}


def AspectRatio(
    children: Any = None,
    ratio: float = 16 / 9,
    variant: str = "default",
    className: str = "",
) -> Element:
    """A container that keeps *ratio* (width / height)."""
    return (
        <View
            className={cn(
                "w-full",
                ASPECT_RATIO_VARIANTS.get(variant, ASPECT_RATIO_VARIANTS["default"]),
                className,
            )}
            style={{"aspectRatio": ratio}}
        >
            {renderChildren(children)}
        </View>
    )
