"""Aspect ratio primitive, shadcn-style."""

from typing import Any

from ruo import Element, View
from utils.cn import cn
from utils.renderChildren import renderChildren


def AspectRatio(
    children: Any = None,
    ratio: float = 16 / 9,
    className: str = "",
) -> Element:
    """A container that keeps *ratio* (width / height)."""
    return (
        <View
            className={cn("w-full", className)}
            style={{"aspectRatio": ratio}}
        >
            {renderChildren(children)}
        </View>
    )
