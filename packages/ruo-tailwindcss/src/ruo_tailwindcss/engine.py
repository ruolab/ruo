"""Tailwind utilities resolved to Ruo styles.

``tw("p-4 flex")`` merges utilities into a :class:`ruo.style.Style`,
``tailwindSheet(...)`` builds a :class:`ruo.style.StyleSheet` usable through
``className`` (variants become real CSS rules with pseudo classes and media
queries), and :class:`TailwindConfig` reads ``@theme`` / ``@utility`` /
``@custom-variant`` blocks from CSS.
"""

from __future__ import annotations

import dataclasses
import re
from dataclasses import dataclass, field
from typing import Any, Literal

from ruo.css import styleFromMapping, stylesheetFromCss
from ruo.style import Style, StyleSheet, mergeStyles
from ruo_tailwindcss.palette import COLORS, OKLCH_COLORS

__all__ = [
    "COLORS",
    "OKLCH_COLORS",
    "TailwindConfig",
    "TailwindEnvironment",
    "expandApply",
    "tailwindSheet",
    "tw",
    "utilityStyle",
]

_SCREENS: dict[str, int] = {"sm": 640, "md": 768, "lg": 1024, "xl": 1280, "2xl": 1536}
_SPACING: dict[str, int] = {str(n): n * 4 for n in range(0, 97)}
_SPACING.update({"0.5": 2, "1.5": 6, "2.5": 10, "3.5": 14, "px": 1})
_FRACTIONS: dict[str, str] = {
    "1/2": "50%",
    "1/3": "33.333333%",
    "2/3": "66.666667%",
    "1/4": "25%",
    "3/4": "75%",
    "1/5": "20%",
    "2/5": "40%",
    "3/5": "60%",
    "4/5": "80%",
    "1/6": "16.666667%",
    "5/6": "83.333333%",
    "full": "100%",
    "auto": "auto",
}
_FONT_SIZES: dict[str, int] = {
    "xs": 12,
    "sm": 14,
    "base": 16,
    "lg": 18,
    "xl": 20,
    "2xl": 24,
    "3xl": 30,
    "4xl": 36,
    "5xl": 48,
    "6xl": 60,
    "7xl": 72,
    "8xl": 96,
    "9xl": 128,
}
_FONT_WEIGHTS: dict[str, int] = {
    "thin": 100,
    "extralight": 200,
    "light": 300,
    "normal": 400,
    "medium": 500,
    "semibold": 600,
    "bold": 700,
    "extrabold": 800,
    "black": 900,
}
_FONT_FAMILIES: dict[str, str] = {
    "sans": "ui-sans-serif, system-ui, sans-serif",
    "serif": "ui-serif, Georgia, serif",
    "mono": "ui-monospace, SFMono-Regular, monospace",
}
_LINE_HEIGHTS: dict[str, float] = {
    "none": 1.0,
    "tight": 1.25,
    "snug": 1.375,
    "normal": 1.5,
    "relaxed": 1.625,
    "loose": 2.0,
}
_RADII: dict[str, int] = {
    "none": 0,
    "sm": 2,
    "": 4,
    "DEFAULT": 4,
    "md": 6,
    "lg": 8,
    "xl": 12,
    "2xl": 16,
    "3xl": 24,
    "full": 9999,
}

_DISPLAY: dict[str, str] = {
    "block": "block",
    "inline-block": "inline-block",
    "inline": "inline",
    "flex": "flex",
    "inline-flex": "inline-flex",
    "grid": "grid",
    "inline-grid": "inline-grid",
    "hidden": "none",
    "contents": "contents",
}
_POSITIONS: dict[str, str] = {
    "static": "static",
    "fixed": "fixed",
    "absolute": "absolute",
    "relative": "relative",
    "sticky": "sticky",
}
_ALIGN_ITEMS: dict[str, str] = {
    "start": "flex-start",
    "end": "flex-end",
    "center": "center",
    "baseline": "baseline",
    "stretch": "stretch",
}
_JUSTIFY: dict[str, str] = {
    "start": "flex-start",
    "end": "flex-end",
    "center": "center",
    "between": "space-between",
    "around": "space-around",
    "evenly": "space-evenly",
}

