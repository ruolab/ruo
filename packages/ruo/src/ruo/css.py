"""CSS parsing and cascade for Ruo styles.

A ``.css`` text is parsed into rules with a specificity, then resolved against
an element (host kind, id, classes) into the ``Style`` objects the layout and
the renderers already understand. Only the parts of CSS that Ruo can express
are applied; unsupported selectors and at-rules are skipped, never guessed.
"""

from __future__ import annotations

import contextlib
import dataclasses
import math
import re
from collections.abc import Callable, Mapping
from dataclasses import dataclass, field
from pathlib import Path
from typing import Any

from ruo.layout import Size
from ruo.style import Style, StyleSheet, mergeStyles

__all__ = [
    "STYLE_ALIASES",
    "CSSRule",
    "Condition",
    "ContainerQuery",
    "Environment",
    "Keyframe",
    "Keyframes",
    "MatchNode",
    "Selector",
    "combinedStylesheet",
    "cssModuleSource",
    "dynamicPseudoClasses",
    "expandCssImports",
    "globalCss",
    "globalStylesheets",
    "hasContainerQueries",
    "parseContainerQuery",
    "parseCss",
    "parseCssDocument",
    "parseMediaQuery",
    "parseSelector",
    "parseSupportsCondition",
    "registerCssModule",
    "registerGlobalStylesheet",
    "resolvePageStyle",
    "resolveStyleSheet",
    "selectorTraits",
    "styleFromMapping",
    "stylesheetFromCss",
]

STYLE_FIELDS = {item.name for item in dataclasses.fields(Style)}

STYLE_ALIASES = {
    "flex-basis": "flexBasis",
    "flex-direction": "flexDirection",
    "flex-grow": "flexGrow",
    "flex-shrink": "flexShrink",
    "flex-wrap": "flexWrap",
    "align-items": "alignItems",
    "align-content": "alignContent",
    "align-self": "alignSelf",
    "justify-content": "justifyContent",
    "justify-items": "justifyItems",
    "justify-self": "justifySelf",
    "place-items": "placeItems",
    "place-content": "placeContent",
    "background-color": "backgroundColor",
    "color-scheme": "colorScheme",
    "background-image": "backgroundImage",
    "border-radius": "borderRadius",
    "border-top-left-radius": "borderTopLeftRadius",
    "border-top-right-radius": "borderTopRightRadius",
    "border-bottom-right-radius": "borderBottomRightRadius",
    "border-bottom-left-radius": "borderBottomLeftRadius",
    "border-top-radius": "borderTopRadius",
    "border-bottom-radius": "borderBottomRadius",
    "border-left-radius": "borderLeftRadius",
    "border-right-radius": "borderRightRadius",
    "border-align": "borderAlign",
    "stroke-align": "borderAlign",
    "corner-shape": "cornerShape",
    "border-width": "borderWidth",
    "border-color": "borderColor",
    "border-top-width": "borderTopWidth",
    "border-right-width": "borderRightWidth",
    "border-bottom-width": "borderBottomWidth",
    "border-left-width": "borderLeftWidth",
    "border-top-color": "borderTopColor",
    "border-right-color": "borderRightColor",
    "border-bottom-color": "borderBottomColor",
    "border-left-color": "borderLeftColor",
    "border-style": "borderStyle",
    "box-shadow": "boxShadow",
    "font-size": "fontSize",
    "font-weight": "fontWeight",
    "font-family": "fontFamily",
    "line-height": "lineHeight",
    "list-style": "listStyle",
    "text-align": "textAlign",
    "text-indent": "textIndent",
    "text-shadow": "textShadow",
    "line-clamp": "lineClamp",
    "-webkit-line-clamp": "lineClamp",
    "hyphens": "hyphens",
    "text-decoration": "textDecorationLine",
    "letter-spacing": "letterSpacing",
    "text-decoration-line": "textDecorationLine",
    "text-decoration-color": "textDecorationColor",
    "text-decoration-style": "textDecorationStyle",
    "text-underline-offset": "textUnderlineOffset",
    "text-transform": "textTransform",
    "white-space": "whiteSpace",
    "word-break": "wordBreak",
    "overflow-wrap": "overflowWrap",
    "text-overflow": "textOverflow",
    "object-fit": "objectFit",
    "object-position": "objectPosition",
    "min-width": "minWidth",
    "max-width": "maxWidth",
    "min-height": "minHeight",
    "max-height": "maxHeight",
    "z-index": "zIndex",
    "aspect-ratio": "aspectRatio",
    "row-gap": "rowGap",
    "column-gap": "columnGap",
    "padding-top": "paddingTop",
    "padding-right": "paddingRight",
    "padding-bottom": "paddingBottom",
    "padding-left": "paddingLeft",
    "margin-top": "marginTop",
    "margin-right": "marginRight",
    "margin-bottom": "marginBottom",
    "margin-left": "marginLeft",
    "overflow-x": "overflowX",
    "outline-offset": "outlineOffset",
    "overflow-y": "overflowY",
    "scrollbar-width": "scrollbarWidth",
    "scrollbar-color": "scrollbarColor",
    "scrollbar-thumb-color": "scrollbarThumbColor",
    "scrollbar-track-color": "scrollbarTrackColor",
    "scrollbar-thumb": "scrollbarThumbColor",
    "scrollbar-track": "scrollbarTrackColor",
    "scrollbar-radius": "scrollbarRadius",
    "scrollbar-gutter": "scrollbarGutter",
    "clip-path": "clipPath",
    "scroll-snap-type": "scrollSnapType",
    "scroll-snap-align": "scrollSnapAlign",
    "pointer-events": "pointerEvents",
    "user-select": "userSelect",
    "box-sizing": "boxSizing",
    "grid-template-columns": "gridTemplateColumns",
    "grid-template-rows": "gridTemplateRows",
    "grid-auto-flow": "gridAutoFlow",
    "grid-column": "gridColumn",
    "grid-row": "gridRow",
    "backdrop-filter": "backdropFilter",
    "transform-origin": "transformOrigin",
    "transition-property": "transitionProperty",
    "transition-duration": "transitionDuration",
    "transition-timing-function": "transitionTimingFunction",
    "transition-delay": "transitionDelay",
    "container-type": "containerType",
    "container-name": "containerName",
    "content-visibility": "contentVisibility",
}


def _kebabCase(name: str) -> str:
    return re.sub(r"(?<!^)([A-Z])", r"-\1", name).lower()


# Every Style field is also reachable under its CSS kebab-case name.
for _styleField in STYLE_FIELDS:
    STYLE_ALIASES.setdefault(_kebabCase(_styleField), _styleField)
del _styleField

# CSS logical property names whose Ruo field is itself logical (marginStart...).
_LOGICAL_CSS_ALIASES = {
    "margin-inline-start": "marginInlineStart",
    "margin-inline-end": "marginInlineEnd",
    "margin-block-start": "marginBlockStart",
    "margin-block-end": "marginBlockEnd",
    "padding-inline-start": "paddingInlineStart",
    "padding-inline-end": "paddingInlineEnd",
    "padding-block-start": "paddingBlockStart",
    "padding-block-end": "paddingBlockEnd",
    "inset-inline-start": "insetInlineStart",
    "inset-inline-end": "insetInlineEnd",
    "inset-block-start": "insetBlockStart",
    "inset-block-end": "insetBlockEnd",
    "inline-size": "inlineSize",
    "block-size": "blockSize",
    "min-inline-size": "minInlineSize",
    "max-inline-size": "maxInlineSize",
    "min-block-size": "minBlockSize",
    "max-block-size": "maxBlockSize",
    "border-inline-start-width": "borderInlineStartWidth",
    "border-inline-end-width": "borderInlineEndWidth",
    "border-block-start-width": "borderBlockStartWidth",
    "border-block-end-width": "borderBlockEndWidth",
    "border-inline-start-color": "borderInlineStartColor",
    "border-inline-end-color": "borderInlineEndColor",
    "border-block-start-color": "borderBlockStartColor",
    "border-block-end-color": "borderBlockEndColor",
    "border-inline-start-style": "borderInlineStartStyle",
    "border-inline-end-style": "borderInlineEndStyle",
    "border-block-start-style": "borderBlockStartStyle",
    "border-block-end-style": "borderBlockEndStyle",
    "border-start-start-radius": "borderStartStartRadius",
    "border-start-end-radius": "borderStartEndRadius",
    "border-end-start-radius": "borderEndStartRadius",
    "border-end-end-radius": "borderEndEndRadius",
    "margin-inline": "marginInline",
    "margin-block": "marginBlock",
    "padding-inline": "paddingInline",
    "padding-block": "paddingBlock",
    "inset-inline": "insetInline",
    "inset-block": "insetBlock",
    "border-inline-width": "borderInlineWidth",
    "border-block-width": "borderBlockWidth",
    "border-inline-color": "borderInlineColor",
    "border-block-color": "borderBlockColor",
    "border-inline-style": "borderInlineStyle",
    "border-block-style": "borderBlockStyle",
    "border-top-radius": "borderTopRadius",
    "border-right-radius": "borderRightRadius",
    "border-bottom-radius": "borderBottomRadius",
    "border-left-radius": "borderLeftRadius",
}
STYLE_ALIASES.update(_LOGICAL_CSS_ALIASES)
STYLE_ALIASES.setdefault("position-try", "positionTryFallbacks")
for _side in ("top", "right", "bottom", "left"):
    STYLE_ALIASES.setdefault(f"border-{_side}", f"border{_side.capitalize()}")
del _side

# Shorthand keys that _expandShorthands knows about but Style does not.
_SHORTHAND_INPUT_KEYS = {
    "background",
    "border",
    "borderTop",
    "borderRight",
    "borderBottom",
    "borderLeft",
    "borderTopRadius",
    "borderRightRadius",
    "borderBottomRadius",
    "borderLeftRadius",
    "font",
    "translate",
    "rotate",
    "scale",
}
_STYLE_INPUT_KEYS = frozenset(STYLE_ALIASES) | STYLE_FIELDS | _SHORTHAND_INPUT_KEYS

_EMPTY_STYLE = Style()


def emptyStyle() -> Style:
    """The shared, unstyled ``Style``; compare with ``is`` for a fast check."""
    return _EMPTY_STYLE


_SHORTHAND_FIELDS = {
    "margin": ("marginTop", "marginRight", "marginBottom", "marginLeft"),
    "padding": ("paddingTop", "paddingRight", "paddingBottom", "paddingLeft"),
    "inset": ("top", "right", "bottom", "left"),
    "borderWidth": ("borderTopWidth", "borderRightWidth", "borderBottomWidth", "borderLeftWidth"),
    "borderColor": ("borderTopColor", "borderRightColor", "borderBottomColor", "borderLeftColor"),
    "borderStyle": ("borderTopStyle", "borderRightStyle", "borderBottomStyle", "borderLeftStyle"),
    "borderRadius": (
        "borderTopLeftRadius",
        "borderTopRightRadius",
        "borderBottomRightRadius",
        "borderBottomLeftRadius",
    ),
}

# Logical shorthands: CSS name -> physical fields in LTR order.
_LOGICAL_SHORTHANDS = {
    "marginInline": ("marginLeft", "marginRight"),
    "marginBlock": ("marginTop", "marginBottom"),
    "paddingInline": ("paddingLeft", "paddingRight"),
    "paddingBlock": ("paddingTop", "paddingBottom"),
    "insetInline": ("left", "right"),
    "insetBlock": ("top", "bottom"),
    "borderInlineWidth": ("borderLeftWidth", "borderRightWidth"),
    "borderBlockWidth": ("borderTopWidth", "borderBottomWidth"),
    "borderInlineColor": ("borderLeftColor", "borderRightColor"),
    "borderBlockColor": ("borderTopColor", "borderBottomColor"),
    "borderInlineStyle": ("borderLeftStyle", "borderRightStyle"),
    "borderBlockStyle": ("borderTopStyle", "borderBottomStyle"),
}

# Logical single properties: CSS name -> physical field in LTR.
_LOGICAL_PROPERTIES = {
    "marginInlineStart": "marginLeft",
    "marginInlineEnd": "marginRight",
    "marginBlockStart": "marginTop",
    "marginBlockEnd": "marginBottom",
    "paddingInlineStart": "paddingLeft",
    "paddingInlineEnd": "paddingRight",
    "paddingBlockStart": "paddingTop",
    "paddingBlockEnd": "paddingBottom",
    "insetInlineStart": "left",
    "insetInlineEnd": "right",
    "insetBlockStart": "top",
    "insetBlockEnd": "bottom",
    "borderInlineStartWidth": "borderLeftWidth",
    "borderInlineEndWidth": "borderRightWidth",
    "borderBlockStartWidth": "borderTopWidth",
    "borderBlockEndWidth": "borderBottomWidth",
    "borderInlineStartColor": "borderLeftColor",
    "borderInlineEndColor": "borderRightColor",
    "borderBlockStartColor": "borderTopColor",
    "borderBlockEndColor": "borderBottomColor",
    "borderInlineStartStyle": "borderLeftStyle",
    "borderInlineEndStyle": "borderRightStyle",
    "borderBlockStartStyle": "borderTopStyle",
    "borderBlockEndStyle": "borderBottomStyle",
    "borderStartStartRadius": "borderTopLeftRadius",
    "borderStartEndRadius": "borderTopRightRadius",
    "borderEndStartRadius": "borderBottomLeftRadius",
    "borderEndEndRadius": "borderBottomRightRadius",
    "inlineSize": "width",
    "blockSize": "height",
    "minInlineSize": "minWidth",
    "maxInlineSize": "maxWidth",
    "minBlockSize": "minHeight",
    "maxBlockSize": "maxHeight",
}

# Pairs swapped when the document direction is right-to-left.
_DIRECTION_PAIRS = (
    ("left", "right"),
    ("marginLeft", "marginRight"),
    ("paddingLeft", "paddingRight"),
    ("borderLeftWidth", "borderRightWidth"),
    ("borderLeftColor", "borderRightColor"),
    ("borderLeftStyle", "borderRightStyle"),
    ("borderTopLeftRadius", "borderTopRightRadius"),
    ("borderBottomLeftRadius", "borderBottomRightRadius"),
)

