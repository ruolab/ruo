"""Number field, shadcn/coss-style."""

from collections.abc import Callable

from ruo import Element, View
from component.ui.button import Button
from component.ui.icons import Minus, Plus
from component.ui.input import Input
from utils.cn import cn


NUMBER_FIELD_SIZES = {
    "sm": ("h-7 w-16 text-xs", "icon-xs"),
    "default": ("h-9 w-20 text-sm", "icon-sm"),
    "lg": ("h-10 w-24 text-base", "icon"),
}


def NumberField(
    value: float = 0,
    onChange: Callable[[float], None] | None = None,
    minimum: float | None = None,
    maximum: float | None = None,
    step: float = 1,
    variant: str = "default",
    size: str = "default",
    className: str = "",
) -> Element:
    """A numeric input with decrement/increment buttons."""

    def clamp(candidate: float) -> float:
        if minimum is not None and candidate < minimum:
            candidate = minimum
        if maximum is not None and candidate > maximum:
            candidate = maximum
        return candidate

    def update(delta: float) -> None:
        if onChange is not None:
            onChange(clamp(value + delta))

    def setText(text: str) -> None:
        if onChange is None:
            return
        try:
            parsed = float(text)
        except ValueError:
            return
        onChange(clamp(parsed))

    fieldSize, buttonSize = NUMBER_FIELD_SIZES.get(size, NUMBER_FIELD_SIZES["default"])
    return (
        <View className={cn("flex flex-row items-center gap-1", className)}>
            <Button variant="outline" size={buttonSize} onPress={lambda: update(-step)}>
                <Minus size={14} />
            </Button>
            <Input
                value={f"{value:g}"}
                onChange={setText}
                variant={variant}
                className={cn(fieldSize, "text-center")}
            />
            <Button variant="outline" size={buttonSize} onPress={lambda: update(step)}>
                <Plus size={14} />
            </Button>
        </View>
    )
