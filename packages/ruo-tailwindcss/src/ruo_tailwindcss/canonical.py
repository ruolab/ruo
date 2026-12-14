"""Canonical Tailwind v4 utilities the base subset lacked.

Values follow Tailwind v4. Transforms use the individual ``translate``,
``rotate`` and ``scale`` properties, with ``--tw-translate-*`` variables, so
``translate-x-*``, ``translate-y-*``, ``rotate-*`` and ``scale-*`` compose.
"""

from __future__ import annotations

from collections.abc import Callable, Mapping

Rule = Callable[[str, str], str]

#: Opacity steps generated for ``bg-*`` (wide) and ``text-*``/``border-*``.
_BG_ALPHAS = (5, 10, 20, 25, 30, 40, 50, 60, 70, 75, 80, 90, 95)
_FG_ALPHAS = (50, 60, 70, 80, 90)
_RADII = {"none": "0", "sm": "4px", "md": "6px", "lg": "8px", "xl": "12px"}
_SIDES = {
    "t": ("top-left", "top-right"),
    "b": ("bottom-left", "bottom-right"),
    "l": ("top-left", "bottom-left"),
    "r": ("top-right", "bottom-right"),
}

KEYFRAMES = """@keyframes spin { to { transform: rotate(360deg); } }
@keyframes ping { 75%, 100% { transform: scale(2); opacity: 0; } }
@keyframes pulse { 50% { opacity: 0.5; } }
@keyframes bounce { 0%, 100% { transform: translateY(-25%); } 50% { transform: none; } }
"""


def _alpha(value: str, alpha: int) -> str:
    return f"color-mix(in oklab, {value} {alpha}%, transparent)"


def _layout(cls: Rule) -> list[str]:
    rules = [cls(name, f"display: {name};") for name in ("inline", "inline-block")]
    rules += [
        cls("inline-flex", "display: inline-flex;"),
        cls("inline-grid", "display: inline-grid;"),
    ]
    rules += [cls(f"z-{n}", f"z-index: {n};") for n in (0, 10, 20, 30, 40, 50)]
    rules.append(cls("z-auto", "z-index: auto;"))
    rules += [cls(f"{side}-full", f"{side}: 100%;") for side in ("top", "right", "bottom", "left")]
    basis = {
        "0": "0",
        "auto": "auto",
        "full": "100%",
        "1/2": "50%",
        "1/3": "33.333333%",
        "2/3": "66.666667%",
    }
    rules += [cls(f"basis-{name}", f"flex-basis: {value};") for name, value in basis.items()]
    rules += [cls(f"max-w-{k}", f"max-width: {k}-content;") for k in ("min", "max", "fit")]
    rules += [
        cls(f"grid-cols-{n}", f"grid-template-columns: repeat({n}, minmax(0, 1fr));")
        for n in range(1, 13)
    ]
    rules += [cls(f"col-span-{n}", f"grid-column: span {n} / span {n};") for n in range(1, 13)]
    rules.append(cls("col-span-full", "grid-column: 1 / -1;"))
    rules += [cls(f"row-span-{n}", f"grid-row: span {n} / span {n};") for n in range(1, 7)]
    rules += [cls(f"col-start-{n}", f"grid-column: {n};") for n in range(1, 13)]
    rules += [cls(f"row-start-{n}", f"grid-row: {n};") for n in range(1, 7)]
    rules += [cls("justify-self-center", "justify-self: center;")]
    rules += [cls("place-items-center", "place-items: center;")]
    return rules


def _borders(cls: Rule) -> list[str]:
    rules = [cls(f"border-{s}", f"border-style: {s};") for s in ("solid", "dashed", "dotted")]
    rules += [
        cls("border-double", "border-style: double;"),
        cls("border-none", "border-style: none;"),
    ]
    for side, corners in _SIDES.items():
        for name, radius in _RADII.items():
            body = " ".join(f"border-{corner}-radius: {radius};" for corner in corners)
            rules.append(cls(f"rounded-{side}-{name}", body))
    for width in (0, 1, 2, 4, 8):
        rules.append(
            cls(f"ring-{width}", f"box-shadow: 0 0 0 {width}px var(--ring, currentColor);")
        )
    rules.append(cls("ring", "box-shadow: 0 0 0 1px var(--ring, currentColor);"))
    rules.append(cls("outline-none", "outline-style: none;"))
    rules.append(cls("outline-hidden", "outline: 2px solid transparent; outline-offset: 2px;"))
    return rules


