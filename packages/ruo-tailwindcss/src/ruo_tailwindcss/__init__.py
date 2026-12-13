"""The Tailwind utilities Ruo understands.

Used by ``@import "tailwindcss";`` in a stylesheet: Ruo expands it with the
utilities it can render. Only classes Ruo can actually consume are emitted;
this is not Tailwind CSS complete. Utility names follow shadcn / Tailwind
conventions where supported.
"""

from __future__ import annotations

import re

from ruo_tailwindcss.engine import (
    COLORS as COLORS,
)
from ruo_tailwindcss.engine import (
    OKLCH_COLORS as OKLCH_COLORS,
)
from ruo_tailwindcss.engine import (
    TailwindConfig as TailwindConfig,
)
from ruo_tailwindcss.engine import (
    TailwindEnvironment as TailwindEnvironment,
)
from ruo_tailwindcss.engine import (
    expandApply as expandApply,
)
from ruo_tailwindcss.engine import (
    tailwindSheet as tailwindSheet,
)
from ruo_tailwindcss.engine import (
    tw as tw,
)
from ruo_tailwindcss.engine import (
    utilityStyle as utilityStyle,
)

from .canonical import KEYFRAMES, canonicalUtilities

_SPACING: dict[str, float] = {
    "0": 0.0,
    "px": 0.25,
    "0.5": 0.5,
    "1": 1.0,
    "1.5": 1.5,
    "2": 2.0,
    "2.5": 2.5,
    "3": 3.0,
    "3.5": 3.5,
    "4": 4.0,
    "5": 5.0,
    "6": 6.0,
    "7": 7.0,
    "8": 8.0,
    "9": 9.0,
    "10": 10.0,
    "11": 11.0,
    "12": 12.0,
    "14": 14.0,
    "16": 16.0,
    "20": 20.0,
    "24": 24.0,
    "28": 28.0,
    "32": 32.0,
    "36": 36.0,
    "40": 40.0,
    "48": 48.0,
    "56": 56.0,
    "60": 60.0,
    "64": 64.0,
    "72": 72.0,
    "80": 80.0,
    "96": 96.0,
}

_SPACING_PX = {name: value * 4 for name, value in _SPACING.items()}
_SPACING_PX["px"] = 1.0

_COLORS = {
    "transparent": "transparent",
    "black": "#000000",
    "white": "#FFFFFF",
    "background": "var(--background)",
    "foreground": "var(--foreground)",
    "card": "var(--card)",
    "card-foreground": "var(--card-foreground)",
    "popover": "var(--popover)",
    "popover-foreground": "var(--popover-foreground)",
    "primary": "var(--primary)",
    "primary-foreground": "var(--primary-foreground)",
    "secondary": "var(--secondary)",
    "secondary-foreground": "var(--secondary-foreground)",
    "muted": "var(--muted)",
    "muted-foreground": "var(--muted-foreground)",
    "accent": "var(--accent)",
    "accent-foreground": "var(--accent-foreground)",
    "destructive": "var(--destructive)",
    "destructive-foreground": "var(--destructive-foreground)",
    "border": "var(--border)",
    "input": "var(--input)",
    "ring": "var(--ring)",
}

_MAX_WIDTHS: dict[str, str] = {
    "none": "none",
    "xs": "320px",
    "sm": "384px",
    "md": "448px",
    "lg": "512px",
    "xl": "576px",
    "2xl": "672px",
    "3xl": "768px",
    "4xl": "896px",
    "5xl": "1024px",
    "6xl": "1152px",
    "7xl": "1280px",
    "full": "100%",
    "screen": "100vw",
}


def _px(value: float) -> str:
    return f"{value:g}px"


def _escape(name: str) -> str:
    """Escape a class name as a CSS identifier (``h-1.5`` -> ``h-1\\.5``)."""
    output: list[str] = []
    for index, char in enumerate(name):
        if char.isalnum() or char in ("-", "_"):
            if index == 0 and char.isdigit():
                # A leading digit must be written as a hex escape.
                output.append(f"\\3{char} ")
            else:
                output.append(char)
        else:
            output.append("\\" + char)
    return "".join(output)


