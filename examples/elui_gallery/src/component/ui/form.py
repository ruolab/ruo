"""Form primitives, shadcn-style."""

from collections.abc import Callable
from typing import Any

from ruo import Element, View
from component.ui.button import Button
from utils.cn import cn
from utils.renderChildren import renderChildren


FORM_VARIANTS = {
    "default": "flex-col gap-4",
    "inline": "flex-row items-end gap-2",
    "card": "flex-col gap-4 rounded-md border border-border p-4",
}


def Form(
    children: Any = None,
    variant: str = "default",
    className: str = "",
    **props: Any,
) -> Element:
    """A form layout; field values stay owned by the application."""
    return View(
        children=renderChildren(children),
        className=cn("flex", FORM_VARIANTS.get(variant, FORM_VARIANTS["default"]), className),
        **props,
    )


def FormField(children: Any, className: str = "") -> Element:
    return View(children=renderChildren(children), className=cn("flex flex-col gap-2", className))


def FormItem(children: Any, className: str = "") -> Element:
    return View(children=renderChildren(children), className=cn("flex flex-col gap-2", className))


def FormLabel(children: Any, className: str = "") -> Element:
    return View(
        children=renderChildren(children),
        className=cn("text-sm font-medium", className),
    )


def FormControl(children: Any, className: str = "") -> Element:
    return View(children=renderChildren(children), className=cn("w-full", className))


def FormDescription(children: Any, className: str = "") -> Element:
    return View(
        children=renderChildren(children),
        className=cn("text-sm text-muted-foreground", className),
    )


def FormMessage(children: Any, className: str = "") -> Element:
    return View(
        children=renderChildren(children),
        className=cn("text-sm text-destructive", className),
    )


def FormSubmit(
    children: Any = None,
    onPress: Callable[[], None] | None = None,
    variant: str = "default",
    size: str = "default",
    className: str = "",
) -> Element:
    return (
        <Button
            variant={variant}
            size={size}
            onPress={onPress}
            className={cn("h-9 px-4 py-2", className)}
        >
            {children if children is not None else "Submit"}
        </Button>
    )
