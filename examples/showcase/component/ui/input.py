"""Input primitive, shadcn-style."""

from __future__ import annotations

from collections.abc import Callable

from ruo import Element, TextInput, component
from utils.cn import cn


@component
def Input(
    value: str = "",
    onChange: Callable[[str], None] | None = None,
    placeholder: str = "",
    className: str = "",
) -> Element:
    return (
        <TextInput
            className={cn(
                "h-9 w-full min-w-0 rounded-md border border-input bg-transparent "
                "px-3 py-1 text-sm shadow-xs transition-colors",
                className,
            )}
            value={value}
            placeholder={placeholder}
            onChange={onChange}
        />
    )
