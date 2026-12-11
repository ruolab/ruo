"""Badge primitive, shadcn-style."""

from __future__ import annotations

from typing import Any

from ruo import Element, View, component


@component
def Badge(children: Any, variant: str = "default", className: str = "") -> Element:
    classes = " ".join(
        part
        for part in ("badge", f"badge-{variant}", className)
        if part
    )
    return <View className={classes}>{children}</View>
