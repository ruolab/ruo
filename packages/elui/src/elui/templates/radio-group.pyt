"""Radio group primitive, shadcn-style."""

from collections.abc import Callable

from ruo import Element, Text, View
from utils.cn import cn


def RadioGroup(
    items: list[dict] | None = None,
    value: str = "",
    onChange: Callable[[str], None] | None = None,
    className: str = "",
) -> Element:
    """A controlled group of radio options."""
    entries = items or []
    options: list[Element] = []
    for entry in entries:
        entryValue = str(entry["value"])
        checked = entryValue == value
        marker: list[Element] = []
        if checked:
            marker.append(<View className="h-2 w-2 rounded-full bg-primary-foreground" />)
        options.append(
            <View
                key={entryValue}
                onPress={lambda v=entryValue: onChange(v) if onChange is not None else None}
                className="flex flex-row items-center gap-2"
            >
                <View
                    className={cn(
                        "flex h-4 w-4 items-center justify-center rounded-full border border-input",
                        checked and "border-primary bg-primary" or "",
                    )}
                >
                    {marker}
                </View>
                <Text className="text-sm">{str(entry.get("label", entryValue))}</Text>
            </View>
        )
    return <View className={cn("flex flex-col gap-2", className)}>{options}</View>
