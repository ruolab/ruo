"""Meter primitive, shadcn/coss-style."""

from ruo import Element, Text, View
from utils.cn import cn


METER_VARIANTS = {
    "default": "bg-primary",
    "success": "bg-success",
    "warning": "bg-warning",
    "destructive": "bg-destructive",
}

METER_SIZES = {"sm": "h-1", "default": "h-2", "lg": "h-3"}


def Meter(
    value: float = 0,
    minimum: float = 0,
    maximum: float = 100,
    label: str = "",
    variant: str = "default",
    size: str = "default",
    className: str = "",
) -> Element:
    """A labeled gauge for a bounded value."""
    span = maximum - minimum
    ratio = 0.0 if span <= 0 else (value - minimum) / span
    if ratio < 0:
        ratio = 0.0
    elif ratio > 1:
        ratio = 1.0
    header: list[Element] = []
    if label:
        header.append(<Text className="text-sm font-medium">{label}</Text>)
    header.append(<Text className="text-sm text-muted-foreground">{f"{ratio * 100:.0f}%"}</Text>)
    return (
        <View className={cn("flex flex-col gap-1", className)}>
            <View className="flex flex-row items-center justify-between">{header}</View>
            <View
                className={cn(
                    "w-full overflow-hidden rounded-full bg-muted",
                    METER_SIZES.get(size, METER_SIZES["default"]),
                )}
            >
                <View
                    className={cn(
                        "h-full rounded-full",
                        METER_VARIANTS.get(variant, METER_VARIANTS["default"]),
                    )}
                    style={{"width": f"{ratio * 100:.1f}%"}}
                />
            </View>
        </View>
    )
