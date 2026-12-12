"""Class-name composition + a documented Tailwind merge subset."""

from __future__ import annotations

from collections.abc import Mapping
from typing import Any

ClassValue = str | bool | int | float | None | list[Any] | tuple[Any, ...] | Mapping[str, bool]

_TEXT_SIZES = {
    "xs",
    "sm",
    "base",
    "lg",
    "xl",
    "2xl",
    "3xl",
    "4xl",
    "5xl",
    "6xl",
    "7xl",
    "8xl",
    "9xl",
}
_TEXT_ALIGN = {"left", "center", "right", "justify", "start", "end"}
_DISPLAY = {
    "block",
    "flex",
    "grid",
    "hidden",
    "contents",
    "inline",
    "inline-block",
    "inline-flex",
    "inline-grid",
    "none",
}
_POSITION = {"static", "relative", "absolute", "fixed", "sticky"}
_FONT_FAMILIES = {"sans", "serif", "mono"}
_FONT_WEIGHTS = {
    "thin",
    "extralight",
    "light",
    "normal",
    "medium",
    "semibold",
    "bold",
    "extrabold",
    "black",
}


def _flatten(value: Any, output: list[str]) -> None:
    if value is None or value is True or value is False:
        return
    if isinstance(value, str):
        if value:
            output.append(value)
        return
    if isinstance(value, (int, float)):
        output.append(str(value))
        return
    if isinstance(value, Mapping):
        for name, enabled in value.items():
            if enabled:
                output.append(str(name))
        return
    if isinstance(value, (list, tuple, set, frozenset)):
        for item in value:
            _flatten(item, output)
        return


def clsx(*inputs: Any) -> str:
    """Flatten shadcn `ClassValue` inputs into a class string."""
    output: list[str] = []
    for value in inputs:
        _flatten(value, output)
    return " ".join(output)


def _variantBase(className: str) -> str:
    return className.rsplit(":", 1)[-1] if ":" in className else className