_VARIANT_ALIASES: dict[str, str] = {
    "hover": "hover",
    "focus": "focus",
    "active": "active",
    "disabled": "disabled",
    "checked": "checked",
    "dark": "dark",
    "group-hover": "group-hover",
    "peer-checked": "peer-checked",
}


@dataclass(frozen=True)
class TailwindEnvironment:
    """What the page looks like, for variants.

    Responsive and state variants only apply when an environment says they
    do; ``tw(classes)`` without one ignores them.
    """

    width: int = 1024
    height: int = 768
    dark: bool = False
    hover: bool = False
    focus: bool = False
    active: bool = False
    disabled: bool = False
    checked: bool = False
    groupHover: bool = False
    peerChecked: bool = False
    has: frozenset[str] = frozenset()
    aria: frozenset[str] = frozenset()
    data: frozenset[str] = frozenset()
    supports: frozenset[str] = frozenset()
    containerWidth: int | None = None
    colorFormat: Literal["hex", "oklch"] = "hex"

    def __post_init__(self) -> None:
        if self.colorFormat not in ("hex", "oklch"):
            raise ValueError(f"unknown color format: {self.colorFormat!r} (use 'hex' or 'oklch')")


# -- values -----------------------------------------------------------------


def _length(value: str) -> Any:
    """A spacing key as a Ruo length: px number, arbitrary string, or None."""
    if value.startswith("[") and value.endswith("]"):
        return value[1:-1]
    return _SPACING.get(value)


def _color(name: str, environment: TailwindEnvironment | None) -> str | None:
    if name.startswith("[") and name.endswith("]"):
        return name[1:-1]
    if environment is not None and environment.colorFormat == "oklch":
        return OKLCH_COLORS.get(name) or COLORS.get(name)
    return COLORS.get(name)


def _style(**values: Any) -> Style:
    return Style(**values)


def _isColor(name: str) -> bool:
    return name in COLORS or (name.startswith("[") and name.endswith("]"))


# -- single utilities ---------------------------------------------------------


def _spacingUtility(name: str) -> Style | None:
    match = re.fullmatch(
        r"(?P<negative>-)?(?P<prefix>p[xytrbl]?|m[xytrbl]?|gap(?:-[xy])?|space-[xy]|"
        r"top|right|bottom|left|inset(?:-[xy])?|start|end)-(?P<value>.+)",
        name,
    )
    if match is None:
        return None
    length = _length(match.group("value"))
    if length is None:
        return None
    if match.group("negative"):
        if not isinstance(length, (int, float)):
            return None
        length = -length
    prefix = match.group("prefix")
    if prefix.startswith("p"):
        if prefix == "p":
            return _style(padding=length)
        return _style(**{f"padding{_SIDES[prefix[1:]]}": length})
    if prefix.startswith("m"):
        if prefix == "m":
            return _style(margin=length)
        return _style(**{f"margin{_SIDES[prefix[1:]]}": length})
    if prefix == "gap":
        return _style(gap=length)
    if prefix == "gap-x":
        return _style(columnGap=length)
    if prefix == "gap-y":
        return _style(rowGap=length)
    if prefix == "space-x":
        return _style(columnGap=length)
    if prefix == "space-y":
        return _style(rowGap=length)
    if prefix.startswith("inset"):
        if prefix == "inset":
            return _style(inset=length)
        if prefix == "inset-x":
            return _style(left=length, right=length)
        return _style(top=length, bottom=length)
    field = {
        "top": "top",
        "right": "right",
        "bottom": "bottom",
        "left": "left",
        "start": "left",
        "end": "right",
    }[prefix]
    return _style(**{field: length})


_SIDES: dict[str, str] = {
    "x": "Horizontal",
    "y": "Vertical",
    "t": "Top",
    "r": "Right",
    "b": "Bottom",
    "l": "Left",
}