# Inline values that Ruo's block/flex/grid layout can approximate.
_DISPLAY_APPROXIMATIONS: dict[str, str] = {
    "inline-table": "block",
    "flow": "block",
    "flow-root": "block",
    "list-item": "block",
    "run-in": "block",
    "contents": "block",
    "table": "block",
    "table-caption": "block",
    "table-row": "flex",
    "table-header-group": "flex",
    "table-footer-group": "flex",
    "table-row-group": "flex",
    "table-cell": "block",
    "ruby": "block",
    "math": "block",
}


def _splitValues(value: str) -> list[str]:
    """Split on top-level whitespace, keeping calc(...) expressions whole."""
    parts: list[str] = []
    current = ""
    depth = 0
    for char in value:
        if char == "(":
            depth += 1
        elif char == ")":
            depth = max(depth - 1, 0)
        if char.isspace() and depth == 0:
            if current:
                parts.append(current)
                current = ""
            continue
        current += char
    if current:
        parts.append(current)
    return parts


_FONT_STYLES = {"italic", "oblique"}
_FONT_WEIGHTS = {"bold", "bolder", "lighter", *(str(weight) for weight in range(100, 1000, 100))}
_FONT_VARIANTS = {"small-caps"}
_FONT_STRETCHES = {
    "condensed",
    "expanded",
    "extra-condensed",
    "extra-expanded",
    "semi-condensed",
    "semi-expanded",
    "ultra-condensed",
    "ultra-expanded",
}


def _expandFont(parts: list[str]) -> dict[str, str]:
    """Expand the CSS ``font`` shorthand into its longhand fields."""
    result: dict[str, str] = {}
    index = 0
    while index < len(parts) - 1:
        token = parts[index].lower()
        if token in _FONT_STYLES:
            result.setdefault("fontStyle", token)
        elif token in _FONT_WEIGHTS:
            result.setdefault("fontWeight", token)
        elif token in _FONT_VARIANTS:
            result.setdefault("fontVariant", token)
        elif token in _FONT_STRETCHES:
            result.setdefault("fontStretch", token)
        elif token != "normal":
            break
        index += 1
    if index >= len(parts) - 1:
        return {}
    size = parts[index]
    index += 1
    if "/" in size:
        size, _, lineHeight = size.partition("/")
        result["fontSize"] = size
        if lineHeight:
            result["lineHeight"] = lineHeight
    else:
        result["fontSize"] = size
        if index < len(parts) and parts[index] == "/":
            index += 1
            if index < len(parts):
                result["lineHeight"] = parts[index]
                index += 1
        elif index < len(parts) and parts[index].startswith("/"):
            result["lineHeight"] = parts[index][1:]
            index += 1
    family = " ".join(parts[index:]).strip()
    if not family:
        return {}
    result["fontFamily"] = family
    return result


def _expandListStyle(parts: list[str]) -> dict[str, str]:
    """Expand the CSS ``list-style`` shorthand into its longhand fields."""
    result: dict[str, str] = {}
    noneCount = 0
    for part in parts:
        lower = part.lower()
        if lower in {"inside", "outside"}:
            result.setdefault("listStylePosition", lower)
        elif lower.startswith(("url(", "image(")):
            result.setdefault("listStyleImage", part)
        elif lower == "none":
            noneCount += 1
            if noneCount == 1:
                result.setdefault("listStyleType", "none")
            else:
                result.setdefault("listStyleImage", "none")
        else:
            result.setdefault("listStyleType", part)
    return result


def _expandShorthands(values: Mapping[str, Any]) -> dict[str, Any]:
    """Expand CSS-like shorthands such as ``margin: "8px 16px"``."""
    expanded: dict[str, Any] = {}
    for name, value in values.items():
        parts = _splitValues(value) if isinstance(value, str) else []
        if name == "gap":
            if len(parts) == 1:
                expanded.setdefault("rowGap", parts[0])
                expanded.setdefault("columnGap", parts[0])
            elif len(parts) == 2:
                expanded.setdefault("rowGap", parts[0])
                expanded.setdefault("columnGap", parts[1])
            else:
                expanded[name] = value
            continue
        if name not in _SHORTHAND_FIELDS or not 1 <= len(parts) <= 4:
            expanded[name] = value
            continue
        top = parts[0]
        right = parts[1] if len(parts) > 1 else top
        bottom = parts[2] if len(parts) > 2 else top
        left = parts[3] if len(parts) > 3 else right
        for fieldName, part in zip(
            _SHORTHAND_FIELDS[name], (top, right, bottom, left), strict=True
        ):
            expanded.setdefault(fieldName, part)

    background = expanded.pop("background", None)
    if isinstance(background, str):
        target = "backgroundImage" if "gradient(" in background.lower() else "backgroundColor"
        expanded.setdefault(target, background)

    for name, corners in (
        ("borderTopRadius", ("borderTopLeftRadius", "borderTopRightRadius")),
        ("borderBottomRadius", ("borderBottomRightRadius", "borderBottomLeftRadius")),
        ("borderLeftRadius", ("borderTopLeftRadius", "borderBottomLeftRadius")),
        ("borderRightRadius", ("borderTopRightRadius", "borderBottomRightRadius")),
    ):
        raw = expanded.get(name)
        if raw is None:
            continue
        parts = _splitValues(raw) if isinstance(raw, str) else [raw]
        if not parts:
            continue
        del expanded[name]
        expanded.setdefault(corners[0], parts[0])
        expanded.setdefault(corners[1], parts[1] if len(parts) > 1 else parts[0])

    for side in ("top", "right", "bottom", "left"):
        for name in (f"border-{side}", f"border{side.capitalize()}"):
            shorthand = expanded.pop(name, None)
            if not isinstance(shorthand, str):
                continue
            for token in _splitValues(shorthand):
                field = f"border{side.capitalize()}"
                if token.endswith("px") or token.replace(".", "", 1).isdigit():
                    expanded.setdefault(f"{field}Width", token)
                elif token in {"solid", "dashed", "dotted", "double", "none", "hidden"}:
                    expanded.setdefault(f"{field}Style", token)
                else:
                    expanded.setdefault(f"{field}Color", token)

    border = expanded.pop("border", None)
    if isinstance(border, str):
        for token in _splitValues(border):
            if token.endswith("px") or token.replace(".", "", 1).isdigit():
                expanded.setdefault("borderWidth", token)
            elif token in {"solid", "dashed", "dotted", "double", "none", "hidden"}:
                expanded.setdefault("borderStyle", token)
            else:
                expanded.setdefault("borderColor", token)
        # CSS resets omitted sub-properties to their initial values.
        expanded.setdefault("borderWidth", "3px")
        expanded.setdefault("borderColor", "currentColor")

    for side in ("Top", "Right", "Bottom", "Left"):
        value = expanded.pop(f"border{side}", None)
        if not isinstance(value, str):
            continue
        for token in _splitValues(value):
            if token.endswith("px") or token.replace(".", "", 1).isdigit():
                expanded.setdefault(f"border{side}Width", token)
            elif token in {"solid", "dashed", "dotted", "double", "none", "hidden"}:
                expanded.setdefault(f"border{side}Style", token)
            else:
                expanded.setdefault(f"border{side}Color", token)
        expanded.setdefault(f"border{side}Width", "3px")
        expanded.setdefault(f"border{side}Color", "currentColor")

    for cornerShorthand, cornerSides in {
        "borderTopRadius": ("borderTopLeftRadius", "borderTopRightRadius"),
        "borderRightRadius": ("borderTopRightRadius", "borderBottomRightRadius"),
        "borderBottomRadius": ("borderBottomRightRadius", "borderBottomLeftRadius"),
        "borderLeftRadius": ("borderBottomLeftRadius", "borderTopLeftRadius"),
    }.items():
        value = expanded.pop(cornerShorthand, None)
        if value is None:
            continue
        parts = _splitValues(value) if isinstance(value, str) else [value]
        if not parts:
            continue
        expanded.setdefault(cornerSides[0], parts[0])
        expanded.setdefault(cornerSides[1], parts[1] if len(parts) > 1 else parts[0])

    for logical, physical in _LOGICAL_PROPERTIES.items():
        if logical in expanded:
            expanded.setdefault(physical, expanded.pop(logical))

    for logical, fields in _LOGICAL_SHORTHANDS.items():
        value = expanded.pop(logical, None)
        if value is None:
            continue
        parts = _splitValues(value) if isinstance(value, str) else [value]
        if not 1 <= len(parts) <= 2:
            continue
        expanded.setdefault(fields[0], parts[0])
        expanded.setdefault(fields[1], parts[1] if len(parts) > 1 else parts[0])

    for side, logical in (
        ("Top", "Start"),
        ("Right", "End"),
        ("Bottom", "End"),
        ("Left", "Start"),
    ):
        for prefix in ("border", "margin", "padding"):
            if prefix == "border":
                for suffix in ("Width", "Color", "Style"):
                    logicalName = (
                        f"border{logical}{suffix}"
                        if side in ("Top", "Bottom")
                        else f"borderInline{logical}{suffix}"
                    )
                    if logicalName in expanded:
                        expanded.setdefault(f"border{side}{suffix}", expanded.pop(logicalName))
            else:
                logicalName = (
                    f"{prefix}{'Block' if side in ('Top', 'Bottom') else 'Inline'}{logical}"
                )
                if logicalName in expanded:
                    expanded.setdefault(f"{prefix}{side}", expanded.pop(logicalName))

    font = expanded.pop("font", None)
    if isinstance(font, str):
        expanded.update(_expandFont(_splitValues(font)))

    listStyle = expanded.pop("listStyle", None)
    if isinstance(listStyle, str):
        expanded.update(_expandListStyle(_splitValues(listStyle)))

    direction = expanded.get("direction")
    if isinstance(direction, str) and direction.strip().lower() == "rtl":
        for first, second in _DIRECTION_PAIRS:
            if first in expanded or second in expanded:
                firstValue = expanded.get(first)
                secondValue = expanded.get(second)
                if secondValue is not None:
                    expanded[first] = secondValue
                else:
                    expanded.pop(first, None)
                if firstValue is not None:
                    expanded[second] = firstValue
                else:
                    expanded.pop(second, None)
    return expanded


_NUMERIC_STYLE_FIELDS = {
    "aspectRatio",
    "flexGrow",
    "flexShrink",
    "fontSize",
    "letterSpacing",
    "opacity",
    "order",
    "zIndex",
}


def _normalizeValue(name: str, value: Any) -> Any:
    """Turn CSS lengths into the numbers some Style fields expect."""
    if not isinstance(value, str) or name not in _NUMERIC_STYLE_FIELDS:
        return value
    text = value.strip().lower()
    if text.endswith("px"):
        text = text[:-2]
    if name == "aspectRatio":
        if text == "auto":
            return None
        if "/" in text:
            width, _, height = text.partition("/")
            try:
                return float(width) / float(height)
            except (ValueError, ZeroDivisionError):
                return value
    try:
        number = float(text)
    except ValueError:
        return value
    if name in {"order", "zIndex"}:
        return int(number)
    return number


_styleMapCache: dict[Any, Style] = {}


def _individualTransform(name: str, value: Any) -> str | None:
    """The ``transform`` function for a ``translate``/``rotate``/``scale`` value."""
    if isinstance(value, (int, float)) and not isinstance(value, bool):
        value = (
            f"{value}deg" if name == "rotate" else (f"{value}px" if name == "translate" else value)
        )
    text = str(value).strip()
    if not text or text.lower() == "none":
        return None
    parts = text.split()
    if name == "rotate":
        if len(parts) == 2 and parts[0].lower() in ("x", "y", "z"):
            return f"rotate{parts[0].upper()}({parts[1]})"
        if len(parts) == 4:
            return f"rotate3d({', '.join(parts)})"
        return f"rotate({text})"
    if len(parts) == 3:
        return f"{name}3d({', '.join(parts)})"
    return f"{name}({', '.join(parts)})"


def _foldIndividualTransforms(values: dict[str, Any]) -> dict[str, Any]:
    """Fold CSS ``translate``, ``rotate`` and ``scale`` into ``transform``.

    CSS applies them before ``transform``, in this order, around the same
    origin, which is exactly a ``transform`` list starting with them.
    """
    if not any(name in values for name in ("translate", "rotate", "scale")):
        return values
    values = dict(values)
    functions = [
        function
        for name in ("translate", "rotate", "scale")
        if (function := _individualTransform(name, values.pop(name, None))) is not None
    ]
    transform = values.get("transform")
    if isinstance(transform, str) and transform.strip() and transform.strip() != "none":
        functions.append(transform.strip())
    if functions:
        values["transform"] = " ".join(functions)
    return values


def _styleFromDict(style: Mapping[str, Any]) -> Style:
    """``styleFromMapping`` for a plain mapping, memoized by its content."""
    key = None
    cached = None
    try:
        key = tuple(sorted(style.items()))
        cached = _styleMapCache.get(key)
    except TypeError:  # unhashable or unsortable value
        key = None
    if cached is not None:
        return cached
    values: dict[str, Any] = {}
    for name, value in style.items():
        alias = STYLE_ALIASES.get(name)
        values[alias if alias is not None else name] = value
    values = _foldIndividualTransforms(values)
    values = _expandShorthands(values)
    display = values.get("display")
    if isinstance(display, str):
        originalDisplay = display.strip().lower()
        if originalDisplay == "table-cell":
            verticalAlign = str(values.get("verticalAlign") or "").strip().lower()
            alignSelf = {
                "top": "flex-start",
                "middle": "center",
                "bottom": "flex-end",
                "baseline": "flex-start",
                "sub": "flex-end",
                "super": "flex-start",
                "text-top": "flex-start",
                "text-bottom": "flex-end",
            }.get(verticalAlign)
            if alignSelf is not None:
                values.setdefault("alignSelf", alignSelf)
        normalizedDisplay = _DISPLAY_APPROXIMATIONS.get(display.strip().lower())
        if normalizedDisplay is not None:
            values["display"] = normalizedDisplay
            if normalizedDisplay == "flex" and display.strip().lower().startswith("table-"):
                values.setdefault("flexDirection", "row")
            if display.strip().lower() == "table-cell":
                values.setdefault("flexGrow", 1)
            if display.strip().lower() == "list-item":
                values.setdefault("listStyleType", "disc")
    values = {
        name: _normalizeValue(name, value) for name, value in values.items() if name in STYLE_FIELDS
    }
    if not values:
        result = emptyStyle()
    else:
        try:
            result = Style(**values)
        except TypeError:
            result = Style(
                **{name: value for name, value in values.items() if name in STYLE_FIELDS}
            )
    if key is not None:
        if len(_styleMapCache) >= 1024:
            _styleMapCache.clear()
        _styleMapCache[key] = result
    return result


