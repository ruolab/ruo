"""Form + fields + submit, shadcn-style."""

from __future__ import annotations

from collections.abc import Callable, Mapping
from typing import Any

from ruo import Button as RuoButton
from ruo import Element, Form as RuoForm, View, component
from utils.cn import cn
from utils.renderChildren import renderChildren

__all__ = ["Form", "FormControl", "FormField", "FormItem", "FormMessage", "FormSubmit"]


@component
def Form(
    children: Any = None,
    onSubmit: Callable[[Mapping[str, str]], None] | None = None,
    action: Callable[[Mapping[str, str]], Any] | str | None = None,
    className: str = "",
    **props: Any,
) -> Element:
    return RuoForm(
        action=action,
        onSubmit=onSubmit,
        children=renderChildren(children),
        className=cn("flex flex-col gap-4", className),
        **props,
    )


@component
def FormField(children: Any, className: str = "") -> Element:
    return View(children=renderChildren(children), className=cn("flex flex-col gap-2", className))


@component
def FormItem(children: Any, className: str = "") -> Element:
    return View(children=renderChildren(children), className=cn("flex flex-col gap-2", className))


@component
def FormMessage(children: Any, className: str = "") -> Element:
    return View(
        children=renderChildren(children),
        className=cn("text-sm text-destructive", className),
    )


@component
def FormControl(children: Any, className: str = "") -> Element:
    return View(children=renderChildren(children), className=cn("w-full", className))


@component
def FormSubmit(children: Any = None, className: str = "") -> Element:
    return RuoButton(
        children=renderChildren(children if children is not None else "Submit"),
        type="submit",
        className=cn("h-9 px-4 py-2", className),
    )