def _sizingUtility(name: str) -> Style | None:
    match = re.fullmatch(r"(?P<prefix>size|w|h|min-w|min-h|max-w|max-h|basis)-(?P<value>.+)", name)
    if match is None:
        return None
    value = match.group("value")
    length: Any = _FRACTIONS.get(value) or _length(value)
    if length is None:
        return None
    field = {
        "size": None,
        "w": "width",
        "h": "height",
        "min-w": "minWidth",
        "min-h": "minHeight",
        "max-w": "maxWidth",
        "max-h": "maxHeight",
        "basis": "flexBasis",
    }[match.group("prefix")]
    if field is None:
        return _style(width=length, height=length)
    return _style(**{field: length})


def _colorUtility(name: str, environment: TailwindEnvironment | None) -> Style | None:
    match = re.fullmatch(r"(bg|text|border(?:-[trblxy])?|divide|outline|from|via|to)-(.+)", name)
    if match is None:
        return None
    prefix, value = match.group(1), match.group(2)
    color = _color(value, environment)
    if color is None:
        return None
    if prefix == "bg":
        return _style(backgroundColor=color)
    if prefix == "text":
        return _style(color=color)
    if prefix == "outline":
        return _style(outlineColor=color)
    if prefix == "divide":
        return _style(borderColor=color)
    if prefix.startswith("border-"):
        side = prefix[len("border-") :]
        if side in ("", None):
            return _style(borderColor=color)
        return _style(**{f"border{_SIDES.get(side, '')}Color": color})
    if prefix == "border":
        return _style(borderColor=color)
    return _style(backgroundImage=f"__tw_{prefix}__:{color}")