def _cls(name: str, body: str) -> str:
    return f".{_escape(name)} {{ {body} }}"


def _spacingUtilities() -> list[str]:
    rules: list[str] = []
    for name, value in _SPACING_PX.items():
        length = _px(value)
        rules.extend(
            [
                _cls(f"p-{name}", f"padding: {length};"),
                _cls(f"px-{name}", f"padding-left: {length}; padding-right: {length};"),
                _cls(f"py-{name}", f"padding-top: {length}; padding-bottom: {length};"),
                _cls(f"pt-{name}", f"padding-top: {length};"),
                _cls(f"pr-{name}", f"padding-right: {length};"),
                _cls(f"pb-{name}", f"padding-bottom: {length};"),
                _cls(f"pl-{name}", f"padding-left: {length};"),
                _cls(f"m-{name}", f"margin: {length};"),
                _cls(f"mx-{name}", f"margin-left: {length}; margin-right: {length};"),
                _cls(f"my-{name}", f"margin-top: {length}; margin-bottom: {length};"),
                _cls(f"mt-{name}", f"margin-top: {length};"),
                _cls(f"mr-{name}", f"margin-right: {length};"),
                _cls(f"mb-{name}", f"margin-bottom: {length};"),
                _cls(f"ml-{name}", f"margin-left: {length};"),
                _cls(f"gap-{name}", f"gap: {length};"),
                _cls(f"gap-x-{name}", f"column-gap: {length};"),
                _cls(f"gap-y-{name}", f"row-gap: {length};"),
            ]
        )
    rules.extend(
        [
            _cls("mx-auto", "margin-left: auto; margin-right: auto;"),
            _cls("my-auto", "margin-top: auto; margin-bottom: auto;"),
            _cls("mt-auto", "margin-top: auto;"),
            _cls("mr-auto", "margin-right: auto;"),
            _cls("mb-auto", "margin-bottom: auto;"),
            _cls("ml-auto", "margin-left: auto;"),
        ]
    )
    return rules


def _sizingUtilities() -> list[str]:
    rules: list[str] = []
    for name, value in _SPACING_PX.items():
        length = _px(value)
        rules.extend(
            [
                _cls(f"w-{name}", f"width: {length};"),
                _cls(f"h-{name}", f"height: {length};"),
                _cls(f"min-w-{name}", f"min-width: {length};"),
                _cls(f"min-h-{name}", f"min-height: {length};"),
                _cls(f"max-w-{name}", f"max-width: {length};"),
                _cls(f"max-h-{name}", f"max-height: {length};"),
                _cls(f"size-{name}", f"width: {length}; height: {length};"),
                _cls(
                    f"inset-{name}",
                    f"top: {length}; right: {length}; bottom: {length}; left: {length};",
                ),
                _cls(f"top-{name}", f"top: {length};"),
                _cls(f"right-{name}", f"right: {length};"),
                _cls(f"bottom-{name}", f"bottom: {length};"),
                _cls(f"left-{name}", f"left: {length};"),
            ]
        )
    rules.extend(
        [
            _cls("w-full", "width: 100%;"),
            _cls("w-screen", "width: 100vw;"),
            _cls("w-auto", "width: auto;"),
            _cls("w-fit", "width: fit-content;"),
            _cls("w-min", "width: min-content;"),
            _cls("w-max", "width: max-content;"),
            _cls("w-1/2", "width: 50%;"),
            _cls("w-1/3", "width: 33.333333%;"),
            _cls("w-2/3", "width: 66.666667%;"),
            _cls("w-1/4", "width: 25%;"),
            _cls("w-3/4", "width: 75%;"),
            _cls("h-full", "height: 100%;"),
            _cls("h-screen", "height: 100vh;"),
            _cls("h-dvh", "height: 100dvh;"),
            _cls("h-auto", "height: auto;"),
            _cls("h-fit", "height: fit-content;"),
            _cls("min-w-0", "min-width: 0;"),
            _cls("min-w-full", "min-width: 100%;"),
            _cls("min-h-0", "min-height: 0;"),
            _cls("min-h-full", "min-height: 100%;"),
            _cls("min-h-screen", "min-height: 100vh;"),
            _cls("min-h-dvh", "min-height: 100dvh;"),
            _cls("max-w-none", "max-width: none;"),
            _cls("max-w-full", "max-width: 100%;"),
            _cls("max-w-screen", "max-width: 100vw;"),
            _cls("aspect-square", "aspect-ratio: 1;"),
            _cls("aspect-video", "aspect-ratio: 1.7777777777777777;"),
        ]
    )
    for name, maxWidth in _MAX_WIDTHS.items():
        rules.append(_cls(f"max-w-{name}", f"max-width: {maxWidth};"))
    return rules