def styleFromMapping(props: Mapping[str, Any]) -> Style | None:
    """Convert a mapping of CSS-ish properties into a ``Style``.

    Accepts either a host-props mapping with a ``style`` entry, or a bare
    mapping of style properties (as produced by the CSS cascade).
    """
    style = props.get("style")
    if isinstance(style, Style):
        return style
    if isinstance(style, Mapping):
        return _styleFromDict(style)
    if not any(key in _STYLE_INPUT_KEYS for key in props):
        # Host props carry many non-style entries (className, id, handlers);
        # only pay for the conversion when one of them is a CSS property.
        return None
    style = _styleFromDict(props)
    return None if style is emptyStyle() else style


# -- selectors --------------------------------------------------------------


@dataclass(frozen=True)
class AttributeSelector:
    """One attribute selector."""

    name: str
    operator: str = ""
    value: str = ""
    caseInsensitive: bool = False


@dataclass(frozen=True)
class PseudoClass:
    """One pseudo-class, optionally with an argument."""

    name: str
    argument: str = ""


@dataclass(frozen=True)
class MatchNode:
    """Renderer-agnostic node exposed to selector matching."""

    kind: str | None = None
    elementId: str | None = None
    classes: frozenset[str] = frozenset()
    attributes: Mapping[str, Any] = field(default_factory=dict)
    pseudo: frozenset[str] = frozenset()
    root: bool = False
    scope: bool = False
    parent: MatchNode | None = None
    previousSiblings: tuple[MatchNode, ...] = ()
    followingSiblings: tuple[MatchNode, ...] = ()
    children: tuple[MatchNode, ...] = ()
    siblingCount: int = 1
    typeCount: int = 1
    empty: bool = True
    checked: bool = False
    disabled: bool = False
    required: bool = False
    valid: bool | None = None
    placeholderShown: bool = False
    readOnly: bool = False
    lang: str | None = None
    direction: str | None = None


@dataclass(frozen=True)
class Selector:
    """A compound or complex selector; ``left`` + ``combinator`` form a chain."""

    tag: str | None = None
    elementId: str | None = None
    classes: frozenset[str] = frozenset()
    root: bool = False
    attributes: tuple[AttributeSelector, ...] = ()
    pseudoClasses: tuple[PseudoClass, ...] = ()
    pseudoElement: str | None = None
    left: Selector | None = None
    combinator: str = ""

    @property
    def specificity(self) -> tuple[int, int, int]:
        own = _addSpecificity(
            (
                1 if self.elementId else 0,
                len(self.classes) + len(self.attributes),
                1 if self.tag else 0,
            ),
            _pseudoSpecificity(self),
        )
        if self.pseudoElement:
            own = _addSpecificity(own, (0, 0, 1))
        if self.left is not None:
            own = _addSpecificity(own, self.left.specificity)
        return own

    def matches(
        self,
        kind: str | None,
        elementId: str | None,
        classes: frozenset[str],
        *,
        attributes: Mapping[str, Any] | None = None,
        pseudo: frozenset[str] = frozenset(),
        parent: MatchNode | None = None,
        previousSiblings: tuple[MatchNode, ...] = (),
        root: bool = False,
        node: MatchNode | None = None,
        pseudoElement: str | None = None,
    ) -> bool:
        matchNode = node or MatchNode(
            kind=kind,
            elementId=elementId,
            classes=classes,
            attributes=attributes or {},
            pseudo=pseudo,
            parent=parent,
            previousSiblings=previousSiblings,
            root=root,
            checked="checked" in pseudo or bool((attributes or {}).get("checked")),
            disabled="disabled" in pseudo or bool((attributes or {}).get("disabled")),
            required="required" in pseudo or bool((attributes or {}).get("required")),
            readOnly="read-only" in pseudo or bool((attributes or {}).get("readOnly")),
        )
        return _matchesChain(matchNode, self, pseudoElement=pseudoElement)


def _addSpecificity(
    left: tuple[int, int, int], right: tuple[int, int, int]
) -> tuple[int, int, int]:
    return (left[0] + right[0], left[1] + right[1], left[2] + right[2])


def _pseudoSpecificity(selector: Selector) -> tuple[int, int, int]:
    total = (0, 0, 0)
    for pseudo in selector.pseudoClasses:
        if pseudo.name == "where":
            continue
        if pseudo.name in ("not", "is", "has", "matches") and pseudo.argument:
            choices = _parseSelectorList(pseudo.argument)
            if choices:
                inner = max(choice.specificity for choice in choices)
                total = _addSpecificity(total, inner)
                continue
        total = _addSpecificity(total, (0, 1, 0))
    return total


def _skipSpace(text: str, index: int) -> int:
    while index < len(text) and text[index].isspace():
        index += 1
    return index


def _unescapeIdentifier(name: str) -> str:
    """Undo CSS identifier escapes (``hover\\:bg-red-500`` -> ``hover:bg-red-500``)."""
    return re.sub(r"\\(.)", r"\1", name)


def _readName(text: str, index: int) -> tuple[str, int]:
    start = index
    while index < len(text):
        char = text[index]
        if char == "\\" and index + 1 < len(text):
            # A CSS escape keeps the escaped character inside the identifier.
            index += 1
            hexMatch = _HEX_ESCAPE.match(text, index)
            index = hexMatch.end() if hexMatch is not None else index + 1
            continue
        if char.isalnum() or char in ("_", "-"):
            index += 1
            continue
        break
    return text[start:index], index


_HEX_ESCAPE = re.compile(r"[0-9a-fA-F]{1,6}\s?")


def _unescapeName(name: str) -> str:
    """Decode CSS identifier escapes: ``gap-1\\.5`` -> ``gap-1.5``."""
    output: list[str] = []
    index = 0
    while index < len(name):
        char = name[index]
        if char != "\\" or index + 1 >= len(name):
            output.append(char)
            index += 1
            continue
        hexMatch = _HEX_ESCAPE.match(name, index + 1)
        if hexMatch is not None:
            output.append(chr(int(hexMatch.group(0).strip(), 16)))
            index = hexMatch.end()
        else:
            output.append(name[index + 1])
            index += 2
    return "".join(output)


def _readQuoted(text: str, index: int) -> tuple[str, int]:
    quote = text[index]
    index += 1
    output: list[str] = []
    while index < len(text):
        char = text[index]
        if char == "\\" and index + 1 < len(text):
            output.append(text[index + 1])
            index += 2
            continue
        if char == quote:
            return "".join(output), index + 1
        output.append(char)
        index += 1
    return "".join(output), index


def _readParenthesized(text: str, index: int) -> tuple[str, int]:
    if index >= len(text) or text[index] != "(":
        return "", index
    depth = 1
    start = index + 1
    index += 1
    quote: str | None = None
    while index < len(text):
        char = text[index]
        if quote is not None:
            if char == "\\":
                index += 2
                continue
            if char == quote:
                quote = None
        elif char in ("'", '"'):
            quote = char
        elif char == "(":
            depth += 1
        elif char == ")":
            depth -= 1
            if depth == 0:
                return text[start:index], index + 1
        index += 1
    return text[start:index], index


def _readBracketed(text: str, index: int) -> tuple[str, int]:
    start = index + 1
    index += 1
    quote: str | None = None
    while index < len(text):
        char = text[index]
        if quote is not None:
            if char == "\\":
                index += 2
                continue
            if char == quote:
                quote = None
        elif char in ("'", '"'):
            quote = char
        elif char == "]":
            return text[start:index], index + 1
        index += 1
    return text[start:index], index


def _parseAttribute(inner: str) -> AttributeSelector | None:
    inner = inner.strip()
    match = re.match(r"([A-Za-z_][\w-]*|\*)(.*)$", inner, re.DOTALL)
    if match is None:
        return None
    name, rest = match.group(1), match.group(2).strip()
    if name == "*":
        return None
    if not rest:
        return AttributeSelector(name=name)
    operator = ""
    for candidate in ("~=", "|=", "^=", "$=", "*=", "="):
        if rest.startswith(candidate):
            operator = candidate
            rest = rest[len(candidate) :].strip()
            break
    if not operator:
        return None
    if rest.startswith(("'", '"')):
        value, consumed = _readQuoted(rest, 0)
        remainder = rest[consumed:].strip()
    else:
        valueMatch = re.match(r"([^\s]+)(.*)$", rest, re.DOTALL)
        if valueMatch is None:
            return None
        value, remainder = valueMatch.group(1), valueMatch.group(2).strip()
    caseInsensitive = bool(re.match(r"i(?:\s*$)", remainder, re.IGNORECASE))
    return AttributeSelector(
        name=name, operator=operator or "=", value=value, caseInsensitive=caseInsensitive
    )


def _compoundBoundary(text: str, index: int) -> bool:
    if index >= len(text):
        return True
    return text[index].isspace() or text[index] in (">", "+", "~", ",", ")", "]")


def _parseSelectorAt(text: str, index: int) -> tuple[Selector | None, int, bool]:
    index = _skipSpace(text, index)
    tag: str | None = None
    elementId: str | None = None
    classes: set[str] = set()
    attributes: list[AttributeSelector] = []
    pseudoClasses: list[PseudoClass] = []
    pseudoElement: str | None = None
    root = False
    matched = False

    if index < len(text) and text[index] == "*":
        tag = None
        index += 1
        matched = True
    elif index < len(text) and (text[index].isalnum() or text[index] in ("_", "-")):
        tag, index = _readName(text, index)
        tag = _unescapeName(tag)
        matched = bool(tag)

    while index < len(text):
        char = text[index]
        if char == ".":
            name, index = _readName(text, index + 1)
            if not name:
                return None, index, matched
            classes.add(_unescapeName(name))
            matched = True
            continue
        if char == "#":
            elementId, index = _readName(text, index + 1)
            if not elementId:
                return None, index, matched
            elementId = _unescapeName(elementId)
            matched = True
            continue
        if char == "[":
            inner, index = _readBracketed(text, index)
            attribute = _parseAttribute(inner)
            if attribute is None:
                return None, index, matched
            attributes.append(attribute)
            matched = True
            continue
        if char == ":":
            isElement = index + 1 < len(text) and text[index + 1] == ":"
            nameStart = index + 2 if isElement else index + 1
            name, nameEnd = _readName(text, nameStart)
            if not name:
                return None, index, matched
            name = name.lower()
            index = nameEnd
            argument = ""
            if index < len(text) and text[index] == "(":
                argument, index = _readParenthesized(text, index)
            generatedElements = (
                "before",
                "after",
                "marker",
                "placeholder",
                "selection",
                "first-line",
                "first-letter",
            )
            if isElement or name in generatedElements:
                pseudoElement = name
            else:
                if name == "root":
                    root = True
                pseudoClasses.append(PseudoClass(name=name, argument=argument))
            matched = True
            continue
        break

    if not matched:
        return None, index, matched
    return (
        Selector(
            tag=tag,
            elementId=elementId,
            classes=frozenset(classes),
            root=root,
            attributes=tuple(attributes),
            pseudoClasses=tuple(pseudoClasses),
            pseudoElement=pseudoElement,
        ),
        index,
        matched,
    )


def _splitSelectorList(text: str) -> list[str]:
    parts: list[str] = []
    start = 0
    depth = 0
    quote: str | None = None
    index = 0
    while index < len(text):
        char = text[index]
        if quote is not None:
            if char == "\\":
                index += 2
                continue
            if char == quote:
                quote = None
        elif char in ("'", '"'):
            quote = char
        elif char in ("(", "["):
            depth += 1
        elif char in (")", "]"):
            depth = max(0, depth - 1)
        elif char == "," and depth == 0:
            parts.append(text[start:index].strip())
            start = index + 1
        index += 1
    parts.append(text[start:].strip())
    return [part for part in parts if part]


def _parseSelectorList(text: str) -> list[Selector]:
    selectors: list[Selector] = []
    for part in _splitSelectorList(text):
        selector = parseSelector(part)
        if selector is not None:
            selectors.append(selector)
    return selectors


def _parseSelector(text: str) -> Selector | None:
    text = text.strip()
    if not text:
        return None
    index = 0
    left: Selector | None = None
    length = len(text)

    while index < length:
        beforeSpace = index
        index = _skipSpace(text, index)
        hadSpace = index > beforeSpace
        if index >= length:
            break
        relation = ""
        if text[index] in (">", "+", "~"):
            relation = text[index]
            index += 1
            index = _skipSpace(text, index)
        elif hadSpace and left is not None:
            relation = " "
        if left is None:
            current, index, _matched = _parseSelectorAt(text, index)
            if current is None:
                return None
            left = current
            continue
        if relation == "":
            return None
        current, index, _matched = _parseSelectorAt(text, index)
        if current is None:
            return None
        left = _withLeft(current, left, relation)
    return left


def _withLeft(current: Selector, left: Selector, combinator: str) -> Selector:
    return Selector(
        tag=current.tag,
        elementId=current.elementId,
        classes=current.classes,
        root=current.root,
        attributes=current.attributes,
        pseudoClasses=current.pseudoClasses,
        pseudoElement=current.pseudoElement,
        left=left,
        combinator=combinator,
    )


def parseSelector(text: str) -> Selector | None:
    """Parse one complex selector, or ``None`` when unsupported."""
    return _parseSelector(text.strip()) if text.strip() else None


def _attrNameVariants(name: str) -> tuple[str, ...]:
    hyphen = re.sub(r"(?<!^)([A-Z])", r"-\1", name).lower()
    camel = re.sub(r"-([a-z])", lambda match: match.group(1).upper(), name)
    variants = [name, name.lower(), hyphen, camel]
    if name == "class":
        variants.extend(["className", "class"])
    if name == "for":
        variants.extend(["htmlFor", "for"])
    return tuple(dict.fromkeys(variants))


