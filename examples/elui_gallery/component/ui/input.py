"""Input primitive, shadcn-style."""

from __future__ import annotations

from collections.abc import Callable

from ruo import Element, Input as RuoInput
from utils.cn import cn


INPUT_VARIANTS = {
    "default": "border border-input bg-transparent",
    "filled": "border border-transparent bg-muted",
    "ghost": "border border-transparent bg-transparent",
}

INPUT_SIZES = {
    "sm": "h-8 px-2 py-0.5 text-xs",
    "default": "h-9 px-3 py-1 text-sm",
    "lg": "h-10 px-4 py-2 text-base",
}


def Input(
    value: str = "",
    onChange: Callable[[str], None] | None = None,
    placeholder: str = "",
    disabled: bool = False,
    multiline: bool = False,
    variant: str = "default",
    size: str = "default",
    className: str = "",
) -> Element:
    return (
        <RuoInput
            className={cn(
                "w-full min-w-0 rounded-md shadow-xs transition-colors outline-none",
                "focus-visible:border-ring focus-visible:ring-2",
                "disabled:opacity-50 disabled:pointer-events-none",
                "placeholder:text-muted-foreground",
                INPUT_VARIANTS.get(variant, INPUT_VARIANTS["default"]),
                INPUT_SIZES.get(size, INPUT_SIZES["default"]),
                className,
            )}
            value={value}
            placeholder={placeholder}
            onChange={onChange}
            disabled={disabled}
            multiline={multiline}
        />
    )
