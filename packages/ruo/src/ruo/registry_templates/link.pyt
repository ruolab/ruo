"""Link primitive, shadcn-style."""

from __future__ import annotations

from collections.abc import Callable
from typing import Any

from ruo import Element, Link as RuoLink, component
from utils.cn import cn
from utils.renderChildren import renderChildren


@component
def Link(
    children: Any,
    href: str = "",
    onPress: Callable[[], None] | None = None,
    className: str = "",
    style: Any = None,
    target: str | None = None,
    title: str | None = None,
    **props: Any,
) -> Element:
    return RuoLink(
        children=renderChildren(children),
        href=href,
        onPress=onPress,
        className=cn("text-primary underline", className),
        style=style,
        target=target,
        title=title,
        **props,
    )
