"""Textarea primitive, shadcn-style."""

from collections.abc import Callable

from ruo import Element
from component.ui.input import Input
from utils.cn import cn


TEXTAREA_SIZES = {"sm": "min-h-12", "default": "min-h-16", "lg": "min-h-24"}


def Textarea(
    value: str = "",
    onChange: Callable[[str], None] | None = None,
    placeholder: str = "",
    disabled: bool = False,
    variant: str = "default",
    size: str = "default",
    className: str = "",
) -> Element:
    """A multiline text field."""
    return (
        <Input
            value={value}
            onChange={onChange}
            placeholder={placeholder}
            disabled={disabled}
            multiline={True}
            variant={variant}
            className={cn("h-auto py-2", TEXTAREA_SIZES.get(size, TEXTAREA_SIZES["default"]), className)}
        />
    )
