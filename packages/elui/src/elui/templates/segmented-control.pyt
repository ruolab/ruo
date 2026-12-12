"""Segmented control, shadcn/coss-style."""

from collections.abc import Callable
from typing import Any

from ruo import Element, Text, View, useState
from utils.cn import cn


SEGMENTED_VARIANTS = {
    "default": "rounded-md bg-muted p-1",
    "pills": "rounded-full bg-transparent",
    "underline": "rounded-none border-b border-border p-0",
}

SEGMENTED_ACTIVE = {
    "default": "bg-background text-foreground",
    "pills": "bg-primary text-primary-foreground",
    "underline": "border-b-2 border-primary text-foreground",
}

SEGMENTED_SIZES = {
    "sm": "px-2 py-0.5 text-xs",
    "default": "px-3 py-1 text-sm",
    "lg": "px-4 py-1.5 text-base",
}


def SegmentedControl(
    items: list[dict[str, Any]] | None = None,
    value: str | None = None,
    defaultValue: str = "",
    onChange: Callable[[str], None] | None = None,
    variant: str = "default",
    size: str = "default",
    className: str = "",
) -> Element:
    """A controlled row of mutually exclusive options."""
    entries = items or []
    internal, setInternal = useState(defaultValue)
    activeValue = value if value is not None else internal

    def choose(nextValue: str) -> None:
        if value is None:
            setInternal(nextValue)
        if onChange is not None:
            onChange(nextValue)

    segments: list[Element] = []
    for entry in entries:
        entryValue = str(entry["value"])
        active = entryValue == activeValue
        segments.append(
            <View
                key={entryValue}
                onPress={lambda v=entryValue: choose(v)}
                className={cn(
                    "flex flex-1 items-center justify-center",
                    "rounded-none" if variant == "underline" else "rounded-sm",
                    SEGMENTED_SIZES.get(size, SEGMENTED_SIZES["default"]),
                    active
                        and SEGMENTED_ACTIVE.get(variant, SEGMENTED_ACTIVE["default"])
                        or "text-muted-foreground",
                )}
            >
                <Text>{str(entry.get("label", entryValue))}</Text>
            </View>
        )
    return (
        <View
            className={cn(
                "flex flex-row gap-1",
                SEGMENTED_VARIANTS.get(variant, SEGMENTED_VARIANTS["default"]),
                className,
            )}
        >
            {segments}
        </View>
    )
