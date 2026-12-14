"""Radio group primitive, shadcn-style."""

from collections.abc import Callable

from ruo import Element, Text, View, useState
from utils.cn import cn


RADIO_SIZES = {
    "sm": ("h-3 w-3", "h-1.5 w-1.5", "text-xs"),
    "default": ("h-4 w-4", "h-2 w-2", "text-sm"),
    "lg": ("h-5 w-5", "h-2.5 w-2.5", "text-base"),
}


def RadioGroup(
    items: list[dict] | None = None,
    value: str | None = None,
    defaultValue: str = "",
    onChange: Callable[[str], None] | None = None,
    variant: str = "default",
    size: str = "default",
    className: str = "",
) -> Element:
    """A controlled group of radio options."""
    entries = items or []
    internal, setInternal = useState(defaultValue)
    active = value if value is not None else internal

    def choose(nextValue: str) -> None:
        if value is None:
            setInternal(nextValue)
        if onChange is not None:
            onChange(nextValue)

    boxSize, dotSize, textSize = RADIO_SIZES.get(size, RADIO_SIZES["default"])
    options: list[Element] = []
    for entry in entries:
        entryValue = str(entry["value"])
        checked = entryValue == active
        marker: list[Element] = []
        if checked:
            marker.append(
                <View className={cn("rounded-full bg-primary-foreground", dotSize)} />
            )
        options.append(
            <View
                key={entryValue}
                onPress={lambda v=entryValue: choose(v)}
                className={cn(
                    "flex flex-row items-center gap-2",
                    variant == "card" and "rounded-md border border-border p-2" or "",
                )}
            >
                <View
                    className={cn(
                        "flex items-center justify-center rounded-full border border-input",
                        boxSize,
                        checked and "border-primary bg-primary" or "",
                    )}
                >
                    {marker}
                </View>
                <Text className={textSize}>{str(entry.get("label", entryValue))}</Text>
            </View>
        )
    return <View className={cn("flex flex-col gap-2", className)}>{options}</View>