def _attributeValue(attributes: Mapping[str, Any], name: str) -> tuple[bool, str]:
    for candidate in _attrNameVariants(name):
        if candidate in attributes:
            value = attributes[candidate]
            if value is None:
                return True, ""
            if value is False:
                return True, "false"
            if value is True:
                return True, "true"
            return True, str(value)
    return False, ""


def _matchAttribute(attributes: Mapping[str, Any], selector: AttributeSelector) -> bool:
    present, rawValue = _attributeValue(attributes, selector.name)
    if not present:
        return False
    if selector.operator == "":
        return True
    actual = rawValue.lower() if selector.caseInsensitive else rawValue
    expected = selector.value.lower() if selector.caseInsensitive else selector.value
    operator = selector.operator
    if operator == "=":
        return actual == expected
    if operator == "~=":
        return expected in actual.split()
    if operator == "|=":
        return actual == expected or actual.startswith(expected + "-")
    if operator == "^=":
        return actual.startswith(expected)
    if operator == "$=":
        return actual.endswith(expected)
    if operator == "*=":
        return expected in actual
    return False


def _matchNth(argument: str, index: int, count: int, last: bool = False) -> bool:
    argument = argument.strip().lower()
    if argument in ("odd", "2n+1"):
        a, b = 2, 1
    elif argument in ("even", "2n"):
        a, b = 2, 0
    elif re.fullmatch(r"[+-]?\d+", argument):
        a, b = 0, int(argument)
    else:
        match = re.fullmatch(r"([+-]?\d*)n(?:\s*([+-]\s*\d+))?", argument.replace(" ", ""))
        if match is None:
            return False
        aText, bText = match.groups()
        if aText == "+":
            a = 1
        elif aText == "-":
            a = -1
        elif aText == "":
            a = 1
        else:
            a = int(aText)
        b = int(bText.replace(" ", "")) if bText else 0
    actualIndex = count - index + 1 if last else index
    if a == 0:
        return actualIndex == b
    n = (actualIndex - b) / a
    return n.is_integer() and n >= 0


def _descendants(node: MatchNode) -> list[MatchNode]:
    output: list[MatchNode] = []
    for child in node.children:
        output.append(child)
        output.extend(_descendants(child))
    return output


def _bareCompound(selector: Selector) -> Selector:
    return dataclasses.replace(selector, left=None, combinator="")


def _selectorCompounds(selector: Selector) -> list[tuple[Selector, str]]:
    """Compounds left-to-right with the combinator joining each to the previous."""
    parts: list[tuple[Selector, str]] = []
    current: Selector | None = selector
    while current is not None:
        parts.append((_bareCompound(current), current.combinator))
        current = current.left
    parts.reverse()
    if parts:
        parts[0] = (parts[0][0], "")
    return parts


def _forward(node: MatchNode, combinator: str) -> list[MatchNode]:
    if combinator == ">":
        return list(node.children)
    if combinator == "+":
        return list(node.followingSiblings[:1])
    if combinator == "~":
        return list(node.followingSiblings)
    return _descendants(node)


def _relativeHas(node: MatchNode, argument: str) -> bool:
    """Match a relative selector such as ``> .a``, ``+ .b`` or ``~ .c .d``."""
    argument = argument.strip()
    if not argument:
        return False
    leading = ""
    if argument[0] in (">", "+", "~"):
        leading = argument[0]
        argument = argument[1:].strip()
    selector = parseSelector(argument)
    if selector is None:
        return False
    compounds = _selectorCompounds(selector)
    if not compounds:
        return False
    firstCompound, _ = compounds[0]
    current = [
        candidate
        for candidate in _forward(node, leading)
        if _matchCompound(candidate, firstCompound)
    ]
    for compound, combinator in compounds[1:]:
        nextNodes: list[MatchNode] = []
        for candidate in current:
            nextNodes.extend(
                reached
                for reached in _forward(candidate, combinator)
                if _matchCompound(reached, compound)
            )
        current = nextNodes
        if not current:
            return False
    return bool(current)


def _matchPseudoReadOnly(node: MatchNode) -> bool:
    return bool(
        node.readOnly or node.attributes.get("readOnly") or node.attributes.get("read-only")
    )


def _matchPseudo(node: MatchNode, pseudo: PseudoClass) -> bool:
    name = pseudo.name
    argument = pseudo.argument
    kind = (node.kind or "").lower()
    previous = node.previousSiblings
    siblingIndex = len(previous) + 1
    typePrevious = [item for item in previous if (item.kind or "").lower() == kind]
    typeIndex = len(typePrevious) + 1
    siblingCount = max(node.siblingCount, siblingIndex)
    typeCount = max(node.typeCount, typeIndex)

    if name in node.pseudo:
        return True
    match name:
        case "root":
            return node.root
        case "scope":
            return node.scope or node.root or (bool(_scopeStack) and node is _scopeStack[-1])
        case "defined":
            return True
        case "hover":
            return "hover" in node.pseudo or bool(node.attributes.get("hover"))
        case "active":
            return "active" in node.pseudo or bool(node.attributes.get("active"))
        case "focus":
            return "focus" in node.pseudo or bool(node.attributes.get("focus"))
        case "focus-visible":
            return "focus-visible" in node.pseudo or "focus" in node.pseudo
        case "focus-within":
            return "focus-within" in node.pseudo or "focus" in node.pseudo
        case "checked":
            return node.checked or bool(node.attributes.get("checked"))
        case "selected":
            return bool(node.attributes.get("selected")) or node.checked
        case "disabled":
            return node.disabled or bool(node.attributes.get("disabled"))
        case "enabled":
            return not (node.disabled or bool(node.attributes.get("disabled")))
        case "required":
            return node.required or bool(node.attributes.get("required"))
        case "optional":
            return not (node.required or bool(node.attributes.get("required")))
        case "read-only":
            return _matchPseudoReadOnly(node)
        case "read-write":
            return not _matchPseudoReadOnly(node)
        case "valid":
            return node.valid is True or node.attributes.get("valid") is True
        case "invalid":
            return node.valid is False or bool(node.attributes.get("invalid"))
        case "placeholder-shown":
            return node.placeholderShown
        case "empty":
            return node.empty
        case "first-child":
            return siblingIndex == 1
        case "last-child":
            return siblingIndex == siblingCount
        case "only-child":
            return siblingIndex == 1 and siblingCount == 1
        case "nth-child":
            return _matchNth(argument, siblingIndex, siblingCount)
        case "nth-last-child":
            return _matchNth(argument, siblingIndex, siblingCount, last=True)
        case "first-of-type":
            return typeIndex == 1
        case "last-of-type":
            return typeIndex == typeCount
        case "only-of-type":
            return typeIndex == 1 and typeCount == 1
        case "nth-of-type":
            return _matchNth(argument, typeIndex, typeCount)
        case "nth-last-of-type":
            return _matchNth(argument, typeIndex, typeCount, last=True)
        case "nth-col":
            return _matchNth(argument, siblingIndex, siblingCount)
        case "nth-last-col":
            return _matchNth(argument, siblingIndex, siblingCount, last=True)
        case "not":
            choices = _parseSelectorList(argument)
            return not any(_matchesChain(node, choice) for choice in choices)
        case "is" | "where" | "matches":
            choices = _parseSelectorList(argument)
            return any(_matchesChain(node, choice) for choice in choices)
        case "has":
            return _relativeHas(node, argument)
        case "dir":
            direction = node.direction or str(node.attributes.get("dir", ""))
            return direction.lower() == argument.lower()
        case "lang":
            value = node.lang or str(node.attributes.get("lang", ""))
            wanted = argument.strip("\"'").lower()
            return value.lower() == wanted or value.lower().startswith(wanted + "-")
        case "state":
            return argument in node.pseudo
        case _:
            return False


def pseudoContent(
    sheet: StyleSheet,
    matchNode: MatchNode,
    pseudoElement: str,
    *,
    viewport: Size | None = None,
    environment: Environment | None = None,
    container: Size | None = None,
    containerNames: frozenset[str] = frozenset(),
) -> str:
    """Return generated ``content`` for a supported pseudo-element."""
    matches: list[tuple[tuple[int, int, int], int, str]] = []
    candidates = _ruleIndex(sheet).candidates(
        matchNode.kind, matchNode.elementId, matchNode.classes
    )
    for rule in candidates:
        if rule.starting or rule.selector.pseudoElement != pseudoElement:
            continue
        if not _matchesRule(rule, matchNode, pseudoElement=pseudoElement):
            continue
        if rule.media is not None and (
            viewport is None or not rule.media.test(viewport, environment)
        ):
            continue
        if rule.supports is not None and not rule.supports.test(Size(0, 0), environment):
            continue
        rawContent = rule.declarations.get("content")
        if rawContent is None:
            continue
        value = _contentValue(rawContent.strip(), matchNode)
        matches.append((rule.specificity, rule.order, value))
    if not matches:
        return ""
    return max(matches, key=lambda item: (item[0], item[1]))[2]


def _contentValue(raw: str, matchNode: MatchNode) -> str:
    if raw in ("none", "normal", "") or raw == '""' or raw == "''":
        return ""
    if raw.startswith(("'", '"')):
        value, _ = _readQuoted(raw, 0)
        return value
    if raw.startswith("attr(") and raw.endswith(")"):
        inner = raw[5:-1].strip()
        name = re.match(r"([A-Za-z_][\w-]*)", inner)
        if name is not None:
            _present, value = _attributeValue(matchNode.attributes, name.group(1))
            return value
        return ""
    if raw == "open-quote":
        return '"'
    if raw == "close-quote":
        return '"'
    return raw


def _selectorHasScope(selector: Selector) -> bool:
    if any(pseudo.name == "scope" for pseudo in selector.pseudoClasses):
        return True
    return selector.left is not None and _selectorHasScope(selector.left)


_scopeStack: list[MatchNode] = []


def _scopeRoot(rule: CSSRule, node: MatchNode) -> MatchNode | None:
    if rule.scopeStart is None:
        return node
    hasScope = _selectorHasScope(rule.scopeStart)
    if hasScope and rule.scopeStart.tag is None and not rule.scopeStart.classes:
        # ``@scope (:scope)`` roots at the document root.
        top: MatchNode | None = node
        while top is not None and top.parent is not None:
            top = top.parent
        return top
    current: MatchNode | None = node
    while current is not None:
        _scopeStack.append(current)
        try:
            matched = _matchesChain(current, rule.scopeStart)
        finally:
            _scopeStack.pop()
        if matched:
            return current
        current = current.parent
    return None


def _matchesRule(rule: CSSRule, node: MatchNode, pseudoElement: str | None = None) -> bool:
    """Match a rule, honouring ``@scope`` roots and limits."""
    scopeRoot = _scopeRoot(rule, node)
    if scopeRoot is None:
        return False
    if rule.scopeEnd is not None:
        current: MatchNode | None = node
        while current is not None and current is not scopeRoot:
            if _matchesChain(current, rule.scopeEnd):
                return False
            current = current.parent
    _scopeStack.append(scopeRoot)
    try:
        return _matchesChain(node, rule.selector, pseudoElement=pseudoElement)
    finally:
        _scopeStack.pop()


def _matchCompound(node: MatchNode, selector: Selector, pseudoElement: str | None = None) -> bool:
    if selector.pseudoElement != pseudoElement:
        return False
    if (
        selector.tag is not None
        and selector.tag != "*"
        and (node.kind is None or selector.tag.lower() != node.kind.lower())
    ):
        return False
    if selector.elementId is not None and selector.elementId != node.elementId:
        return False
    if not {_unescapeIdentifier(name) for name in selector.classes} <= node.classes:
        return False
    if not all(_matchAttribute(node.attributes, attribute) for attribute in selector.attributes):
        return False
    return all(_matchPseudo(node, pseudo) for pseudo in selector.pseudoClasses)


def _matchesChain(node: MatchNode, selector: Selector, pseudoElement: str | None = None) -> bool:
    if not _matchCompound(node, selector, pseudoElement=pseudoElement):
        return False
    if selector.left is None:
        return True
    left = selector.left
    relation = selector.combinator or " "
    if relation == ">":
        return node.parent is not None and _matchesChain(node.parent, left)
    if relation == "+":
        if not node.previousSiblings:
            return False
        return _matchesChain(node.previousSiblings[-1], left)
    if relation == "~":
        return any(_matchesChain(previous, left) for previous in reversed(node.previousSiblings))
    current = node.parent
    while current is not None:
        if _matchesChain(current, left):
            return True
        current = current.parent
    return False


# -- rules ------------------------------------------------------------------


@dataclass(frozen=True)
class Environment:
    """The user environment media queries can observe."""

    colorScheme: str = "light"
    reducedMotion: bool = False
    hover: bool = True
    pointer: str = "fine"
    resolution: float = 1.0
    colorDepth: int = 8
    monochrome: int = 0
    colorGamut: str = "srgb"
    dynamicRange: str = "standard"
    videoDynamicRange: str = "standard"
    prefersContrast: str = "no-preference"
    forcedColors: str = "none"
    prefersReducedTransparency: str = "no-preference"
    prefersReducedData: str = "no-preference"
    scripting: str = "enabled"
    update: str = "fast"
    overflowBlock: str = "scroll"
    overflowInline: str = "scroll"
    scan: str = "progressive"
    grid: int = 0
    mediaType: str = "screen"
    #: Platform values for CSS ``env()`` (``safe-area-inset-top``, ...), as
    #: pairs so the frozen environment stays hashable for style caches.
    platformEnv: frozenset[tuple[str, float]] = frozenset()

    def feature(self, name: str) -> str | None:
        """The value of a media feature, or ``None`` when unknown."""
        values: dict[str, str] = {
            "prefers-color-scheme": self.colorScheme,
            "prefers-reduced-motion": "reduce" if self.reducedMotion else "no-preference",
            "prefers-contrast": self.prefersContrast,
            "prefers-reduced-transparency": self.prefersReducedTransparency,
            "prefers-reduced-data": self.prefersReducedData,
            "forced-colors": self.forcedColors,
            "hover": "hover" if self.hover else "none",
            "any-hover": "hover" if self.hover else "none",
            "pointer": self.pointer,
            "any-pointer": self.pointer,
            "color-gamut": self.colorGamut,
            "dynamic-range": self.dynamicRange,
            "video-dynamic-range": self.videoDynamicRange,
            "scripting": self.scripting,
            "update": self.update,
            "overflow-block": self.overflowBlock,
            "overflow-inline": self.overflowInline,
            "scan": self.scan,
            "grid": str(self.grid),
        }
        return values.get(name)


