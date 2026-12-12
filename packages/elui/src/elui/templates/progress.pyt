"""Progress bar primitive, shadcn/coss-style."""

from __future__ import annotations

from ruo import Element, View, component
from utils.cn import cn


@component
def Progress(value: float = 0, className: str = "") -> Element:
    percent = max(0.0, min(100.0, value))
    return (
        <View
            className={cn("h-1.5 w-full overflow-hidden rounded-full bg-input", className)}
        >
            <View
                className="h-full rounded-full bg-primary"
                style={{"width": f"{percent:.1f}%"}}
            />
        </View>
    )