def _effects(cls: Rule) -> list[str]:
    rules = [cls(f"opacity-{n}", f"opacity: {n / 100:g};") for n in range(5, 100, 5)]
    rules += [cls(f"object-{fit}", f"object-fit: {fit};") for fit in ("cover", "contain", "fill")]
    rules += [cls(f"underline-offset-{n}", f"text-underline-offset: {n}px;") for n in (1, 2, 4, 8)]
    rules += [
        cls("break-normal", "overflow-wrap: normal; word-break: normal;"),
        cls("break-words", "overflow-wrap: break-word;"),
        cls("break-all", "word-break: break-all;"),
        cls("italic", "font-style: italic;"),
        cls("not-italic", "font-style: normal;"),
        cls("text-balance", "text-wrap: balance;"),
        cls("text-pretty", "text-wrap: pretty;"),
        cls(
            "sr-only",
            "position: absolute; width: 1px; height: 1px; padding: 0; margin: -1px;"
            " overflow: hidden; white-space: nowrap; border-width: 0;",
        ),
        cls("animate-spin", "animation: spin 1s linear infinite;"),
        cls("animate-ping", "animation: ping 1s cubic-bezier(0, 0, 0.2, 1) infinite;"),
        cls("animate-pulse", "animation: pulse 2s cubic-bezier(0.4, 0, 0.6, 1) infinite;"),
        cls("animate-bounce", "animation: bounce 1s infinite;"),
        cls("animate-none", "animation: none;"),
    ]
    for name, px in (("xs", 4), ("sm", 8), ("md", 12), ("lg", 16)):
        rules.append(cls(f"blur-{name}", f"filter: blur({px}px);"))
        rules.append(cls(f"backdrop-blur-{name}", f"backdrop-filter: blur({px}px);"))
    return rules


def _transforms(cls: Rule, spacing: Mapping[str, float]) -> list[str]:
    rules: list[str] = []
    offsets = {name: f"{px:g}px" for name, px in spacing.items()}
    offsets.update({"1/2": "50%", "full": "100%"})
    pair = {
        "x": "var(--tw-translate-x) var(--tw-translate-y, 0)",
        "y": "var(--tw-translate-x, 0) var(--tw-translate-y)",
    }
    for name, value in offsets.items():
        for axis in ("x", "y"):
            for sign, prefix in (("", ""), ("-", "-")):
                rules.append(
                    cls(
                        f"{prefix}translate-{axis}-{name}",
                        f"--tw-translate-{axis}: {sign}{value}; translate: {pair[axis]};",
                    )
                )
    for n in (0, 50, 75, 90, 95, 100, 105, 110, 125, 150):
        rules.append(cls(f"scale-{n}", f"scale: {n / 100:g};"))
    for n in (0, 1, 2, 3, 6, 12, 45, 90, 180):
        rules.append(cls(f"rotate-{n}", f"rotate: {n}deg;"))
        rules.append(cls(f"-rotate-{n}", f"rotate: -{n}deg;"))
    return rules


def _children(spacing: Mapping[str, float]) -> list[str]:
    rules: list[str] = []
    for name, px in spacing.items():
        escaped = name.replace(".", "\\.")
        child = ":not(:last-child)"
        rules.append(f".space-y-{escaped} > {child} {{ margin-bottom: {px:g}px; }}")
        rules.append(f".space-x-{escaped} > {child} {{ margin-right: {px:g}px; }}")
    rules.append(".divide-y > :not(:last-child) { border-bottom-width: 1px; }")
    rules.append(".divide-x > :not(:last-child) { border-right-width: 1px; }")
    return rules


def _alphaColors(cls: Rule, colors: Mapping[str, str]) -> list[str]:
    rules: list[str] = []
    for name, value in colors.items():
        if name == "transparent":
            continue
        for alpha in _BG_ALPHAS:
            rules.append(cls(f"bg-{name}/{alpha}", f"background-color: {_alpha(value, alpha)};"))
        for alpha in _FG_ALPHAS:
            rules.append(cls(f"text-{name}/{alpha}", f"color: {_alpha(value, alpha)};"))
            rules.append(cls(f"border-{name}/{alpha}", f"border-color: {_alpha(value, alpha)};"))
    return rules


def canonicalUtilities(
    cls: Rule, colors: Mapping[str, str], spacing: Mapping[str, float]
) -> list[str]:
    """Rules for the canonical utilities, in cascade order."""
    return [
        *_layout(cls),
        *_borders(cls),
        *_effects(cls),
        *_transforms(cls, spacing),
        *_children(spacing),
        *_alphaColors(cls, colors),
    ]
