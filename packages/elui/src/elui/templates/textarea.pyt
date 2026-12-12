"""Textarea primitive, shadcn-style."""

from collections.abc import Callable

from ruo import Element
from component.ui.input import Input
from utils.cn import cn


def Textarea(
    value: str = "",
    onChange: Callable[[str], None] | None = None,
    placeholder: str = "",
    disabled: bool = False,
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
            className={cn("h-auto min-h-20 py-2", className)}
        />
    )