@dataclass(frozen=True)
class ContainerQuery:
    """A parsed ``@container`` condition."""

    condition: Condition
    name: str | None = None


def _containerFeature(text: str) -> Condition | None:
    text = text.strip().lower()
    text = re.sub(r"\b(inline-size|inline)\b", "width", text)
    text = re.sub(r"\b(block-size|block)\b", "height", text)
    return _mediaFeature(text)


def parseContainerQuery(text: str) -> ContainerQuery | None:
    """Parse ``name (min-width: 400px) and (...)``."""
    text = text.strip().lower()
    if not text:
        return None
    name = None
    match = re.match(r"([a-z_][\w-]*)\s*(.*)", text)
    if match is not None and not text.startswith("("):
        name = match.group(1)
        text = match.group(2).strip()
    condition = None
    for token in re.findall(r"\([^)]*\)", text):
        feature = _containerFeature(token[1:-1])
        if feature is None:
            return None
        condition = (
            feature if condition is None else Condition("and", left=condition, right=feature)
        )
    if condition is None:
        return None
    return ContainerQuery(condition, name)


@dataclass(frozen=True)
class Condition:
    """A media or supports condition, evaluated against the viewport."""

    kind: str
    name: str = ""
    op: str = ""
    value: float | str = 0.0
    left: Condition | None = None
    right: Condition | None = None
    text: str = ""

    def test(self, viewport: Size, environment: Environment | None = None) -> bool:
        if self.kind == "and":
            return _test(self.left, viewport, environment) and _test(
                self.right, viewport, environment
            )
        if self.kind == "or":
            return _test(self.left, viewport, environment) or _test(
                self.right, viewport, environment
            )
        if self.kind == "not":
            return not _test(self.right, viewport, environment)
        if self.kind == "env":
            actual = environment.feature(self.name) if environment is not None else None
            if actual is None:
                return False
            expected = str(self.value)
            if not expected:
                return actual not in {"none", "no-preference"}
            return actual == expected
        if self.kind == "type":
            active = environment.mediaType if environment is not None else "screen"
            return self.name == "all" or self.name == active
        if self.kind == "decl":
            if not _isSupportedProperty(self.name):
                return False
            if not self.text:
                return True
            if not _isKnownValue(self.name, self.text):
                return False
            try:
                return styleFromMapping({self.name: self.text}) is not None
            except (TypeError, ValueError):
                return False
        if self.kind == "selector":
            return parseSelector(self.text) is not None
        if self.kind == "font-tech":
            return self.text.strip().lower() in _SUPPORTED_FONT_TECH
        if self.kind == "font-format":
            return self.text.strip().lower() in _SUPPORTED_FONT_FORMATS
        if self.kind == "orientation":
            landscape = viewport.width >= viewport.height
            return (self.name == "landscape") == landscape
        if self.kind == "feature":
            extent = _featureNumber(self.name, viewport, environment)
            if extent is None or not isinstance(self.value, (int, float)):
                return False
            if self.op == ">=":
                return extent >= self.value
            if self.op == "<=":
                return extent <= self.value
            if self.op == ">":
                return extent > self.value
            if self.op == "<":
                return extent < self.value
            return math.isclose(extent, self.value)
        return False


_SUPPORTED_FONT_TECH = frozenset(
    {"features-opentype", "features-truetype", "variations", "palettes", "incremental"}
)
_SUPPORTED_FONT_FORMATS = frozenset(
    {
        "opentype",
        "truetype",
        "ttf",
        "otf",
        "collection",
        "ttc",
        "woff",
        "woff2",
        "embedded-opentype",
    }
)

_NUMERIC_MEDIA_FEATURES = frozenset(
    {
        "width",
        "height",
        "device-width",
        "device-height",
        "aspect-ratio",
        "device-aspect-ratio",
        "resolution",
        "color",
        "color-index",
        "monochrome",
        "grid",
        "horizontal-viewport-segments",
        "vertical-viewport-segments",
    }
)


def _featureNumber(name: str, viewport: Size, environment: Environment | None) -> float | None:
    """The numeric value of a media feature, or ``None``."""
    if name == "width":
        return viewport.width
    if name == "height":
        return viewport.height
    if name == "device-width":
        return viewport.width
    if name == "device-height":
        return viewport.height
    if name in ("aspect-ratio", "device-aspect-ratio"):
        return viewport.width / viewport.height if viewport.height else None
    if name == "resolution":
        return environment.resolution if environment is not None else 1.0
    if name == "color":
        return float(environment.colorDepth) if environment is not None else 8.0
    if name == "monochrome":
        return float(environment.monochrome) if environment is not None else 0.0
    if name == "grid":
        return float(environment.grid) if environment is not None else 0.0
    if name == "color-index":
        return 0.0
    if name in ("horizontal-viewport-segments", "vertical-viewport-segments"):
        return 1.0
    return None


def _mediaLength(text: str) -> float | None:
    match = re.fullmatch(r"\s*(-?[\d.]+)\s*(px|em|rem|dppx|dpi|dpcm)?\s*", text.lower())
    if match is None:
        return None
    number = float(match.group(1))
    unit = match.group(2)
    if unit in ("em", "rem"):
        return number * 16
    if unit == "dpi":
        return number / 96
    if unit == "dpcm":
        return number / 96 * 2.54
    if unit == "dppx":
        return number
    return number


def _ratioValue(text: str) -> float | None:
    text = text.strip()
    if "/" in text:
        left, _, right = text.partition("/")
        with contextlib.suppress(ValueError):
            denominator = float(right)
            if denominator:
                return float(left) / denominator
        return None
    return _mediaLength(text)


def _test(
    condition: Condition | None,
    viewport: Size,
    environment: Environment | None = None,
) -> bool:
    return condition is not None and condition.test(viewport, environment)


_KNOWN_KEYWORD_VALUES: dict[str, frozenset[str]] = {
    "display": frozenset(
        {
            "none",
            "block",
            "inline",
            "inline-block",
            "flex",
            "inline-flex",
            "grid",
            "inline-grid",
            "contents",
            "flow-root",
            "list-item",
            "table",
            "inline-table",
            "table-row",
            "table-cell",
            "table-caption",
            "table-row-group",
            "table-header-group",
            "table-footer-group",
            "ruby",
            "math",
        }
    ),
}


def _isKnownValue(name: str, value: str) -> bool:
    """Best-effort value validation for @supports declarations."""
    prop = STYLE_ALIASES.get(name, name)
    allowed = _KNOWN_KEYWORD_VALUES.get(prop)
    if allowed is None:
        return True
    return value.strip().lower() in allowed


def _isSupportedProperty(name: str) -> bool:
    return (
        name in STYLE_FIELDS
        or name in STYLE_ALIASES
        or name in _SHORTHAND_FIELDS
        or name in _SHORTHAND_INPUT_KEYS
    )


def _combine(outer: Condition | None, inner: Condition | None) -> Condition | None:
    if outer is None:
        return inner
    if inner is None:
        return outer
    return Condition("and", left=outer, right=inner)


_ENVIRONMENT_FEATURES = {
    "prefers-color-scheme",
    "prefers-reduced-motion",
    "prefers-contrast",
    "prefers-reduced-transparency",
    "prefers-reduced-data",
    "forced-colors",
    "hover",
    "any-hover",
    "pointer",
    "any-pointer",
    "color-gamut",
    "dynamic-range",
    "video-dynamic-range",
    "scripting",
    "update",
    "overflow-block",
    "overflow-inline",
    "scan",
    "grid",
}


_MEDIA_TYPES = frozenset(
    {
        "all",
        "screen",
        "print",
        "speech",
        "tv",
        "handheld",
        "projection",
        "tty",
        "braille",
        "embossed",
        "aural",
    }
)


def _featureNumberFromText(text: str) -> float | None:
    ratio = _ratioValue(text)
    if ratio is not None:
        return ratio
    return _mediaLength(text)


def _featureCondition(name: str, op: str, valueText: str) -> Condition | None:
    name = name.strip().lower()
    if name.startswith("min-"):
        name, op = name[4:], ">="
    elif name.startswith("max-"):
        name, op = name[4:], "<="
    if name in ("width", "height", "device-width", "device-height"):
        number = _mediaLength(valueText)
    elif name in ("aspect-ratio", "device-aspect-ratio"):
        number = _ratioValue(valueText)
    elif name in ("resolution", "color", "color-index", "monochrome", "grid"):
        number = _featureNumberFromText(valueText)
    elif name in (
        "horizontal-viewport-segments",
        "vertical-viewport-segments",
    ):
        number = _mediaLength(valueText)
    else:
        number = None
    if number is None:
        return None
    return Condition("feature", name=name, op=op, value=number)


def _mediaFeature(text: str) -> Condition | None:
    text = text.strip().lower()
    if not text:
        return None
    if ":" in text and not re.search(r"[<>=]", text.split(":", 1)[0]):
        name, _, valueText = text.partition(":")
        name = name.strip()
        valueText = valueText.strip()
        if name in _ENVIRONMENT_FEATURES:
            return Condition("env", name=name, value=valueText)
        if name == "orientation" and valueText in {"landscape", "portrait"}:
            return Condition("orientation", name=valueText)
        return _featureCondition(name, "=", valueText)
    # Range syntax: (400px <= width <= 800px), (width >= 400px), (400px < width).
    chained = re.fullmatch(r"(.+?)\s*(<=|<)\s*([a-z-]+)\s*(<=|<)\s*(.+)", text)
    if chained:
        low, lowOp, name, highOp, high = chained.groups()
        lowCondition = _featureCondition(name, ">" if lowOp == "<" else ">=", low)
        highCondition = _featureCondition(name, "<" if highOp == "<" else "<=", high)
        if lowCondition is None or highCondition is None:
            return None
        return Condition("and", left=lowCondition, right=highCondition)
    ranged = re.fullmatch(r"([a-z-]+)\s*(<=|>=|<|>|=)\s*(.+)", text)
    if ranged:
        name, op, valueText = ranged.groups()
        return _featureCondition(name, op, valueText)
    reversedRange = re.fullmatch(r"(.+?)\s*(<=|>=|<|>|=)\s*([a-z-]+)", text)
    if reversedRange:
        valueText, op, name = reversedRange.groups()
        flipped = {"<": ">", "<=": ">=", ">": "<", ">=": "<=", "=": "="}[op]
        return _featureCondition(name, flipped, valueText)
    if text in _ENVIRONMENT_FEATURES:
        return Condition("env", name=text, value="")
    if text in _NUMERIC_MEDIA_FEATURES:
        return Condition("feature", name=text, op=">", value=0)
    return None


def _parseMediaCondition(text: str) -> Condition | None:
    text = text.strip().lower()
    if not text:
        return None
    if text.startswith("not "):
        inner = _parseMediaCondition(text[4:])
        return Condition("not", right=inner) if inner is not None else None
    if text.startswith("only "):
        return _parseMediaCondition(text[5:])
    split = _splitLogical(text)
    if split is not None:
        leftText, op, rightText = split
        left = _parseMediaCondition(leftText)
        right = _parseMediaCondition(rightText)
        if left is None or right is None:
            return None
        return Condition(op, left=left, right=right)
    if text.startswith("(") and text.endswith(")"):
        innerText = text[1:-1].strip()
        feature = _mediaFeature(innerText)
        if feature is not None:
            return feature
        return _parseMediaCondition(innerText)
    typeMatch = re.match(r"([a-z]+)\b", text)
    if typeMatch is not None and typeMatch.group(1) in _MEDIA_TYPES:
        condition = Condition("type", name=typeMatch.group(1))
        rest = text[typeMatch.end() :].strip()
        if not rest:
            return condition
        if rest.startswith("and "):
            restCondition = _parseMediaCondition(rest[4:])
            if restCondition is None:
                return None
            return Condition("and", left=condition, right=restCondition)
        return None
    return None


def parseMediaQuery(text: str) -> Condition | None:
    """Parse a media query list into a condition, or ``None`` if unsupported."""
    alternatives: list[Condition] = []
    for chunk in _splitSelectorList(text):
        condition = _parseMediaCondition(chunk)
        if condition is None:
            return None
        alternatives.append(condition)
    if not alternatives:
        return None
    result = alternatives[0]
    for alternative in alternatives[1:]:
        result = Condition("or", left=result, right=alternative)
    return result


def _splitLogical(text: str) -> tuple[str, str, str] | None:
    depth = 0
    index = 0
    while index < len(text):
        char = text[index]
        if char == "(":
            depth += 1
        elif char == ")":
            depth = max(depth - 1, 0)
        elif depth == 0:
            for op in ("and", "or"):
                word = f" {op} "
                if text.startswith(word, index):
                    return text[:index], op, text[index + len(word) :]
        index += 1
    return None


def parseSupportsCondition(text: str) -> Condition | None:
    """Parse an @supports condition against the properties Ruo knows."""
    text = text.strip()
    if not text:
        return None
    if text.lower().startswith("not "):
        negated = parseSupportsCondition(text[4:])
        return Condition("not", right=negated) if negated is not None else None
    split = _splitLogical(text)
    if split is not None:
        leftText, op, rightText = split
        left = parseSupportsCondition(leftText)
        right = parseSupportsCondition(rightText)
        if left is None or right is None:
            return None
        return Condition(op, left=left, right=right)
    function = re.match(r"([a-z-]+)\((.*)\)$", text, re.DOTALL)
    if function is not None:
        name, argument = function.group(1).lower(), function.group(2).strip()
        if name == "selector":
            return Condition("selector", text=argument) if argument else None
        if name in ("font-tech", "font-format"):
            return Condition(name, text=argument) if argument else None
        return None
    if text.startswith("(") and text.endswith(")"):
        inside = text[1:-1].strip()
        if ":" in inside:
            name, _, value = inside.partition(":")
            return Condition("decl", name=name.strip().lower(), text=value.strip())
        return parseSupportsCondition(inside)
    return None


