"""Slider primitive, shadcn-style."""

from collections.abc import Callable

from ruo import Element, Text, View
from utils.cn import cn


SLIDER_VARIANTS = {
    "default": "bg-primary",
    "success": "bg-success",
    "warning": "bg-warning",
    "destructive": "bg-destructive",
}

SLIDER_SIZES = {"sm": "h-1", "default": "h-1.5", "lg": "h-2.5"}


def Slider(
    value: float = 0,
    onChange: Callable[[float], None] | None = None,
    min: float = 0,
    max: float = 100,
    steps: int = 20,
    variant: str = "default",
    size: str = "default",
    className: str = "",
) -> Element:
    """A pressable segmented slider.

    Every segment sets the value at its center, which works on every backend
    without pointer coordinates.
    """
    span = max - min
    ratio = 0.0 if span <= 0 else (value - min) / span
    if ratio < 0:
        ratio = 0.0
    elif ratio > 1:
        ratio = 1.0
    segments: list[Element] = []
    for index in range(steps):
        target = min + span * (index + 0.5) / steps
        filled = (index + 0.5) / steps <= ratio
        segments.append(
            <View
                key={index}
                onPress={lambda t=target: onChange(t) if onChange is not None else None}
                className={cn(
                    SLIDER_SIZES.get(size, SLIDER_SIZES["default"]),
                    "flex-1",
                    SLIDER_VARIANTS.get(variant, SLIDER_VARIANTS["default"])
                    if filled
                    else "bg-input",
                )}
            />
        )
    return (
        <View className={cn("flex flex-col gap-1", className)}>
            <View className="flex flex-row items-center overflow-hidden rounded-full">
                {segments}
            </View>
            <Text className="text-xs text-muted-foreground">{f"{value:g}"}</Text>
        </View>
    )
