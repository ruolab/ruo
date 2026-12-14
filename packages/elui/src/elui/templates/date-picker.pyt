"""Date picker, shadcn-style."""

from collections.abc import Callable

from ruo import Element, Text, View
from component.ui.button import Button
from component.ui.calendar import Calendar
from component.ui.icons import Calendar as CalendarIcon
from utils.cn import cn


DATE_PICKER_VARIANTS = {"default": "outline", "ghost": "ghost", "secondary": "secondary"}


def DatePicker(
    value: str = "",
    open: bool = False,
    onOpenChange: Callable[[bool], None] | None = None,
    onSelect: Callable[[str], None] | None = None,
    placeholder: str = "Pick a date",
    variant: str = "default",
    size: str = "default",
    className: str = "",
) -> Element:
    """A controlled date field backed by the Calendar primitive."""
    def toggle() -> None:
        if onOpenChange is not None:
            onOpenChange(not open)

    def select(nextValue: str) -> None:
        if onSelect is not None:
            onSelect(nextValue)
        if onOpenChange is not None:
            onOpenChange(False)

    panel: list[Element] = []
    if open:
        panel.append(
            <View className="mt-2">
                <Calendar value={value} onSelect={select} />
            </View>
        )
    return (
        <View className={cn("flex flex-col items-start", className)}>
            <Button
                variant={DATE_PICKER_VARIANTS.get(variant, DATE_PICKER_VARIANTS["default"])}
                size={size}
                onPress={toggle}
            >
                <CalendarIcon size={16} />
                <Text>{value or placeholder}</Text>
            </Button>
            {panel}
        </View>
    )
