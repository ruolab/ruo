"""Small Tailwind CSS utility generator for the Ruo renderer.

Only classes Ruo can actually consume are emitted. This is not Tailwind CSS
complete. Utility names follow shadcn / Tailwind conventions where supported.
"""

from __future__ import annotations

import re
from collections.abc import Iterable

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
    "success": "var(--success)",
    "warning": "var(--warning)",
    "brand": "var(--brand)",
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


_SPECIAL = ".:/[]#%(),"


def _escapeClass(name: str) -> str:
    """Escape a class token for a CSS selector (``gap-1.5`` -> ``gap-1\\.5``)."""
    return "".join(f"\\{char}" if char in _SPECIAL else char for char in name)


def _cls(name: str, body: str) -> str:
    return f".{_escapeClass(name)} {{ {body} }}"


def _variantRule(token: str, state: str, declarations: str) -> str:
    """One state variant: ``hover:bg-primary`` -> ``.hover\\:bg-primary:hover``."""
    return f".{_escapeClass(token)}:{state} {{ {declarations} }}"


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
            _cls("max-w-min", "max-width: min-content;"),
            _cls("max-w-max", "max-width: max-content;"),
            _cls("max-w-fit", "max-width: fit-content;"),
            _cls("basis-0", "flex-basis: 0;"),
            _cls("basis-auto", "flex-basis: auto;"),
            _cls("basis-full", "flex-basis: 100%;"),
            _cls("basis-1/2", "flex-basis: 50%;"),
            _cls("basis-1/3", "flex-basis: 33.333333%;"),
            _cls("basis-2/3", "flex-basis: 66.666667%;"),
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
                _cls(f"scrollbar-thumb-{name}", f"scrollbar-thumb-color: {value};"),
                _cls(f"scrollbar-track-{name}", f"scrollbar-track-color: {value};"),
            ]
        )
        if name == "transparent":
            continue
        for alpha in (10, 20, 30, 40, 50, 60, 70, 80, 90):
            if name == "black":
                mixed = f"rgba(0, 0, 0, {alpha / 100:g})"
            elif name == "white":
                mixed = f"rgba(255, 255, 255, {alpha / 100:g})"
            else:
                mixed = f"color-mix(in srgb, {value} {alpha}%, transparent)"
            rules.append(_cls(f"bg-{name}/{alpha}", f"background-color: {mixed};"))
            if alpha == 90:
                rules.append(
                    _variantRule(
                        f"hover:bg-{name}/{alpha}",
                        "hover",
                        f"background-color: {mixed};",
                    )
                )
        for state in ("hover", "focus-visible", "disabled"):
            rules.extend(
                [
                    _variantRule(f"{state}:bg-{name}", state, f"background-color: {value};"),
                    _variantRule(f"{state}:text-{name}", state, f"color: {value};"),
                    _variantRule(f"{state}:border-{name}", state, f"border-color: {value};"),
                ]
            )
    return rules


#: Extra utilities: class name -> CSS body. Add a line here when a template
#: needs a utility that the core subset does not generate.
_EXTRA_UTILITIES: dict[str, str] = {
    "inline-flex": "display: inline-flex;",
    "inline-block": "display: inline-block;",
    "outline-none": "outline: none;",
    "top-full": "top: 100%;",
    "bottom-full": "bottom: 100%;",
    "left-full": "left: 100%;",
    "right-full": "right: 100%;",
    "z-10": "z-index: 10;",
    "z-20": "z-index: 20;",
    "z-30": "z-index: 30;",
    "z-40": "z-index: 40;",
    "z-50": "z-index: 50;",
    "border-dashed": "border-style: dashed;",
    "border-solid": "border-style: solid;",
    "object-cover": "object-fit: cover;",
    "object-contain": "object-fit: contain;",
    "rounded-t-sm": "border-top-left-radius: 6px; border-top-right-radius: 6px;",
    "rounded-t-md": "border-top-left-radius: 8px; border-top-right-radius: 8px;",
    "rounded-t-lg": "border-top-left-radius: 10px; border-top-right-radius: 10px;",
    "rounded-t-xl": "border-top-left-radius: 14px; border-top-right-radius: 14px;",
    "rounded-b-md": "border-bottom-left-radius: 8px; border-bottom-right-radius: 8px;",
    "rounded-t-none": "border-top-left-radius: 0; border-top-right-radius: 0;",
    "rounded-b-none": "border-bottom-left-radius: 0; border-bottom-right-radius: 0;",
    "rounded-l-none": "border-top-left-radius: 0; border-bottom-left-radius: 0;",
    "rounded-r-none": "border-top-right-radius: 0; border-bottom-right-radius: 0;",
    "underline-offset-4": "text-underline-offset: 4px;",
    "opacity-40": "opacity: 0.4;",
    "opacity-60": "opacity: 0.6;",
}

