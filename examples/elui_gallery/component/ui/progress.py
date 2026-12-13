"""Progress bar primitive, shadcn/coss-style."""

from __future__ import annotations

from ruo import Element, View
from utils.cn import cn


PROGRESS_VARIANTS = {
    "default": "bg-primary",
    "success": "bg-success",
    "warning": "bg-warning",
    "destructive": "bg-destructive",
}

PROGRESS_SIZES = {"sm": "h-1", "default": "h-2", "lg": "h-3"}


def Progress(
    value: float = 0,
    variant: str = "default",
    size: str = "default",
    className: str = "",
) -> Element:
    percent = max(0.0, min(100.0, value))
    return (
        <View
            className={cn(
                "w-full overflow-hidden rounded-full bg-primary/20",
                PROGRESS_SIZES.get(size, PROGRESS_SIZES["default"]),
                className,
            )}
        >
            <View
                className={cn(
                    "h-full rounded-full",
                    PROGRESS_VARIANTS.get(variant, PROGRESS_VARIANTS["default"]),
                )}
                style={{"width": f"{percent:.1f}%"}}
            />
        </View>
    )