def _exactUtility(name: str) -> Style | None:
    if name in _DISPLAY:
        return _style(display=_DISPLAY[name])
    if name in _POSITIONS:
        return _style(position=_POSITIONS[name])
    match = re.fullmatch(r"flex-(row|col|row-reverse|col-reverse|wrap|wrap-reverse|nowrap)", name)
    if match:
        value = match.group(1)
        if value.startswith(("row", "col")):
            direction = {
                "row": "row",
                "col": "column",
                "row-reverse": "row-reverse",
                "col-reverse": "column-reverse",
            }[value]
            return _style(flexDirection=direction)
        return _style(
            flexWrap={"wrap": "wrap", "wrap-reverse": "wrap-reverse", "nowrap": "nowrap"}[value]
        )
    match = re.fullmatch(r"items-(.+)", name)
    if match and match.group(1) in _ALIGN_ITEMS:
        return _style(alignItems=_ALIGN_ITEMS[match.group(1)])
    match = re.fullmatch(r"justify-(.+)", name)
    if match and match.group(1) in _JUSTIFY:
        return _style(justifyContent=_JUSTIFY[match.group(1)])
    match = re.fullmatch(r"place-items-(.+)", name)
    if match:
        return _style(
            placeItems={"center": "center", "start": "start", "end": "end"}.get(match.group(1))
        )
    match = re.fullmatch(r"justify-self-(.+)", name)
    if match:
        return _style(
            justifySelf={"start": "start", "end": "end", "center": "center"}.get(match.group(1))
        )
    match = re.fullmatch(r"flex-(1|auto|initial|none)", name)
    if match:
        value = match.group(1)
        if value == "1":
            return _style(flexGrow=1)
        return _style(
            flexGrow=0 if value in ("initial", "none") else 1,
            flexShrink=1 if value != "none" else 0,
        )
    if name == "flex-1":
        return _style(flexGrow=1)
    if name == "grow":
        return _style(flexGrow=1)
    if name == "shrink-0":
        return _style(flexShrink=0)
    if name == "container":
        return _style(containerType="inline-size")
    if name == "@container-normal":
        return _style(containerType="normal")
    match = re.fullmatch(r"grid-(cols|rows)-(.+)", name)
    if match:
        axis, value = match.group(1), match.group(2)
        field = "gridTemplateColumns" if axis == "cols" else "gridTemplateRows"
        if value.startswith("[") and value.endswith("]"):
            return _style(**{field: value[1:-1].replace("_", " ")})
        if value.isdigit():
            return _style(**{field: f"repeat({value}, minmax(0, 1fr))"})
        return None
    match = re.fullmatch(r"rounded(?:-([trbl]{1,2}))?(?:-(.+))?", name)
    if match:
        corners, size = match.group(1), match.group(2)
        raw: Any = _RADII.get(size or "DEFAULT")
        if raw is None and size and size.startswith("[") and size.endswith("]"):
            raw = size[1:-1]
        if raw is None:
            return None
        if corners is None:
            return _style(borderRadius=raw)
        fields = {
            "t": ("borderTopLeftRadius", "borderTopRightRadius"),
            "r": ("borderTopRightRadius", "borderBottomRightRadius"),
            "b": ("borderBottomRightRadius", "borderBottomLeftRadius"),
            "l": ("borderTopLeftRadius", "borderBottomLeftRadius"),
            "tl": ("borderTopLeftRadius",),
            "tr": ("borderTopRightRadius",),
            "br": ("borderBottomRightRadius",),
            "bl": ("borderBottomLeftRadius",),
        }[corners]
        return _style(**dict.fromkeys(fields, raw))
    match = re.fullmatch(r"(border|border-[trblxy])(?:-(\d+|\[.+\]))?", name)
    if match:
        side, width = match.group(1), match.group(2)
        resolved: Any = 1
        if width is not None:
            inner = width[1:-1] if width.startswith("[") else width
            if not width.isdigit() and not re.fullmatch(r"-?\d+(?:\.\d+)?(?:px|rem|em|%)", inner):
                # An arbitrary value that is not a length is a color.
                return None
            resolved = int(width) if width.isdigit() else _lengthLiteral(inner)
        if side == "border":
            return _style(borderWidth=resolved)
        if side == "border-x":
            return _style(borderLeftWidth=f"{resolved}px", borderRightWidth=f"{resolved}px")
        if side == "border-y":
            return _style(borderTopWidth=f"{resolved}px", borderBottomWidth=f"{resolved}px")
        return _style(**{f"border{_SIDES[side[-1]]}Width": f"{resolved}px"})
    match = re.fullmatch(r"outline-(\d+|\[.+\])", name)
    if match:
        value = match.group(1)
        return _style(outlineWidth=int(value) if value.isdigit() else value[1:-1])
    match = re.fullmatch(r"outline-offset-(\d+)", name)
    if match:
        return _style(outlineOffset=int(match.group(1)) * 4)
    match = re.fullmatch(r"text-(.+)", name)
    if match:
        value = match.group(1)
        if value in _FONT_SIZES:
            return _style(fontSize=_FONT_SIZES[value])
        if value.startswith("[") and value.endswith("]"):
            inner = value[1:-1]
            if inner.endswith(("px", "%", "rem", "em")):
                return _style(fontSize=_lengthLiteral(inner))
        if value == "balance":
            return _style(textWrap="balance")
        if value == "pretty":
            return _style(textWrap="pretty")
        return None
    match = re.fullmatch(r"font-(.+)", name)
    if match:
        value = match.group(1)
        if value in _FONT_WEIGHTS:
            return _style(fontWeight=_FONT_WEIGHTS[value])
        if value in _FONT_FAMILIES:
            return _style(fontFamily=_FONT_FAMILIES[value])
        return None
    match = re.fullmatch(r"leading-(.+)", name)
    if match:
        value = match.group(1)
        if value in _LINE_HEIGHTS:
            return _style(lineHeight=_LINE_HEIGHTS[value])
        length = _length(value)
        return _style(lineHeight=length) if length is not None else None
    match = re.fullmatch(r"divide-([xy])-(\d+)", name)
    if match:
        axis, width = match.group(1), match.group(2)
        if axis == "x":
            return _style(borderLeftWidth=f"{width}px")
        return _style(borderTopWidth=f"{width}px")
    match = re.fullmatch(r"(-)?rotate-(.+)", name)
    if match:
        negative, amount = match.group(1), match.group(2)
        if amount.isdigit():
            angle = int(amount) * (-1 if negative else 1)
            return _style(transform=f"rotate({angle}deg)")
        return None
    match = re.fullmatch(r"scale-(\d+)", name)
    if match:
        return _style(transform=f"scale({int(match.group(1)) / 100})")
    match = re.fullmatch(r"(-)?translate-([xy])-(.+)", name)
    if match:
        negative, axis, value = match.group(1), match.group(2), match.group(3)
        length = _length(value)
        if length is None:
            return None
        amount = -length if negative and isinstance(length, (int, float)) else length
        fn = "translateX" if axis == "x" else "translateY"
        unit = f"{amount}px" if isinstance(amount, (int, float)) else amount
        return _style(transform=f"{fn}({unit})")
    match = re.fullmatch(r"origin-(.+)", name)
    if match:
        origin = {
            "top-left": "0% 0%",
            "top": "50% 0%",
            "top-right": "100% 0%",
            "left": "0% 50%",
            "center": "50% 50%",
            "right": "100% 50%",
            "bottom-left": "0% 100%",
            "bottom": "50% 100%",
            "bottom-right": "100% 100%",
        }.get(match.group(1))
        return _style(transformOrigin=origin) if origin is not None else None
    match = re.fullmatch(r"duration-(\d+)", name)
    if match:
        return _style(transitionDuration=int(match.group(1)))
    match = re.fullmatch(r"delay-(\d+)", name)
    if match:
        return _style(transitionDelay=int(match.group(1)))
    match = re.fullmatch(r"ease-(.+)", name)
    if match:
        value = match.group(1)
        if value in ("linear", "in", "out", "in-out"):
            return _style(
                transitionTimingFunction=f"ease-{value}" if value != "linear" else "linear"
            )
        return None
    match = re.fullmatch(r"bg-(?:linear|radial|conic)-to-([trbl]{1,2})", name)
    if match:
        return _style(backgroundImage=f"__tw_direction__:{_direction(match.group(1))}")
    match = re.fullmatch(r"bg-gradient-to-([trbl]{1,2})", name)
    if match:
        return _style(backgroundImage=f"__tw_direction__:{_direction(match.group(1))}")
    match = re.fullmatch(r"opacity-(\d+)", name)
    if match:
        return _style(opacity=int(match.group(1)) / 100)
    match = re.fullmatch(r"z-(\d+)", name)
    if match:
        return _style(zIndex=int(match.group(1)))
    match = re.fullmatch(r"overflow-(.+)", name)
    if match:
        value = match.group(1)
        if value in ("hidden", "auto", "scroll", "visible", "clip"):
            return _style(overflow=value)
        return None
    match = re.fullmatch(r"cursor-(.+)", name)
    if match:
        return _style(
            cursor=match.group(1).replace("-", "_")
            if match.group(1) == "not-allowed"
            else match.group(1)
        )
    match = re.fullmatch(r"float-(left|right|none)", name)
    if match:
        return _style(float=match.group(1))
    return None