#: State variants that are not generated from the color tables.
_STATE_VARIANTS: tuple[str, ...] = (
    ".last\\:border-b-0:last-child { border-bottom-width: 0; }",
    ".hover\\:underline:hover { text-decoration-line: underline; }",
    ".focus-visible\\:ring-2:focus-visible { outline: 2px solid color-mix(in srgb, var(--ring) 50%, transparent); outline-offset: 2px; }",
    ".disabled\\:pointer-events-none:disabled { pointer-events: none; }",
    ".disabled\\:opacity-50:disabled { opacity: 0.5; }",
    ".placeholder\\:text-muted-foreground::placeholder { color: var(--muted-foreground); }",
)


def _extraUtilities() -> list[str]:
    """Utilities used by the ELUI registry that the core subset lacked."""
    rules = [_cls(name, body) for name, body in _EXTRA_UTILITIES.items()]
    rules.extend(_STATE_VARIANTS)
    return rules


#: Arbitrary value prefixes -> CSS properties. Pass the class tokens your app
#: uses to ``tailwindCss(extraClasses)``: ``p-[4px]`` becomes a real rule.
_ARBITRARY_PROPERTIES: dict[str, tuple[str, ...]] = {
    "p": ("padding",),
    "px": ("padding-left", "padding-right"),
    "py": ("padding-top", "padding-bottom"),
    "pt": ("padding-top",),
    "pr": ("padding-right",),
    "pb": ("padding-bottom",),
    "pl": ("padding-left",),
    "m": ("margin",),
    "mx": ("margin-left", "margin-right"),
    "my": ("margin-top", "margin-bottom"),
    "mt": ("margin-top",),
    "mr": ("margin-right",),
    "mb": ("margin-bottom",),
    "ml": ("margin-left",),
    "gap": ("gap",),
    "w": ("width",),
    "h": ("height",),
    "size": ("width", "height"),
    "min-w": ("min-width",),
    "min-h": ("min-height",),
    "max-w": ("max-width",),
    "max-h": ("max-height",),
    "rounded": ("border-radius",),
    "opacity": ("opacity",),
    "z": ("z-index",),
    "top": ("top",),
    "right": ("right",),
    "bottom": ("bottom",),
    "left": ("left",),
    "leading": ("line-height",),
    "tracking": ("letter-spacing",),
    "duration": ("transition-duration",),
}


def _looksColor(value: str) -> bool:
    return value.startswith(("#", "rgb", "hsl", "oklch", "var(", "color("))


def _arbitraryRule(token: str, declarations: dict[str, str]) -> str:
    body = " ".join(f"{name}: {value};" for name, value in declarations.items())
    return f".{_escapeClass(token)} {{ {body} }}"


def _arbitraryRules(classes: Iterable[str]) -> list[str]:
    """Rules for arbitrary values such as ``text-[10px]`` or ``ring-[3px]``."""
    rules: list[str] = []
    for token in classes:
        match = re.fullmatch(r"([a-z-]+)-\[([^\]]+)\]", token)
        if match is None:
            continue
        prefix, value = match.groups()
        if prefix == "text":
            prop = "color" if _looksColor(value) else "font-size"
            rules.append(_arbitraryRule(token, {prop: value}))
        elif prefix in ("bg", "border", "fill", "stroke"):
            prop = {"bg": "background-color", "border": "border-color"}.get(prefix, prefix)
            rules.append(_arbitraryRule(token, {prop: value}))
        elif prefix == "ring":
            rules.append(_arbitraryRule(token, {"outline-width": value, "outline-style": "solid"}))
        elif prefix in _ARBITRARY_PROPERTIES:
            rules.append(
                _arbitraryRule(token, {prop: value for prop in _ARBITRARY_PROPERTIES[prefix]})
            )
    return rules


def tailwindCss(extraClasses: Iterable[str] = ()) -> str:
    """Return a renderer-compatible Tailwind utility subset as CSS.

    *extraClasses* is the list of arbitrary-value tokens used by the app
    (``tailwindCss(["text-[10px]"])``), since they cannot be enumerated.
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
        _cls("rounded-sm", "border-radius: 6px;"),
        _cls("rounded-md", "border-radius: 8px;"),
        _cls("rounded-lg", "border-radius: 10px;"),
        _cls("rounded-xl", "border-radius: 14px;"),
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
        _cls("break-normal", "overflow-wrap: normal; word-break: normal;"),
        _cls("break-words", "overflow-wrap: break-word;"),
        _cls("break-all", "word-break: break-all;"),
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
    rules.extend(_extraUtilities())
    rules.extend(_arbitraryRules(extraClasses))
    return "@layer utilities {\n" + "\n".join(rules) + "\n}\n"