@dataclass(frozen=True)
class Keyframe:
    """Declarations at one offset of an animation."""

    offset: float
    declarations: Mapping[str, str]


@dataclass(frozen=True)
class Keyframes:
    """A parsed ``@keyframes`` block."""

    name: str
    frames: tuple[Keyframe, ...]


@dataclass(frozen=True)
class CSSRule:
    selector: Selector
    declarations: Mapping[str, str]
    order: int
    important: frozenset[str] = frozenset()
    media: Condition | None = None
    supports: Condition | None = None
    containers: tuple[ContainerQuery, ...] = ()
    layerOrder: int | None = None
    scopeStart: Selector | None = None
    scopeEnd: Selector | None = None
    starting: bool = False

    @property
    def specificity(self) -> tuple[int, int, int]:
        return self.selector.specificity

    def matches(
        self,
        kind: str | None,
        elementId: str | None,
        classes: frozenset[str],
        *,
        matchNode: MatchNode | None = None,
        pseudoElement: str | None = None,
    ) -> bool:
        return self.selector.matches(
            kind,
            elementId,
            classes,
            node=matchNode,
            pseudoElement=pseudoElement,
        )


def _matchingBrace(text: str, start: int) -> int:
    """Index of the ``}`` closing the ``{`` at *start*."""
    depth = 1
    index = start + 1
    while depth:
        openIndex = text.find("{", index)
        closeIndex = text.find("}", index)
        if closeIndex == -1:
            return len(text) - 1
        if openIndex != -1 and openIndex < closeIndex:
            depth += 1
            index = openIndex + 1
        else:
            depth -= 1
            index = closeIndex + 1
    return index - 1


def _addDeclaration(declarations: dict[str, str], important: set[str], chunk: str) -> None:
    if ":" not in chunk:
        return
    name, _, value = chunk.partition(":")
    name = name.strip()
    value = value.strip()
    if not name or not value:
        return
    if value.lower().endswith("!important"):
        important.add(name)
        value = value[: -len("!important")].strip()
    declarations[name] = value


def parseDeclarations(body: str) -> tuple[dict[str, str], set[str]]:
    """Parse ``a: b; c: d`` into declarations and the important names."""
    declarations: dict[str, str] = {}
    important: set[str] = set()
    depth = 0
    current = ""
    for char in body:
        if char == "(":
            depth += 1
        elif char == ")":
            depth = max(depth - 1, 0)
        if char == ";" and depth == 0:
            _addDeclaration(declarations, important, current)
            current = ""
            continue
        current += char
    _addDeclaration(declarations, important, current)
    return declarations, important


def parseCss(text: str) -> list[CSSRule]:
    """Parse CSS text into rules, including @media and @supports blocks."""
    return parseCssDocument(text)[0]


@dataclass(frozen=True)
class CSSDocument:
    """Everything parsed from one CSS source."""

    rules: tuple[CSSRule, ...] = ()
    keyframes: Mapping[str, Keyframes] = field(default_factory=dict)
    properties: Mapping[str, RegisteredProperty] = field(default_factory=dict)
    fontFaces: tuple[FontFace, ...] = ()
    pages: tuple[PageRule, ...] = ()
    counterStyles: Mapping[str, CounterStyle] = field(default_factory=dict)
    startingRules: tuple[CSSRule, ...] = ()
    imports: tuple[str, ...] = ()
    viewTransitions: tuple[ViewTransitionRule, ...] = ()
    scrollTimelines: Mapping[str, Timeline] = field(default_factory=dict)
    viewTimelines: Mapping[str, Timeline] = field(default_factory=dict)
    positionTries: Mapping[str, PositionTry] = field(default_factory=dict)
    fontFeatureValues: Mapping[str, Any] = field(default_factory=dict)


def _splitNestedBody(body: str) -> tuple[str, list[tuple[str, str]]]:
    """Separate top-level declarations from nested ``selector { ... }`` rules."""
    declarations: list[str] = []
    nested: list[tuple[str, str]] = []
    index = 0
    while index < len(body):
        brace = body.find("{", index)
        semicolon = body.find(";", index)
        if brace == -1:
            declarations.append(body[index:])
            break
        if semicolon != -1 and semicolon < brace:
            declarations.append(body[index : semicolon + 1])
            index = semicolon + 1
            continue
        prelude = body[index:brace].strip()
        end = _matchingBrace(body, brace)
        nested.append((prelude, body[brace + 1 : end]))
        index = end + 1
    return "".join(declarations), nested


def _combineSelectors(parent: str, nested: str) -> str:
    """Resolve CSS nesting: ``&`` is replaced, otherwise descendant."""
    combined: list[str] = []
    for parentSelector in _splitSelectorList(parent):
        for childSelector in _splitSelectorList(nested):
            if "&" in childSelector:
                combined.append(childSelector.replace("&", parentSelector))
            else:
                combined.append(f"{parentSelector} {childSelector}")
    return ", ".join(combined)


_FLATTEN_AT_RULES = {
    "@media",
    "@supports",
    "@container",
    "@layer",
    "@scope",
    "@starting-style",
}


def _flattenNesting(text: str) -> str:
    """Rewrite nested CSS rules into top-level rules before parsing."""
    output: list[str] = []
    index = 0
    while index < len(text):
        brace = text.find("{", index)
        if brace == -1:
            output.append(text[index:])
            break
        prelude = text[index:brace].strip()
        end = _matchingBrace(text, brace)
        body = text[brace + 1 : end]
        if prelude.startswith("@"):
            name = prelude.split()[0].split("(")[0].lower()
            if name in _FLATTEN_AT_RULES:
                output.append(f"{prelude} {{ {_flattenNesting(body)} }}")
            else:
                output.append(f"{prelude} {{ {body} }}")
        else:
            declarations, nested = _splitNestedBody(body)
            if declarations.strip():
                output.append(f"{prelude} {{ {declarations} }}")
            for nestedPrelude, nestedBody in nested:
                if nestedPrelude.startswith("@"):
                    inner = _flattenNesting(f"{prelude} {{ {nestedBody} }}")
                    output.append(f"{nestedPrelude} {{ {inner} }}")
                else:
                    combined = _combineSelectors(prelude, nestedPrelude)
                    flattened = _flattenNesting(nestedBody)
                    output.append(f"{combined} {{ {flattened} }}")
        index = end + 1
    return "\n".join(output)


def parseCssFull(text: str, base: Any = None) -> CSSDocument:
    """Parse CSS text, following ``@import`` relative to *base* when given."""
    text = re.sub(r"/\*.*?\*/", "", text, flags=re.S)
    text = _flattenNesting(text)
    state = _ParseState(base=base)
    rules = _parseRules(text, None, None, (), (), state)
    return CSSDocument(
        rules=tuple(rules),
        keyframes=dict(state.keyframes),
        properties=dict(state.properties),
        fontFaces=tuple(state.fontFaces),
        pages=tuple(state.pages),
        counterStyles=dict(state.counterStyles),
        startingRules=tuple(state.startingRules),
        imports=tuple(state.imports),
        viewTransitions=tuple(state.viewTransitions),
        scrollTimelines=dict(state.scrollTimelines),
        viewTimelines=dict(state.viewTimelines),
        positionTries=dict(state.positionTries),
        fontFeatureValues=dict(state.fontFeatureValues),
    )


def parseCssDocument(text: str) -> tuple[list[CSSRule], dict[str, Keyframes]]:
    """Parse CSS text into rules and ``@keyframes`` definitions."""
    document = parseCssFull(text)
    return list(document.rules), dict(document.keyframes)


def _keyframeOffset(text: str) -> float | None:
    value = text.strip().lower()
    if value == "from":
        return 0.0
    if value == "to":
        return 1.0
    if value.endswith("%"):
        with contextlib.suppress(ValueError):
            return max(0.0, min(float(value[:-1]) / 100, 1.0))
    return None


def _parseKeyframes(name: str, body: str) -> Keyframes | None:
    frames: list[Keyframe] = []
    index = 0
    while index < len(body):
        brace = body.find("{", index)
        if brace == -1:
            break
        offsetText = body[index:brace].strip()
        end = _matchingBrace(body, brace)
        declarations, _important = parseDeclarations(body[brace + 1 : end])
        index = end + 1
        if not declarations:
            continue
        for part in offsetText.split(","):
            offset = _keyframeOffset(part)
            if offset is not None:
                frames.append(Keyframe(offset, dict(declarations)))
    if not frames:
        return None
    frames.sort(key=lambda frame: frame.offset)
    return Keyframes(name, tuple(frames))


@dataclass(frozen=True)
class RegisteredProperty:
    """A CSS ``@property`` registration."""

    name: str
    syntax: str = "*"
    inherits: bool = True
    initialValue: str | None = None


@dataclass(frozen=True)
class FontFace:
    """One ``@font-face`` descriptor block."""

    descriptors: Mapping[str, str]


@dataclass(frozen=True)
class PageRule:
    """One ``@page`` block."""

    selector: str
    declarations: Mapping[str, str]


@dataclass(frozen=True)
class CounterStyle:
    """One ``@counter-style`` definition."""

    name: str
    descriptors: Mapping[str, str]


@dataclass(frozen=True)
class ViewTransitionRule:
    """One ``@view-transition`` block."""

    selector: str
    descriptors: Mapping[str, str]


@dataclass(frozen=True)
class Timeline:
    """A ``@scroll-timeline`` or ``@view-timeline`` definition."""

    kind: str
    name: str
    descriptors: Mapping[str, str]


@dataclass(frozen=True)
class PositionTry:
    """One ``@position-try`` definition."""

    name: str
    declarations: Mapping[str, str]


@dataclass
class _ParseState:
    """Mutable state shared while parsing one stylesheet."""

    counter: int = 0
    keyframes: dict[str, Keyframes] = field(default_factory=dict)
    layers: dict[tuple[str, ...], int] = field(default_factory=dict)
    properties: dict[str, RegisteredProperty] = field(default_factory=dict)
    fontFaces: list[FontFace] = field(default_factory=list)
    pages: list[PageRule] = field(default_factory=list)
    counterStyles: dict[str, CounterStyle] = field(default_factory=dict)
    startingRules: list[CSSRule] = field(default_factory=list)
    imports: list[str] = field(default_factory=list)
    viewTransitions: list[ViewTransitionRule] = field(default_factory=list)
    scrollTimelines: dict[str, Timeline] = field(default_factory=dict)
    viewTimelines: dict[str, Timeline] = field(default_factory=dict)
    positionTries: dict[str, PositionTry] = field(default_factory=dict)
    fontFeatureValues: dict[str, dict[str, dict[str, Any]]] = field(default_factory=dict)
    base: Any = None
    depth: int = 0
    seen: set[str] = field(default_factory=set)
    budget: int = 4_000_000

    def layer(self, path: tuple[str, ...]) -> int:
        if path not in self.layers:
            self.layers[path] = len(self.layers)
        return self.layers[path]


def _layerKey(rule: CSSRule, important: bool) -> tuple[int, int]:
    """Cascade priority of a rule's layer (ascending, last wins)."""
    rank = rule.layerOrder
    if important:
        # Important reverses the layer order and beats unlayered styles.
        return (1, -rank) if rank is not None else (0, 0)
    return (0, rank) if rank is not None else (1, 0)


def _importTarget(statement: str) -> tuple[str, str] | None:
    """(url, media text) of an ``@import`` statement."""
    rest = statement[len("@import") :].strip()
    if not rest:
        return None
    if rest.lower().startswith("url("):
        end = rest.find(")")
        if end == -1:
            return None
        url = rest[4:end].strip().strip("'\"")
        return url, rest[end + 1 :].strip()
    match = re.match(r"(['\"])(.*?)\1(.*)$", rest, re.DOTALL)
    if match is None:
        return None
    return match.group(2), match.group(3).strip()


_cssModules: dict[str, Callable[[], str]] = {}


def registerCssModule(name: str, source: Callable[[], str]) -> None:
    """Make ``@import "<name>"`` expand to *source()*'s CSS."""
    _cssModules[name] = source


def cssModuleSource(name: str) -> str | None:
    """The CSS behind an ``@import`` module name, or ``None``.

    ``tailwindcss`` resolves to the ruo-tailwindcss package when installed:
    Ruo expands the utilities it renders with no build step.
    """
    provider = _cssModules.get(name)
    if provider is not None:
        return provider()
    if name in ("tailwindcss", "tailwind"):
        try:
            import ruo_tailwindcss
        except ImportError:
            return None
        return str(ruo_tailwindcss.css())
    return None


def _loadImport(statement: str, media: Condition | None, state: _ParseState) -> list[CSSRule]:
    target = _importTarget(statement)
    if target is None:
        return []
    url, mediaText = target
    state.imports.append(url)
    importMedia = parseMediaQuery(mediaText) if mediaText else None
    combined = _combine(media, importMedia)
    if state.depth >= 8 or state.budget <= 0:
        return []
    if not re.match(r"^[a-z]+://", url, re.IGNORECASE) and not url.startswith("//"):
        # Module imports (tailwindcss) need no file base.
        moduleCss = cssModuleSource(url)
        if moduleCss is not None:
            if len(moduleCss) > state.budget:
                moduleCss = moduleCss[: state.budget]
            state.budget -= len(moduleCss)
            state.depth += 1
            try:
                return _parseRules(moduleCss, None, None, (), (), state)
            finally:
                state.depth -= 1
    if state.base is None:
        return []
    from pathlib import Path

    base = Path(state.base)
    directory = base if base.is_dir() else base.parent
    path = (directory / url).resolve()
    key = str(path)
    if key in state.seen or not path.is_file():
        return []
    try:
        source = path.read_text(encoding="utf-8", errors="replace")
    except OSError:
        return []
    if len(source) > state.budget:
        source = source[: state.budget]
    state.budget -= len(source)
    state.seen.add(key)
    state.depth += 1
    try:
        return _parseRules(
            re.sub(r"/\*.*?\*/", "", source, flags=re.S),
            combined,
            None,
            (),
            (),
            state,
        )
    finally:
        state.depth -= 1