def _lengthLiteral(value: str) -> Any:
    """A CSS length as Ruo expects it: plain px numbers when possible."""
    match = re.fullmatch(r"(-?\d+(?:\.\d+)?)px", value)
    if match is None:
        return value
    number = float(match.group(1))
    return int(number) if number.is_integer() else number


def _direction(value: str) -> str:
    return {
        "t": "to top",
        "r": "to right",
        "b": "to bottom",
        "l": "to left",
        "tr": "to top right",
        "tl": "to top left",
        "br": "to bottom right",
        "bl": "to bottom left",
    }[value]


def utilityStyle(name: str, environment: TailwindEnvironment | None = None) -> Style | None:
    """The style of one utility (no variants), or ``None`` when unknown."""
    name = name.strip()
    if name.endswith("!"):
        name = name[:-1]
    elif name.startswith("!"):
        name = name[1:]
    for resolver in (_lengthUtility, _spacingUtility, _sizingUtility, _exactUtility):
        style = resolver(name)
        if style is not None:
            return style
    return _colorUtility(name, environment)


def _lengthUtility(name: str) -> Style | None:
    return None


# -- variants ----------------------------------------------------------------


def _splitVariants(name: str) -> tuple[list[str], str]:
    """Split "md:hover:p-4" into (["md", "hover"], "p-4"), brackets aware."""
    parts: list[str] = []
    depth = 0
    current = ""
    for char in name:
        if char == "[":
            depth += 1
        elif char == "]":
            depth = max(depth - 1, 0)
        if char == ":" and depth == 0:
            parts.append(current)
            current = ""
            continue
        current += char
    parts.append(current)
    return parts[:-1], parts[-1]