def _colorUtilities() -> list[str]:
    rules: list[str] = []
    for name, value in _COLORS.items():
        rules.extend(
            [
                _cls(f"bg-{name}", f"background-color: {value};"),
                _cls(f"text-{name}", f"color: {value};"),
                _cls(f"border-{name}", f"border-color: {value};"),
                _cls(f"border-t-{name}", f"border-top-color: {value};"),
                _cls(f"border-r-{name}", f"border-right-color: {value};"),
                _cls(f"border-b-{name}", f"border-bottom-color: {value};"),
                _cls(f"border-l-{name}", f"border-left-color: {value};"),
                _cls(f"outline-{name}", f"outline-color: {value};"),
                _cls("outline", "outline: 2px solid;"),
                _cls(f"scrollbar-thumb-{name}", f"scrollbar-thumb-color: {value};"),
                _cls(f"scrollbar-track-{name}", f"scrollbar-track-color: {value};"),
            ]
        )
    return rules


_ARBITRARY = re.compile(
    r"^(?:(?P<variant>[a-z-]+):)?(?P<prefix>[a-z][a-z0-9-]*)-\[(?P<value>.+)\]$"
)
_VARIANTS = {
    "hover": ":hover",
    "focus": ":focus",
    "active": ":active",
    "disabled": ":disabled",
    "checked": ":checked",
}


def _declarationIndex(rules: list[str]) -> tuple[dict[str, str], dict[str, str]]:
    """prefix -> declarations of a simple utility, and its color variant."""
    index: dict[str, str] = {}
    colors: dict[str, str] = {}
    for rule in rules:
        match = re.match(r"^\.([a-z][a-z0-9-]*)-[\w.]+ \{ (.+) \}$", rule)
        if match is None:
            continue
        prefix, body = match.group(1), match.group(2)
        index.setdefault(prefix, body)
        if "color:" in body:
            colors.setdefault(prefix, body)
    return index, colors


def _arbitraryRules(tokens: list[str], rules: list[str]) -> list[str]:
    """CSS for arbitrary-value classes such as ``w-[120px]`` or ``bg-[#fff]``.

    The declarations are taken from the generated utility with the same
    prefix, with the value substituted: ``w-4 { width: 16px }`` gives
    ``.w-[120px] { width: 120px }``. Color values use the color utility of the
    prefix (``text-[#f00]`` is a text color, not a font size).
    """
    index, colors = _declarationIndex(rules)
    extra: list[str] = []
    for token in tokens:
        match = _ARBITRARY.match(token)
        if match is None:
            continue
        prefix = match.group("prefix")
        value = match.group("value")
        variant = match.group("variant")
        suffix = _VARIANTS.get(variant or "", "")
        if variant and not suffix:
            continue
        isColor = value.startswith(("#", "rgb(", "rgba(", "hsl(", "hsla(", "color(", "var("))
        template = (colors.get(prefix) if isColor else None) or index.get(prefix)
        if template is None:
            continue
        declarations = " ".join(
            f"{part.partition(':')[0].strip()}: {value};"
            for part in template.split(";")
            if part.partition(":")[0].strip()
        )
        extra.append(f".{_escape(token)}{suffix} {{ {declarations} }}")
    return extra