def _parseRules(
    text: str,
    media: Condition | None,
    supports: Condition | None,
    containers: tuple[ContainerQuery, ...],
    layerPath: tuple[str, ...],
    state: _ParseState,
    scopeStart: Selector | None = None,
    scopeEnd: Selector | None = None,
    starting: bool = False,
) -> list[CSSRule]:
    rules: list[CSSRule] = []
    index = 0
    while index < len(text):
        brace = text.find("{", index)
        semicolon = text.find(";", index)
        if semicolon != -1 and (brace == -1 or semicolon < brace):
            statement = text[index:semicolon].strip()
            index = semicolon + 1
            lowerStatement = statement.lower()
            if lowerStatement.startswith("@layer"):
                for part in statement[6:].split(","):
                    name = part.strip().lower()
                    if name:
                        state.layer(tuple(token for token in name.split(".") if token))
            elif lowerStatement.startswith("@import"):
                rules.extend(_loadImport(statement, media, state))
            continue
        if brace == -1:
            break
        prelude = text[index:brace].strip()
        end = _matchingBrace(text, brace)
        body = text[brace + 1 : end]
        index = end + 1
        if prelude.startswith("@"):
            name, _, conditionText = prelude[1:].partition(" ")
            name = name.strip().lower()
            nestedMedia = media
            nestedSupports = supports
            nestedContainers = containers
            nestedLayer = layerPath
            nestedScopeStart = scopeStart
            nestedScopeEnd = scopeEnd
            nestedStarting = starting
            if name in ("keyframes", "-webkit-keyframes"):
                parsed = _parseKeyframes(conditionText.strip(), body)
                if parsed is not None:
                    state.keyframes[parsed.name] = parsed
                continue
            if name == "media":
                condition = parseMediaQuery(conditionText)
                if condition is None:
                    continue
                nestedMedia = _combine(media, condition)
            elif name == "supports":
                condition = parseSupportsCondition(conditionText)
                if condition is None:
                    continue
                nestedSupports = _combine(supports, condition)
            elif name == "container":
                query = parseContainerQuery(conditionText)
                if query is None:
                    continue
                nestedContainers = (*containers, query)
            elif name == "layer":
                layerName = conditionText.strip().lower()
                if layerName:
                    nestedLayer = layerPath + tuple(
                        token for token in layerName.split(".") if token
                    )
                else:
                    nestedLayer = (*layerPath, f"#anonymous{len(state.layers)}")
                state.layer(nestedLayer)
            elif name == "scope":
                nestedScopeStart, nestedScopeEnd = _parseScopePrelude(conditionText)
            elif name == "starting-style":
                nestedStarting = True
            elif name == "font-face":
                declarations, _important = parseDeclarations(body)
                state.fontFaces.append(FontFace(dict(declarations)))
                continue
            elif name == "page":
                declarations, _important = parseDeclarations(body)
                state.pages.append(PageRule(conditionText.strip(), dict(declarations)))
                continue
            elif name == "property":
                declarations, _important = parseDeclarations(body)
                propertyName = conditionText.strip()
                if propertyName:
                    state.properties[propertyName] = RegisteredProperty(
                        name=propertyName,
                        syntax=declarations.get("syntax", "*"),
                        inherits=declarations.get("inherits", "true").strip().lower() != "false",
                        initialValue=declarations.get("initial-value"),
                    )
                continue
            elif name == "counter-style":
                declarations, _important = parseDeclarations(body)
                counterName = conditionText.strip()
                if counterName:
                    state.counterStyles[counterName] = CounterStyle(counterName, dict(declarations))
                continue
            elif name == "view-transition":
                declarations, _important = parseDeclarations(body)
                state.viewTransitions.append(
                    ViewTransitionRule(conditionText.strip(), dict(declarations))
                )
                continue
            elif name in ("scroll-timeline", "view-timeline"):
                declarations, _important = parseDeclarations(body)
                timelineName = conditionText.strip()
                timeline = Timeline(
                    "scroll" if name == "scroll-timeline" else "view",
                    timelineName,
                    dict(declarations),
                )
                if name == "scroll-timeline":
                    state.scrollTimelines[timelineName] = timeline
                else:
                    state.viewTimelines[timelineName] = timeline
                continue
            elif name == "position-try":
                declarations, _important = parseDeclarations(body)
                tryName = conditionText.strip()
                if tryName:
                    state.positionTries[tryName] = PositionTry(tryName, dict(declarations))
                continue
            elif name == "font-feature-values":
                familyName = conditionText.strip().strip("'\"").lower()
                if familyName:
                    values = _parseFontFeatureValues(body)
                    existing = state.fontFeatureValues.setdefault(familyName, {})
                    for featureKind, entries in values.items():
                        existing.setdefault(featureKind, {}).update(entries)
                continue
            else:
                continue
            rules.extend(
                _parseRules(
                    body,
                    nestedMedia,
                    nestedSupports,
                    nestedContainers,
                    nestedLayer,
                    state,
                    nestedScopeStart,
                    nestedScopeEnd,
                    nestedStarting,
                )
            )
            continue
        declarations, important = parseDeclarations(body)
        if not declarations:
            continue
        for part in _splitSelectorList(prelude):
            selector = parseSelector(part)
            if selector is None:
                continue
            rule = CSSRule(
                selector=selector,
                declarations=dict(declarations),
                order=state.counter,
                important=frozenset(important),
                media=media,
                supports=supports,
                containers=containers,
                layerOrder=state.layers.get(layerPath),
                scopeStart=scopeStart,
                scopeEnd=scopeEnd,
                starting=starting,
            )
            rules.append(rule)
            if starting:
                state.startingRules.append(rule)
            state.counter += 1
    return rules


def _parseFontFeatureValues(body: str) -> dict[str, dict[str, str]]:
    """Nested ``@styleset { name: value; }`` blocks of ``@font-feature-values``."""
    values: dict[str, dict[str, str]] = {}
    index = 0
    while index < len(body):
        match = re.search(r"@([\w-]+)\s*\{", body[index:])
        if match is None:
            break
        brace = index + match.end() - 1
        end = _matchingBrace(body, brace)
        declarations, _important = parseDeclarations(body[brace + 1 : end])
        kind = match.group(1).lower()
        values.setdefault(kind, {}).update(
            {name.strip(): value.strip() for name, value in declarations.items()}
        )
        index = end + 1
    return values


def _parseScopePrelude(text: str) -> tuple[Selector | None, Selector | None]:
    """Scope start and end selectors from ``(.root) to (.limit)``."""
    text = text.strip()
    if not text:
        return None, None
    startText = text
    endText = ""
    match = re.search(r"\bto\s*\(", text)
    if match is not None:
        startText = text[: match.start()].strip()
        endText = text[match.end() :]
        endText = endText.rsplit(")", 1)[0] if ")" in endText else endText
    startText = startText.strip()
    if startText.startswith("(") and startText.endswith(")"):
        startText = startText[1:-1].strip()
    start = parseSelector(startText) if startText else None
    end = parseSelector(endText.strip()) if endText.strip() else None
    return start, end


_UTILITY_RULE = re.compile(r"\.([A-Za-z_][\w-]*)\s*\{([^{}]*)\}")
_APPLY_RULE = re.compile(r"@apply\s+([^;{}]+);")


def _expandApply(text: str) -> str:
    """Expand simple `@apply` using utilities in the same stylesheet."""
    utilities = {match.group(1): match.group(2).strip() for match in _UTILITY_RULE.finditer(text)}

    def replace(match: re.Match[str]) -> str:
        names = match.group(1).split()
        if not all(name in utilities for name in names):
            return match.group(0)
        return "\n".join(utilities[name] for name in names)

    return _APPLY_RULE.sub(replace, text)


_globalStylesheets: list[StyleSheet] = []


_globalCss: list[str] = []


def registerGlobalStylesheet(sheet: StyleSheet, css: str | None = None) -> None:
    """Add a stylesheet imported for its side effect (``import "x.css"``).

    *css* keeps the source text, which the web backend serves to the browser
    (module imports expanded) so the browser applies the real cascade.
    """
    if sheet not in _globalStylesheets:
        _globalStylesheets.append(sheet)
    if css:
        _globalCss.append(css)


def globalCss() -> str:
    """The source CSS of the imported stylesheets, concatenated."""
    return "\n".join(_globalCss)


def expandCssImports(text: str, base: str | None = None, depth: int = 0) -> str:
    """Inline ``@import`` statements: modules (tailwindcss) and local files."""
    if depth > 8:
        return text

    def replace(match: re.Match[str]) -> str:
        url = match.group(1) or match.group(2)
        if url is None:
            return match.group(0)
        moduleCss = cssModuleSource(url)
        if moduleCss is not None:
            return expandCssImports(moduleCss, base, depth + 1)
        if base is not None and not re.match(r"^[a-z]+://", url, re.IGNORECASE):
            path = (Path(base) / url).resolve()
            if path.is_file():
                return expandCssImports(
                    path.read_text(encoding="utf-8"), str(path.parent), depth + 1
                )
        return match.group(0)

    return re.sub(
        r"@import\s+(?:url\(\s*)?[\"']([^\"']+)[\"']\s*\)?\s*;",
        replace,
        text,
    )


def globalStylesheets() -> tuple[StyleSheet, ...]:
    """The stylesheets registered by static CSS imports, in import order."""
    return tuple(_globalStylesheets)


def clearGlobalStylesheets() -> None:
    """Forget the registered stylesheets (tests and full reloads)."""
    _globalStylesheets.clear()
    _globalCss.clear()


def combinedStylesheet(sheet: StyleSheet | None = None) -> StyleSheet:
    """*sheet* merged with every globally imported stylesheet."""
    sheets = [item for item in ([sheet] if sheet is not None else []) + list(_globalStylesheets)]
    if not sheets:
        return StyleSheet(classes={})
    if len(sheets) == 1:
        return sheets[0]
    fields = StyleSheet.__dataclass_fields__
    values: dict[str, Any] = {}
    for name in fields:
        parts = [getattr(item, name) for item in sheets if getattr(item, name) is not None]
        if not parts:
            values[name] = (
                []
                if name
                in ("rules", "fontFaces", "pages", "startingRules", "viewTransitions", "imports")
                else {}
            )
        elif isinstance(parts[0], tuple):
            values[name] = tuple(part for item in parts for part in item)
        else:
            merged: dict[Any, Any] = {}
            for part in parts:
                merged.update(part)
            values[name] = merged
    if values.get("imports"):
        values["imports"] = tuple(dict.fromkeys(values["imports"]))
    return StyleSheet(**values)


def stylesheetFromCss(text: str, base: Any = None) -> StyleSheet:
    """Build a ``StyleSheet`` holding the parsed rules and at-rule metadata."""
    document = parseCssFull(_expandApply(text), base=base)
    return StyleSheet(
        classes={},
        rules=document.rules,
        keyframes=document.keyframes,
        properties=document.properties,
        fontFaces=document.fontFaces,
        pages=document.pages,
        counterStyles=document.counterStyles,
        startingRules=document.startingRules,
        imports=document.imports,
        viewTransitions=document.viewTransitions,
        scrollTimelines=document.scrollTimelines,
        viewTimelines=document.viewTimelines,
        positionTries=document.positionTries,
        fontFeatureValues=document.fontFeatureValues,
    )


# -- cascade ----------------------------------------------------------------


_VARIABLE = re.compile(r"var\(\s*(--[\w-]+)\s*(?:,\s*([^)]*))?\)")


def _substituteVariables(value: str, variables: Mapping[str, str], depth: int = 0) -> str:
    if depth > 8 or "var(" not in value:
        return value

    def replace(match: re.Match[str]) -> str:
        return variables.get(match.group(1), match.group(2) or "")

    return _substituteVariables(_VARIABLE.sub(replace, value), variables, depth + 1)


#: Tailwind state variant -> the selector suffix it adds.
_VARIANT_STATES = {
    "hover": ":hover",
    "focus": ":focus",
    "focus-visible": ":focus-visible",
    "focus-within": ":focus-within",
    "active": ":active",
    "visited": ":visited",
    "disabled": ":disabled",
    "enabled": ":enabled",
    "checked": ":checked",
    "required": ":required",
    "invalid": ":invalid",
    "read-only": ":read-only",
    "empty": ":empty",
    "first": ":first-child",
    "last": ":last-child",
    "only": ":only-child",
    "odd": ":nth-child(odd)",
    "even": ":nth-child(even)",
    "placeholder": "::placeholder",
    "before": "::before",
    "after": "::after",
    "selection": "::selection",
    "marker": "::marker",
}


class _RuleIndex:
    """Rules grouped by the selector part that filters them out fastest."""

    __slots__ = ("byClass", "byId", "byTag", "hasContainers", "universal", "variants")

    def __init__(self, rules: tuple[CSSRule, ...]) -> None:
        self.byClass: dict[str, list[CSSRule]] = {}
        self.byId: dict[str, list[CSSRule]] = {}
        self.byTag: dict[str, list[CSSRule]] = {}
        self.universal: list[CSSRule] = []
        self.variants: dict[str, list[CSSRule]] = {}
        self.hasContainers = False
        for rule in rules:
            if rule.containers:
                self.hasContainers = True
            selector = rule.selector
            if selector.classes:
                # Any class of a compound selector is a valid bucket: the full
                # ``matches`` check still verifies the remaining classes.
                self.byClass.setdefault(
                    min(_unescapeIdentifier(name) for name in selector.classes), []
                ).append(rule)
            elif selector.elementId is not None:
                self.byId.setdefault(selector.elementId, []).append(rule)
            elif selector.tag is not None:
                self.byTag.setdefault(selector.tag.lower(), []).append(rule)
            else:
                self.universal.append(rule)

    def candidates(
        self, kind: str | None, elementId: str | None, classes: frozenset[str]
    ) -> list[CSSRule]:
        found = list(self.universal)
        if kind is not None:
            found.extend(self.byTag.get(kind.lower(), ()))
        if elementId is not None:
            found.extend(self.byId.get(elementId, ()))
        for name in classes:
            rules = self.byClass.get(name)
            if rules is None and ":" in name:
                rules = self.variantRules(name)
            found.extend(rules or ())
        return found

    def variantRules(self, name: str) -> list[CSSRule]:
        """Rules for a Tailwind-style state variant such as ``hover:bg-primary``.

        Like Tailwind v4, any single-class utility accepts a state variant: the
        rules of ``.bg-primary`` are reused under ``.hover\\:bg-primary:hover``.
        Derived on first use and cached, so a stylesheet never has to list
        every utility times every state.
        """
        cached = self.variants.get(name)
        if cached is not None:
            return cached
        variant, _, base = name.partition(":")
        state = _VARIANT_STATES.get(variant)
        derived: list[CSSRule] = []
        if state is not None and ":" not in base:
            escaped = re.sub(r"([^\w-])", r"\\\1", name)
            for rule in self.byClass.get(base, ()):
                selector = rule.selector
                # Only plain single-class utilities: ``.bg-primary { ... }``.
                if (
                    len(selector.classes) != 1
                    or selector.left is not None
                    or selector.pseudoElement is not None
                    or selector.pseudoClasses
                    or selector.attributes
                    or selector.tag is not None
                    or selector.elementId is not None
                ):
                    continue
                parsed = parseSelector(f".{escaped}{state}")
                if parsed is not None:
                    derived.append(dataclasses.replace(rule, selector=parsed))
        if len(self.variants) >= 4096:
            self.variants.clear()
        self.variants[name] = derived
        return derived