def _conflictKey(className: str) -> str | None:
    base = _variantBase(className).lstrip("-")
    if base in _DISPLAY:
        return "display"
    if base in _POSITION:
        return "position"
    if base in {"flex-row", "flex-col", "flex-row-reverse", "flex-col-reverse"}:
        return "flex-direction"
    if base in {"flex-wrap", "flex-wrap-reverse", "flex-nowrap"}:
        return "flex-wrap"
    if base in {"flex-1", "flex-auto", "flex-initial", "flex-none"}:
        return "flex"
    if base in {"flex-grow", "grow"} or base.startswith(("flex-grow-", "grow-")):
        return "flex-grow"
    if base in {"flex-shrink", "shrink"} or base.startswith(("flex-shrink-", "shrink-")):
        return "flex-shrink"
    if base == "items-center" or base.startswith("items-"):
        return "align-items"
    if base == "justify-center" or base.startswith("justify-"):
        return "justify-content"
    if base.startswith("self-"):
        return "align-self"
    if base.startswith("content-"):
        return "align-content"
    if base.startswith("order-"):
        return "order"
    if base == "gap" or base.startswith("gap-"):
        return (
            "gap-x"
            if base.startswith(("gap-x-", "gap-x"))
            else "gap-y"
            if base.startswith(("gap-y-", "gap-y"))
            else "gap"
        )
    if base.startswith("gap-x-"):
        return "gap-x"
    if base.startswith("gap-y-"):
        return "gap-y"
    if base == "mx-auto" or base.startswith(("mx-auto", "mx-")):
        return "margin-x"
    if base.startswith("m-"):
        return "margin"
    if base.startswith("mx-"):
        return "margin-x"
    if base.startswith("my-"):
        return "margin-y"
    if base.startswith("mt-"):
        return "margin-top"
    if base.startswith("mr-"):
        return "margin-right"
    if base.startswith("mb-"):
        return "margin-bottom"
    if base.startswith("ml-"):
        return "margin-left"
    if base.startswith("p-"):
        return "padding"
    if base.startswith("px-"):
        return "padding-x"
    if base.startswith("py-"):
        return "padding-y"
    if base.startswith("pt-"):
        return "padding-top"
    if base.startswith("pr-"):
        return "padding-right"
    if base.startswith("pb-"):
        return "padding-bottom"
    if base.startswith("pl-"):
        return "padding-left"
    if base == "w" or base.startswith("w-"):
        return "width"
    if base == "h" or base.startswith("h-"):
        return "height"
    if base.startswith("min-w-"):
        return "min-width"
    if base.startswith("max-w-"):
        return "max-width"
    if base.startswith("min-h-"):
        return "min-height"
    if base.startswith("max-h-"):
        return "max-height"
    if base.startswith("size-"):
        return "size"
    if base == "rounded" or base.startswith("rounded-"):
        return "border-radius"
    if base == "border":
        return "border-width"
    if base.startswith("border-"):
        value = base[len("border-") :]
        if value in {"t", "r", "b", "l", "x", "y"} or value.split("-")[0] in {
            "t",
            "r",
            "b",
            "l",
            "x",
            "y",
        }:
            return "border-side-width"
        if value in {"solid", "dashed", "dotted", "double", "hidden", "none"}:
            return "border-style"
        if value[0].isdigit() or value == "px":
            return "border-width"
        return "border-color"
    if base == "bg" or base.startswith("bg-"):
        return "background-color"
    if base.startswith("from-"):
        return "gradient-from"
    if base.startswith("via-"):
        return "gradient-via"
    if base.startswith("to-"):
        return "gradient-to"
    if base.startswith("text-"):
        value = base[len("text-") :]
        if value in _TEXT_SIZES:
            return "font-size"
        if value in _TEXT_ALIGN:
            return "text-align"
        return "text-color"
    if base.startswith("font-"):
        value = base[len("font-") :]
        if value in _FONT_FAMILIES:
            return "font-family"
        if value in _FONT_WEIGHTS:
            return "font-weight"
    if base.startswith("leading-"):
        return "line-height"
    if base.startswith("tracking-"):
        return "letter-spacing"
    if base in {"underline", "no-underline", "overline", "line-through"}:
        return "text-decoration"
    if base in {"uppercase", "lowercase", "capitalize", "normal-case"}:
        return "text-transform"
    if base.startswith("whitespace-"):
        return "white-space"
    if base.startswith("truncate"):
        return "truncate"
    if base.startswith("line-clamp-"):
        return "line-clamp"
    if base.startswith("overflow-"):
        return "overflow"
    if base.startswith("overflow-x-"):
        return "overflow-x"
    if base.startswith("overflow-y-"):
        return "overflow-y"
    if base.startswith("cursor-"):
        return "cursor"
    if base.startswith("select-"):
        return "user-select"
    if base.startswith("pointer-events-"):
        return "pointer-events"
    if base.startswith("opacity-"):
        return "opacity"
    if base.startswith("scale-"):
        return "scale"
    if base.startswith("rotate-"):
        return "rotate"
    if base.startswith("translate-x-"):
        return "translate-x"
    if base.startswith("translate-y-"):
        return "translate-y"
    if base.startswith("transition"):
        return "transition"
    if base.startswith("duration-"):
        return "transition-duration"
    if base.startswith("delay-"):
        return "transition-delay"
    if base.startswith("ease-"):
        return "transition-timing"
    if base in {
        "shadow",
        "shadow-sm",
        "shadow-md",
        "shadow-lg",
        "shadow-xl",
        "shadow-none",
        "shadow-xs",
    } or base.startswith("shadow-"):
        return "box-shadow"
    return None


def twMerge(classes: str) -> str:
    """Merge common Tailwind conflicts; unknown classes are retained in order."""
    output: list[str] = []
    keys: dict[str, int] = {}
    # Preserve variants in conflict keys so hover:... doesn't override normal.
    for token in classes.split():
        rawBase, separator, _value = token.rpartition(":")
        variant = rawBase + separator if separator else ""
        keyName = _conflictKey(token)
        key = variant + keyName if keyName is not None else None
        if key is not None and key in keys:
            output[keys[key]] = ""
        if key is not None:
            keys[key] = len(output)
        output.append(token)
    return " ".join(token for token in output if token)


def mergeClasses(*inputs: Any) -> str:
    return cn(*inputs)


def cn(*inputs: Any) -> str:
    """Combine conditional classes + merge supported Tailwind conflicts."""
    return twMerge(clsx(*inputs))