def _variantMatches(variant: str, environment: TailwindEnvironment) -> bool:
    if variant in _SCREENS:
        return environment.width >= _SCREENS[variant]
    if variant.startswith("max-") and variant[4:] in _SCREENS:
        return environment.width < _SCREENS[variant[4:]]
    if variant == "dark":
        return environment.dark
    if variant == "hover":
        return environment.hover
    if variant == "focus":
        return environment.focus
    if variant == "active":
        return environment.active
    if variant == "disabled":
        return environment.disabled
    if variant == "checked":
        return environment.checked
    if variant == "group-hover":
        return environment.groupHover
    if variant == "peer-checked":
        return environment.peerChecked
    if variant.startswith("not-"):
        return not _variantMatches(variant[4:], environment)
    if variant.startswith("has-"):
        return variant[4:] in environment.has
    if variant.startswith("aria-"):
        return variant[5:] in environment.aria
    if variant.startswith("data-"):
        return variant[5:] in environment.data
    if variant.startswith("supports-"):
        return variant[9:] in environment.supports
    if variant.startswith("@"):
        container = environment.containerWidth
        if container is None:
            return False
        if variant == "@container-normal":
            return True
        if variant.startswith("@max-"):
            screen = _SCREENS.get(variant[5:])
            return screen is not None and container < screen
        screen = _SCREENS.get(variant[1:])
        return screen is not None and container >= screen
    match = re.fullmatch(r"\[&:(\w+)\]", variant)
    if match:
        return _variantMatches(match.group(1), environment)
    match = re.fullmatch(r"\[@media\(([^)]+)\)\]", variant)
    if match:
        condition = match.group(1)
        minWidth = re.search(r"min-width:\s*(\d+)px", condition)
        maxWidth = re.search(r"max-width:\s*(\d+)px", condition)
        if minWidth and environment.width < int(minWidth.group(1)):
            return False
        if maxWidth and environment.width > int(maxWidth.group(1)):
            return False
        return minWidth is not None or maxWidth is not None
    return False


# -- tw ----------------------------------------------------------------------


def tw(classes: str, environment: TailwindEnvironment | None = None) -> Style:
    """Merge the listed utilities into one style.

    Variants only apply when *environment* says so; without it they are
    ignored. Transforms and gradients compose across classes.
    """
    merged = Style()
    transformParts: list[str] = []
    gradient: dict[str, str] = {}
    for name in classes.split():
        variants, base = _splitVariants(name)
        if variants and environment is None:
            continue
        if environment is not None and not all(
            _variantMatches(variant, environment) for variant in variants
        ):
            continue
        style = utilityStyle(base, environment)
        if style is None:
            continue
        values = {key: value for key, value in vars(style).items() if value is not None}
        if "transform" in values:
            transformParts.append(str(values.pop("transform")))
        image = values.get("backgroundImage")
        if isinstance(image, str) and image.startswith("__tw_"):
            marker, _, markerValue = image[len("__tw_") :].partition("__:")
            gradient[marker] = markerValue
            values.pop("backgroundImage")
        merged = mergeStyles(merged, Style(**values))
    if transformParts:
        merged = mergeStyles(merged, Style(transform=" ".join(transformParts)))
    direction = gradient.get("direction")
    stops = [gradient[key] for key in ("from", "via", "to") if key in gradient]
    if direction and len(stops) >= 2:
        merged = mergeStyles(
            merged, Style(backgroundImage=f"linear-gradient({direction}, {', '.join(stops)})")
        )
    return merged


# -- sheet -------------------------------------------------------------------


def _escape(name: str) -> str:
    output: list[str] = []
    for index, char in enumerate(name):
        if char.isalnum() or char in ("-", "_"):
            if index == 0 and char.isdigit():
                output.append(f"\\3{char} ")
            else:
                output.append(char)
        else:
            output.append("\\" + char)
    return "".join(output)


