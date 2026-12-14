"""Native-looking select, shadcn-style, on Ruo's accessible ``Select``."""

from __future__ import annotations

from collections.abc import Callable, Sequence
from typing import Any

from ruo import Element, View
from ruo import Select as RuoSelect
from utils.cn import cn


def NativeSelect(
    options: Sequence[tuple[str, Any]] = (),
    value: str | None = None,
    onChange: Callable[[str], None] | None = None,
    size: str = "default",
    disabled: bool = False,
    className: str = "",
) -> Element:
    height = "h-8" if size == "sm" else "h-9"
    return (
        <View
            className={cn(
                "relative w-fit min-w-0 rounded-md border border-input bg-transparent text-sm shadow-xs",
                height,
                "pointer-events-none opacity-50" if disabled else "",
                className,
            )}
        >
            <RuoSelect options={options} value={value} onChange={None if disabled else onChange} />
        </View>
    )