def tailwindCss(arbitrary: list[str] | None = None) -> str:
    """Return a renderer-compatible Tailwind utility subset as CSS.

    *arbitrary* adds the arbitrary-value classes the app uses
    (``w-[120px]``), see :func:`_arbitraryRules`.
    """
    rules: list[str] = [
        _cls("block", "display: block;"),
        _cls("flex", "display: flex;"),
        _cls("grid", "display: grid;"),
        _cls("hidden", "display: none;"),
        _cls("relative", "position: relative;"),
        _cls("absolute", "position: absolute;"),
        _cls("fixed", "position: fixed;"),
        _cls("sticky", "position: sticky;"),
        _cls("static", "position: static;"),
        _cls("flex-row", "flex-direction: row;"),
        _cls("flex-col", "flex-direction: column;"),
        _cls("flex-row-reverse", "flex-direction: row-reverse;"),
        _cls("flex-col-reverse", "flex-direction: column-reverse;"),
        _cls("flex-wrap", "flex-wrap: wrap;"),
        _cls("flex-wrap-reverse", "flex-wrap: wrap-reverse;"),
        _cls("flex-nowrap", "flex-wrap: nowrap;"),
        _cls("items-start", "align-items: flex-start;"),
        _cls("items-center", "align-items: center;"),
        _cls("items-end", "align-items: flex-end;"),
        _cls("items-stretch", "align-items: stretch;"),
        _cls("items-baseline", "align-items: baseline;"),
        _cls("justify-start", "justify-content: flex-start;"),
        _cls("justify-center", "justify-content: center;"),
        _cls("justify-end", "justify-content: flex-end;"),
        _cls("justify-between", "justify-content: space-between;"),
        _cls("justify-around", "justify-content: space-around;"),
        _cls("justify-evenly", "justify-content: space-evenly;"),
        _cls("content-start", "align-content: flex-start;"),
        _cls("content-center", "align-content: center;"),
        _cls("content-end", "align-content: flex-end;"),
        _cls("content-between", "align-content: space-between;"),
        _cls("content-around", "align-content: space-around;"),
        _cls("content-evenly", "align-content: space-evenly;"),
        _cls("self-start", "align-self: flex-start;"),
        _cls("self-center", "align-self: center;"),
        _cls("self-end", "align-self: flex-end;"),
        _cls("self-stretch", "align-self: stretch;"),
        _cls("flex-1", "flex: 1;"),
        _cls("flex-auto", "flex: auto;"),
        _cls("flex-initial", "flex: 0;"),
        _cls("flex-none", "flex: none;"),
        _cls("grow", "flex-grow: 1;"),
        _cls("grow-0", "flex-grow: 0;"),
        _cls("shrink", "flex-shrink: 1;"),
        _cls("shrink-0", "flex-shrink: 0;"),
        _cls("flex-grow", "flex-grow: 1;"),
        _cls("flex-shrink", "flex-shrink: 1;"),
        _cls("order-1", "order: 1;"),
        _cls("order-2", "order: 2;"),
        _cls("order-first", "order: -1;"),
        _cls("order-last", "order: 999;"),
        _cls("overflow-auto", "overflow: auto;"),
        _cls("overflow-hidden", "overflow: hidden;"),
        _cls("overflow-scroll", "overflow: scroll;"),
        _cls("overflow-visible", "overflow: visible;"),
        _cls("overflow-clip", "overflow: clip;"),
        _cls("overflow-x-auto", "overflow-x: auto;"),
        _cls("overflow-y-auto", "overflow-y: auto;"),
        _cls("overflow-x-hidden", "overflow-x: hidden;"),
        _cls("overflow-y-hidden", "overflow-y: hidden;"),
        _cls("overflow-x-scroll", "overflow-x: scroll;"),
        _cls("overflow-y-scroll", "overflow-y: scroll;"),
        _cls("overflow-x-clip", "overflow-x: clip;"),
        _cls("overflow-y-clip", "overflow-y: clip;"),
        _cls("scrollbar", "scrollbar-width: thin;"),
        _cls("scrollbar-thin", "scrollbar-width: thin;"),
        _cls("scrollbar-auto", "scrollbar-width: auto;"),
        _cls("scrollbar-none", "scrollbar-width: none;"),
        _cls("scrollbar-w-1", "scrollbar-width: 4px;"),
        _cls("scrollbar-w-2", "scrollbar-width: 8px;"),
        _cls("scrollbar-w-4", "scrollbar-width: 16px;"),
        _cls("scrollbar-w-8", "scrollbar-width: 32px;"),
        _cls("scrollbar-radius", "scrollbar-radius: 4px;"),
        _cls("scrollbar-radius-1", "scrollbar-radius: 4px;"),
        _cls("scrollbar-radius-2", "scrollbar-radius: 8px;"),
        _cls("scrollbar-radius-4", "scrollbar-radius: 16px;"),
        _cls("scrollbar-radius-8", "scrollbar-radius: 32px;"),
        _cls("scrollbar-radius-full", "scrollbar-radius: 9999px;"),
        _cls("rounded-none", "border-radius: 0;"),
        _cls("rounded", "border-radius: 4px;"),
        _cls("rounded-sm", "border-radius: 4px;"),
        _cls("rounded-md", "border-radius: 6px;"),
        _cls("rounded-lg", "border-radius: 8px;"),
        _cls("rounded-xl", "border-radius: 12px;"),
        _cls("rounded-2xl", "border-radius: 16px;"),
        _cls("rounded-full", "border-radius: 9999px;"),
        _cls("border", "border-width: 1px;"),
        _cls("border-0", "border-width: 0;"),
        _cls("border-2", "border-width: 2px;"),
        _cls("border-4", "border-width: 4px;"),
        _cls("border-8", "border-width: 8px;"),
        _cls("border-t", "border-top-width: 1px;"),
        _cls("border-r", "border-right-width: 1px;"),
        _cls("border-b", "border-bottom-width: 1px;"),
        _cls("border-l", "border-left-width: 1px;"),
        _cls("border-t-0", "border-top-width: 0;"),
        _cls("border-r-0", "border-right-width: 0;"),
        _cls("border-b-0", "border-bottom-width: 0;"),
        _cls("border-l-0", "border-left-width: 0;"),
        _cls("border-t-2", "border-top-width: 2px;"),
        _cls("border-r-2", "border-right-width: 2px;"),
        _cls("border-b-2", "border-bottom-width: 2px;"),
        _cls("border-l-2", "border-left-width: 2px;"),
        _cls("shadow-none", "box-shadow: none;"),
        _cls("shadow-xs", "box-shadow: 0 1px 2px #0000000D;"),
        _cls("shadow-sm", "box-shadow: 0 1px 3px #0000001A;"),
        _cls("shadow", "box-shadow: 0 1px 3px #0000001A;"),
        _cls("shadow-md", "box-shadow: 0 4px 6px #0000001A;"),
        _cls("shadow-lg", "box-shadow: 0 10px 15px #0000001A;"),
        _cls("shadow-xl", "box-shadow: 0 20px 25px #0000001A;"),
        _cls("opacity-0", "opacity: 0;"),
        _cls("opacity-50", "opacity: 0.5;"),
        _cls("opacity-75", "opacity: 0.75;"),
        _cls("opacity-100", "opacity: 1;"),
        _cls("text-left", "text-align: left;"),
        _cls("text-center", "text-align: center;"),
        _cls("text-right", "text-align: right;"),
        _cls("text-justify", "text-align: justify;"),
        _cls("text-start", "text-align: start;"),
        _cls("text-end", "text-align: end;"),
        _cls("text-xs", "font-size: 12px;"),
        _cls("text-sm", "font-size: 14px;"),
        _cls("text-base", "font-size: 16px;"),
        _cls("text-lg", "font-size: 18px;"),
        _cls("text-xl", "font-size: 20px;"),
        _cls("text-2xl", "font-size: 24px;"),
        _cls("text-3xl", "font-size: 30px;"),
        _cls("text-4xl", "font-size: 36px;"),
        _cls("font-normal", "font-weight: normal;"),
        _cls("font-medium", "font-weight: 500;"),
        _cls("font-semibold", "font-weight: 600;"),
        _cls("font-bold", "font-weight: bold;"),
        _cls("font-sans", "font-family: Adwaita Sans;"),
        _cls("font-serif", "font-family: serif;"),
        _cls("font-mono", "font-family: monospace;"),
        _cls("leading-none", "line-height: 1;"),
        _cls("leading-tight", "line-height: 1.25;"),
        _cls("leading-snug", "line-height: 1.375;"),
        _cls("leading-normal", "line-height: 1.5;"),
        _cls("leading-relaxed", "line-height: 1.625;"),
        _cls("leading-loose", "line-height: 2;"),
        _cls("tracking-tight", "letter-spacing: -0.5px;"),
        _cls("tracking-normal", "letter-spacing: 0;"),
        _cls("tracking-wide", "letter-spacing: 0.5px;"),
        _cls("underline", "text-decoration-line: underline;"),
        _cls("no-underline", "text-decoration-line: none;"),
        _cls("line-through", "text-decoration-line: line-through;"),
        _cls("overline", "text-decoration-line: overline;"),
        _cls("uppercase", "text-transform: uppercase;"),
        _cls("lowercase", "text-transform: lowercase;"),
        _cls("capitalize", "text-transform: capitalize;"),
        _cls("normal-case", "text-transform: none;"),
        _cls("whitespace-normal", "white-space: normal;"),
        _cls("whitespace-nowrap", "white-space: nowrap;"),
        _cls("whitespace-pre", "white-space: pre;"),
        _cls("whitespace-pre-wrap", "white-space: pre-wrap;"),
        _cls("truncate", "overflow: hidden; text-overflow: ellipsis; white-space: nowrap;"),
        _cls("line-clamp-1", "line-clamp: 1;"),
        _cls("line-clamp-2", "line-clamp: 2;"),
        _cls("line-clamp-3", "line-clamp: 3;"),
        _cls("cursor-auto", "cursor: auto;"),
        _cls("cursor-default", "cursor: default;"),
        _cls("cursor-pointer", "cursor: pointer;"),
        _cls("cursor-text", "cursor: text;"),
        _cls("cursor-not-allowed", "cursor: not-allowed;"),
        _cls("select-none", "user-select: none;"),
        _cls("select-text", "user-select: text;"),
        _cls("select-all", "user-select: all;"),
        _cls("select-auto", "user-select: auto;"),
        _cls("pointer-events-none", "pointer-events: none;"),
        _cls("pointer-events-auto", "pointer-events: auto;"),
        _cls("transition", "transition: all 150ms;"),
        _cls("transition-all", "transition: all 150ms;"),
        _cls(
            "transition-colors",
            "transition-property: background-color,border-color,color; transition-duration: 150ms;",
        ),
        _cls("transition-opacity", "transition-property: opacity; transition-duration: 150ms;"),
        _cls("transition-transform", "transition-property: transform; transition-duration: 150ms;"),
        _cls("duration-75", "transition-duration: 75ms;"),
        _cls("duration-100", "transition-duration: 100ms;"),
        _cls("duration-150", "transition-duration: 150ms;"),
        _cls("duration-200", "transition-duration: 200ms;"),
        _cls("duration-300", "transition-duration: 300ms;"),
        _cls("ease-linear", "transition-timing-function: linear;"),
        _cls("ease-in", "transition-timing-function: ease-in;"),
        _cls("ease-out", "transition-timing-function: ease-out;"),
        _cls("ease-in-out", "transition-timing-function: ease-in-out;"),
    ]
    rules.extend(_spacingUtilities())
    rules.extend(_sizingUtilities())
    rules.extend(_colorUtilities())
    # Arbitrary values reuse simple single-value templates only: the canonical
    # transform/ring rules wrap their value in a function and would mislead it.
    arbitraryRules = _arbitraryRules(arbitrary or [], rules)
    rules.extend(canonicalUtilities(_cls, _COLORS, _SPACING_PX))
    rules.extend(arbitraryRules)
    return "@layer utilities {\n" + "\n".join(rules) + "\n}\n" + KEYFRAMES


def css(arbitrary: list[str] | None = None) -> str:
    """The Tailwind subset as CSS (alias of :func:`tailwindCss`)."""
    return tailwindCss(arbitrary)


__all__ = ["css", "tailwindCss"]