def _selectorAndMedia(variants: list[str], name: str) -> tuple[str, str]:
    """(selector, media condition) for a class with the given variants."""
    selector = f".{_escape(name)}"
    media: list[str] = []
    for variant in variants:
        if variant in _SCREENS:
            media.append(f"(min-width: {_SCREENS[variant]}px)")
        elif variant.startswith("max-") and variant[4:] in _SCREENS:
            media.append(f"(max-width: {_SCREENS[variant[4:]] - 1}px)")
        elif variant == "dark":
            media.append("(prefers-color-scheme: dark)")
        elif variant == "group-hover":
            selector = f".group:hover {selector}"
        elif variant == "peer-checked":
            selector = f".peer:checked ~ {selector}"
        elif variant.startswith("has-"):
            selector = f"{selector}:has(.{_escape(variant[4:])})"
        elif variant.startswith("aria-"):
            selector = f'{selector}[aria-{variant[5:]}="true"]'
        elif variant.startswith("data-"):
            selector = f"{selector}[data-{variant[5:]}]"
        elif variant == "not-hover":
            selector = f"{selector}:not(:hover)"
        elif variant in ("hover", "focus", "active", "disabled", "checked"):
            selector = f"{selector}:{variant}"
    return selector, " and ".join(media)


def _cssText(style: Style) -> str:
    """A Style as CSS declarations (shorthands expanded to their longhands)."""
    declarations: list[str] = []
    shorthand = {
        "padding": ("paddingTop", "paddingRight", "paddingBottom", "paddingLeft"),
        "margin": ("marginTop", "marginRight", "marginBottom", "marginLeft"),
        "borderWidth": (
            "borderTopWidth",
            "borderRightWidth",
            "borderBottomWidth",
            "borderLeftWidth",
        ),
        "borderRadius": (
            "borderTopLeftRadius",
            "borderTopRightRadius",
            "borderBottomRightRadius",
            "borderBottomLeftRadius",
        ),
    }
    for name, value in vars(style).items():
        if value is None:
            continue
        prop = "".join("-" + char.lower() if char.isupper() else char for char in name)
        rendered = (
            f"{value}px"
            if isinstance(value, (int, float)) and not isinstance(value, bool)
            else str(value)
        )
        if name in shorthand:
            for longhand in shorthand[name]:
                longProp = "".join(
                    "-" + char.lower() if char.isupper() else char for char in longhand
                )
                declarations.append(f"{longProp}: {rendered};")
            continue
        declarations.append(f"{prop}: {rendered};")
    return " ".join(declarations)


def tailwindSheet(*classes: str, colorFormat: Literal["hex", "oklch"] = "hex") -> StyleSheet:
    """A stylesheet for the given classes, variants included.

    Base classes go into ``classes``; variant classes become real CSS rules
    (pseudo classes, media queries), so Ruo's own resolver decides when they
    apply.
    """
    environment = TailwindEnvironment(colorFormat=colorFormat)
    base: dict[str, Style] = {}
    rules: list[str] = []
    for name in classes:
        variants, utility = _splitVariants(name)
        style = utilityStyle(utility, environment)
        if style is None:
            continue
        if not variants:
            base[name] = style
            continue
        selector, media = _selectorAndMedia(variants, name)
        rule = f"{selector} {{ {_cssText(style)} }}"
        rules.append(f"@media {media} {{ {rule} }}" if media else rule)
    parsed = stylesheetFromCss("\n".join(rules)) if rules else StyleSheet(classes={})
    return dataclasses.replace(parsed, classes={**parsed.classes, **base})


# -- config ------------------------------------------------------------------


