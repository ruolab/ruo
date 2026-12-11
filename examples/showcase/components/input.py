"""Input and label primitives, shadcn-style."""

from __future__ import annotations

from collections.abc import Callable
from typing import Any

from ruo import Element, Text, TextInput, View, component


@component
def Input(
    value: str = "",
    onChange: Callable[[str], None] | None = None,
    placeholder: str = "",
    className: str = "",
) -> Element:
    classes = " ".join(part for part in ("input", className) if part)
    return (
        <TextInput
            className={classes}
            value={value}
            placeholder={placeholder}
            onChange={onChange}
        />
    )


@component
def Label(children: Any, className: str = "") -> Element:
    classes = " ".join(part for part in ("label", className) if part)
    return (
        <View className={classes}>
            <Text>{children}</Text>
        </View>
    )