def _ruleIndex(sheet: StyleSheet) -> _RuleIndex:
    """The cached rule index of *sheet*, built on first use."""
    index = getattr(sheet, "_ruleIndex", None)
    if index is None:
        index = _RuleIndex(getattr(sheet, "rules", ()))
        object.__setattr__(sheet, "_ruleIndex", index)
    return index


def resolvePageStyle(sheet: StyleSheet, pageSelector: str = "") -> dict[str, str]:
    """Merged declarations of the ``@page`` rules matching *pageSelector*."""
    merged: dict[str, str] = {}
    for rule in getattr(sheet, "pages", ()):
        selector = rule.selector.strip()
        if selector and selector != pageSelector:
            continue
        merged.update(rule.declarations)
    return merged


def hasContainerQueries(sheet: StyleSheet) -> bool:
    """Whether any rule of *sheet* depends on a container ancestor."""
    return _ruleIndex(sheet).hasContainers


_DYNAMIC_PSEUDOS = ("hover", "active", "focus", "focus-visible", "focus-within")


def _collectPseudoNames(selector: Selector, found: set[str]) -> None:
    for pseudo in selector.pseudoClasses:
        if pseudo.name in _DYNAMIC_PSEUDOS:
            found.add(pseudo.name)
        if pseudo.argument and pseudo.name in ("not", "is", "where", "has", "matches"):
            for inner in _parseSelectorList(pseudo.argument):
                _collectPseudoNames(inner, found)
    if selector.left is not None:
        _collectPseudoNames(selector.left, found)


def dynamicPseudoClasses(sheet: StyleSheet) -> frozenset[str]:
    """Runtime pseudo-classes (hover, focus, active...) used by *sheet*."""
    cached: frozenset[str] | None = getattr(sheet, "_dynamicPseudos", None)
    if cached is not None:
        return cached
    found: set[str] = set()
    for rule in getattr(sheet, "rules", ()):
        _collectPseudoNames(rule.selector, found)
    result = frozenset(found)
    object.__setattr__(sheet, "_dynamicPseudos", result)
    return result


def _styleCache(sheet: StyleSheet) -> dict[tuple[Any, ...], tuple[Style, dict[str, str]]]:
    """Resolved styles of *sheet*, keyed by everything the cascade reads."""
    cache: dict[tuple[Any, ...], tuple[Style, dict[str, str]]] | None = getattr(
        sheet, "_styleCache", None
    )
    if cache is None:
        cache = {}
        object.__setattr__(sheet, "_styleCache", cache)
    return cache


def _scalarKey(value: Any) -> Any:
    """A cheap, comparable fingerprint of an attribute value."""
    if isinstance(value, (str, int, float, bool)) or value is None:
        return value
    return type(value).__name__


class _FrozenKey:
    """A hashable value whose hash is computed once.

    Style cache keys embed the whole ancestor fingerprint; hashing it again on
    every lookup would walk the same tuples over and over.
    """

    __slots__ = ("hash", "value")

    def __init__(self, value: tuple[Any, ...]) -> None:
        self.value = value
        self.hash = hash(value)

    def __hash__(self) -> int:
        return self.hash

    def __eq__(self, other: object) -> bool:
        return self is other or (
            isinstance(other, _FrozenKey) and self.hash == other.hash and self.value == other.value
        )


#: Hash-consed keys: equal keys share one object, so comparing two keys that
#: embed the same parent or sibling key stops at an identity check.
_internedKeys: dict[_FrozenKey, _FrozenKey] = {}
_INTERNED_LIMIT = 1 << 16


@dataclass(frozen=True)
class SelectorTraits:
    """What the selectors of a sheet use, to skip useless matching work."""

    attributes: bool = False
    pseudoElements: frozenset[str] = frozenset()
    pseudoClasses: frozenset[str] = frozenset()


def selectorTraits(sheet: StyleSheet) -> SelectorTraits:
    """Cached summary of the selector features *sheet* relies on."""
    cached: SelectorTraits | None = getattr(sheet, "_selectorTraits", None)
    if cached is not None:
        return cached
    attributes = False
    pseudoElements: set[str] = set()
    pseudoClasses: set[str] = set()
    for rule in getattr(sheet, "rules", ()):
        selector = rule.selector
        while selector is not None:
            if selector.attributes:
                attributes = True
            if selector.pseudoElement:
                pseudoElements.add(selector.pseudoElement)
            for pseudo in selector.pseudoClasses:
                pseudoClasses.add(pseudo.name)
            selector = selector.left
    traits = SelectorTraits(attributes, frozenset(pseudoElements), frozenset(pseudoClasses))
    object.__setattr__(sheet, "_selectorTraits", traits)
    return traits


def _intern(key: _FrozenKey) -> _FrozenKey:
    existing = _internedKeys.get(key)
    if existing is not None:
        return existing
    if len(_internedKeys) >= _INTERNED_LIMIT:
        _internedKeys.clear()
    _internedKeys[key] = key
    return key


def _cachedKey(node: MatchNode, slot: str) -> _FrozenKey | None:
    key = node.__dict__.get(slot)
    return key if isinstance(key, _FrozenKey) else None


def _siblingChainKey(node: MatchNode | None) -> _FrozenKey | None:
    """Fingerprint of *node* and every sibling before it (kind, id, classes).

    Built from the previous sibling's chain, so a row of n siblings costs O(n)
    in total instead of O(n²).
    """
    if node is None:
        return None
    pending: list[MatchNode] = []
    current: MatchNode | None = node
    previousKey: _FrozenKey | None = None
    while current is not None:
        cached = _cachedKey(current, "_ruoSiblingKey")
        if cached is not None:
            previousKey = cached
            break
        pending.append(current)
        current = current.previousSiblings[-1] if current.previousSiblings else None
    for item in reversed(pending):
        previousKey = _intern(_FrozenKey((item.kind, item.elementId, item.classes, previousKey)))
        object.__setattr__(item, "_ruoSiblingKey", previousKey)
    return previousKey


def _chainsSiblings(previous: MatchNode, siblings: tuple[MatchNode, ...]) -> bool:
    """Whether *previous* carries exactly the siblings before it (O(1) check).

    The reconciler builds each sibling from the one before, so checking the
    link with its own predecessor is enough for the whole chain.
    """
    before = previous.previousSiblings
    if len(before) != len(siblings) - 1:
        return False
    return not before or before[-1] is siblings[-2]


def _ownKey(node: MatchNode) -> tuple[Any, ...]:
    # Attribute names are unique, so sorting the pairs never compares values.
    attributes = (
        tuple(sorted([(str(k), _scalarKey(v)) for k, v in node.attributes.items()]))
        if node.attributes
        else ()
    )
    siblings = node.previousSiblings
    previous = siblings[-1] if siblings else None
    if previous is not None and not _chainsSiblings(previous, siblings):
        # Hand-built nodes whose siblings do not chain: fingerprint them all.
        siblingKey: Any = tuple((s.kind, s.elementId, s.classes) for s in siblings)
    else:
        siblingKey = _siblingChainKey(previous)
    return (
        node.kind,
        node.elementId,
        node.classes,
        attributes,
        node.pseudo,
        node.root,
        node.scope,
        node.siblingCount,
        node.typeCount,
        node.empty,
        node.checked,
        node.disabled,
        node.required,
        node.valid,
        node.placeholderShown,
        node.readOnly,
        node.lang,
        node.direction,
        siblingKey,
    )


def _matchNodeKey(node: MatchNode | None) -> _FrozenKey:
    """Cheap fingerprint of a match node, its ancestors and previous siblings.

    ``repr(node)`` walks parent, children and siblings, which explodes on a
    real tree. The key is composed from the parent's key and the previous
    sibling chain, memoized on each node and hash-consed, so a whole tree is
    fingerprinted in linear time and equal keys compare by identity.
    """
    if node is None:
        return _FrozenKey(())
    cached = _cachedKey(node, "_ruoMatchKey")
    if cached is not None:
        return cached
    pending: list[MatchNode] = []
    current: MatchNode | None = node
    parentKey: _FrozenKey | None = None
    while current is not None:
        found = _cachedKey(current, "_ruoMatchKey")
        if found is not None:
            parentKey = found
            break
        pending.append(current)
        current = current.parent
    for item in reversed(pending):
        parentKey = _intern(_FrozenKey((_ownKey(item), parentKey)))
        object.__setattr__(item, "_ruoMatchKey", parentKey)
    assert parentKey is not None
    return parentKey


def resolveStyleSheet(
    sheet: StyleSheet,
    className: str | None = None,
    kind: str | None = None,
    elementId: str | None = None,
    viewport: Size | None = None,
    environment: Environment | None = None,
    container: Size | None = None,
    containerNames: frozenset[str] = frozenset(),
    matchNode: MatchNode | None = None,
    pseudoElement: str | None = None,
    includeStarting: bool = False,
    inheritedVariables: Mapping[str, str] | None = None,
) -> Style:
    """Apply the cascade of *sheet* for an element, then its inline classes."""
    return resolveStyleAndVariables(
        sheet,
        className,
        kind,
        elementId,
        viewport,
        environment,
        container,
        containerNames,
        matchNode=matchNode,
        pseudoElement=pseudoElement,
        includeStarting=includeStarting,
        inheritedVariables=inheritedVariables,
    )[0]


def resolveStyleAndVariables(
    sheet: StyleSheet,
    className: str | None = None,
    kind: str | None = None,
    elementId: str | None = None,
    viewport: Size | None = None,
    environment: Environment | None = None,
    container: Size | None = None,
    containerNames: frozenset[str] = frozenset(),
    matchNode: MatchNode | None = None,
    pseudoElement: str | None = None,
    includeStarting: bool = False,
    inheritedVariables: Mapping[str, str] | None = None,
) -> tuple[Style, dict[str, str]]:
    """Cascade *sheet* and return both the style and the custom properties."""
    inherited = dict(inheritedVariables or {})
    cache = _styleCache(sheet)
    classes = frozenset((className or "").split())
    matchNode = matchNode or MatchNode(
        kind=kind,
        elementId=elementId,
        classes=classes,
        root=True,
        scope=True,
    )
    if classes and not classes <= matchNode.classes:
        matchNode = dataclasses.replace(matchNode, classes=matchNode.classes | classes)
    cacheKey = (
        className,
        kind,
        elementId,
        viewport,
        environment,
        container,
        containerNames,
        _matchNodeKey(matchNode),
        pseudoElement,
        includeStarting,
        tuple(sorted(inherited.items())),
    )
    try:
        cached = cache.get(cacheKey)
    except TypeError:  # unhashable value somewhere in the key
        cached = None
    if cached is not None:
        return cached

    def remember(style: Style) -> tuple[Style, dict[str, str]]:
        if len(cache) >= 1 << 15:
            cache.clear()
        cache[cacheKey] = (style, inherited)
        return style, inherited

    known = [name for name in (className or "").split() if name in sheet.classes]
    base = sheet.resolve(" ".join(known)) if known else _EMPTY_STYLE
    rules = []
    for rule in _ruleIndex(sheet).candidates(kind, elementId, classes):
        if rule.starting and not includeStarting:
            continue
        if not _matchesRule(rule, matchNode, pseudoElement=pseudoElement):
            continue
        if rule.media is not None and (
            viewport is None or not rule.media.test(viewport, environment)
        ):
            continue
        if rule.supports is not None and not rule.supports.test(Size(0, 0), environment):
            continue
        if rule.containers:
            if container is None:
                continue
            if any(
                query.name is not None and query.name not in containerNames
                for query in rule.containers
            ):
                continue
            if not all(query.condition.test(container, environment) for query in rule.containers):
                continue
        rules.append(rule)
    merged: dict[str, str] = {}
    # Normal declarations first, then !important ones, each in cascade order.
    for wantImportant in (False, True):
        ordered = sorted(
            rules,
            key=lambda rule: (
                _layerKey(rule, wantImportant),
                rule.specificity,
                rule.order,
            ),
        )
        for rule in ordered:
            for name, value in rule.declarations.items():
                if (name in rule.important) == wantImportant:
                    merged[name] = value

    # Custom properties inherit unless @property registers inherits: false.
    variables = {
        name: value
        for name, value in inherited.items()
        if not (name in sheet.properties and not sheet.properties[name].inherits)
    }
    variables.update({name: value for name, value in merged.items() if name.startswith("--")})
    for name, registered in sheet.properties.items():
        if name not in variables and registered.initialValue is not None:
            variables[name] = registered.initialValue
    inherited.clear()
    inherited.update(variables)

    resolved = {
        name: _substituteVariables(value, variables)
        for name, value in merged.items()
        if not name.startswith("--")
    }
    style = styleFromMapping(resolved)
    if style is None:
        return remember(base)
    return remember(mergeStyles(base, style))