@dataclass
class TailwindConfig:
    """A CSS-first Tailwind configuration: ``@theme``, ``@utility``, variants."""

    tokens: dict[str, str] = field(default_factory=dict)
    variants: dict[str, str] = field(default_factory=dict)
    utilities: dict[str, tuple[dict[str, str], dict[str, dict[str, str]]]] = field(
        default_factory=dict
    )

    @classmethod
    def fromCss(cls, css: str) -> TailwindConfig:
        """Read a Tailwind v4 CSS entry (no config file)."""
        config = cls()
        for theme in re.finditer(r"@theme\s*\{([^}]*)\}", css, re.S):
            for name, value in re.findall(r"(--[\w-]+)\s*:\s*([^;]+);", theme.group(1)):
                config.tokens[name.strip()] = value.strip()
        for variant in re.finditer(r"@custom-variant\s+([\w-]+)\s+\(([^;]*)\)\s*;", css, re.S):
            config.variants[variant.group(1)] = variant.group(2).strip()
        for utility in re.finditer(r"@utility\s+([\w-]+)\s*\{", css):
            body = _block(css, utility.end() - 1)
            variants: dict[str, dict[str, str]] = {}
            for nested in re.finditer(r"@variant\s+([\w-]+)\s*\{([^}]*)\}", body):
                variants[nested.group(1)] = _declarations(nested.group(2))
            plain = re.sub(r"@variant\s+[\w-]+\s*\{[^}]*\}", "", body)
            config.utilities[utility.group(1)] = (_declarations(plain), variants)
        return config

    def _substitute(self, value: str) -> str:
        def replace(match: re.Match[str]) -> str:
            return self.tokens.get(match.group(1), match.group(0))

        return re.sub(r"var\((--[\w-]+)\)", replace, value)

    def _utilityStyle(self, name: str, environment: TailwindEnvironment | None) -> Style | None:
        entry = self.utilities.get(name)
        if entry is None:
            return None
        declarations, variants = entry
        values = {key: self._substitute(value) for key, value in declarations.items()}
        for variant, extra in variants.items():
            applies = environment is not None and (
                (variant == "hover" and environment.hover)
                or (variant == "dark" and environment.dark)
                or (variant == "focus" and environment.focus)
            )
            if applies:
                values.update({key: self._substitute(value) for key, value in extra.items()})
        return styleFromMapping(values) if values else None

    def style(self, name: str, environment: TailwindEnvironment | None = None) -> Style:
        """The style of one class name, custom utilities and tokens included."""
        env = environment or TailwindEnvironment()
        variants, base = _splitVariants(name)
        if variants:
            for variant in variants:
                condition = self.variants.get(variant)
                if condition is None:
                    return Style()
                match = re.search(r"hover", condition)
                if match and not env.hover:
                    return Style()
        custom = self._utilityStyle(base, env)
        if custom is not None:
            return custom
        match = re.fullmatch(r"([a-z]+)-([\w-]+)", base)
        if match:
            prefix, suffix = match.group(1), match.group(2)
            family = {"bg": "color", "text": "color", "border": "color", "rounded": "radius"}.get(
                prefix, prefix
            )
            token = self.tokens.get(f"--{family}-{suffix}")
            if token is not None:
                prop = {
                    "bg": "backgroundColor",
                    "text": "color",
                    "border": "borderColor",
                    "rounded": "borderRadius",
                }.get(prefix, "color")
                tokenValues: dict[str, Any] = {prop: token}
                return Style(**tokenValues)
        return utilityStyle(base, env) or Style()

    def sheet(self, *classes: str) -> StyleSheet:
        """A stylesheet with one class per requested name ("a b" is two)."""
        names = [name for entry in classes for name in entry.split()]
        return StyleSheet(classes={name: self.style(name) for name in names})


def _block(css: str, start: int) -> str:
    """The balanced ``{...}`` block starting at *start* (its body)."""
    depth = 0
    for index in range(start, len(css)):
        if css[index] == "{":
            depth += 1
        elif css[index] == "}":
            depth -= 1
            if depth == 0:
                return css[start + 1 : index]
    return css[start + 1 :]


def _declarations(body: str) -> dict[str, str]:
    return {
        name.strip(): value.strip() for name, value in re.findall(r"([\w-]+)\s*:\s*([^;]+);", body)
    }


def expandApply(css: str, config: TailwindConfig | None = None) -> str:
    """Replace ``@apply utility utility;`` with their CSS declarations."""
    environment = TailwindEnvironment()

    def replace(match: re.Match[str]) -> str:
        declarations: list[str] = []
        for name in match.group(1).split():
            style = (
                config.style(name, environment)
                if config is not None
                else utilityStyle(name, environment) or Style()
            )
            text = _cssText(style)
            if text:
                declarations.append(text)
        return " ".join(declarations)

    return re.sub(r"@apply\s+([^;]+);", replace, css)
