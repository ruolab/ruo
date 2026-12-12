"""CSS parsing and cascade for Ruo styles.

A ``.css`` text is parsed into rules with a specificity, then resolved against
an element (host kind, id, classes) into the ``Style`` objects the layout and
the renderers already understand. Only the parts of CSS that Ruo can express
are applied; unsupported selectors and at-rules are skipped, never guessed.
"""

from __future__ import annotations

import contextlib
import dataclasses
import re
from collections.abc import Mapping
from dataclasses import dataclass, field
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
    "Selector",
    "hasContainerQueries",
    "parseContainerQuery",
    "parseCss",
    "parseCssDocument",
    "parseMediaQuery",
    "parseSelector",
    "parseSupportsCondition",
    "resolveStyleSheet",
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
    "background-image": "backgroundImage",
    "border-radius": "borderRadius",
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

_STYLE_INPUT_KEYS = frozenset(STYLE_ALIASES) | STYLE_FIELDS | {"background", "border"}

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

    border = expanded.pop("border", None)
    if isinstance(border, str):
        for token in _splitValues(border):
            if token.endswith("px") or token.replace(".", "", 1).isdigit():
                expanded.setdefault("borderWidth", token)
            elif token in {"solid", "dashed", "dotted", "double", "none", "hidden"}:
                expanded.setdefault("borderStyle", token)
            else:
                expanded.setdefault("borderColor", token)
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
    try:
        number = float(text)
    except ValueError:
        return value
    if name in {"order", "zIndex"}:
        return int(number)
    return number


_styleMapCache: dict[Any, Style] = {}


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
    values = _expandShorthands(values)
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
    source = props
    values: dict[str, Any] = {}
    for key, value in source.items():
        alias = STYLE_ALIASES.get(key)
        values[alias if alias is not None else key] = value
    values = _expandShorthands(values)
    values = {
        key: _normalizeValue(key, value) for key, value in values.items() if key in STYLE_FIELDS
    }
    if not values:
        return None
    try:
        return Style(**values)
    except TypeError:
        filtered = {key: value for key, value in values.items() if key in STYLE_FIELDS}
        return Style(**filtered)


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
    if selector.root:
        total = _addSpecificity(total, (0, 1, 0))
    return total


def _skipSpace(text: str, index: int) -> int:
    while index < len(text) and text[index].isspace():
        index += 1
    return index


def _readName(text: str, index: int) -> tuple[str, int]:
    start = index
    while index < len(text) and (text[index].isalnum() or text[index] in ("_", "-", "\\")):
        index += 1
    return text[start:index], index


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
        matched = bool(tag)

    while index < len(text):
        char = text[index]
        if char == ".":
            name, index = _readName(text, index + 1)
            if not name:
                return None, index, matched
            classes.add(name)
            matched = True
            continue
        if char == "#":
            elementId, index = _readName(text, index + 1)
            if not elementId:
                return None, index, matched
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


def _relativeHas(node: MatchNode, argument: str) -> bool:
    argument = argument.strip()
    if not argument:
        return False
    candidates: list[MatchNode]
    if argument.startswith(">"):
        candidates = list(node.children)
    elif argument.startswith(("+", "~")):
        # Following siblings are not retained in this lightweight match node.
        candidates = []
    else:
        candidates = _descendants(node)
    if argument.startswith((">", "+", "~")):
        argument = argument[1:].strip()
    selector = parseSelector(argument)
    if selector is None:
        return False
    return any(_matchesChain(candidate, selector) for candidate in candidates)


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
            return node.scope or node.root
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
    matches: list[tuple[int, int, str]] = []
    candidates = _ruleIndex(sheet).candidates(
        matchNode.kind, matchNode.elementId, matchNode.classes
    )
    for rule in candidates:
        if rule.selector.pseudoElement != pseudoElement:
            continue
        if not _matchesChain(matchNode, rule.selector, pseudoElement=pseudoElement):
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
        matches.append((rule.specificity[0], rule.specificity[1], value))
    if not matches:
        return ""
    # Simplified content cascade: source order is preserved by append order.
    return matches[-1][2]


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
    if not selector.classes <= node.classes:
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

    def feature(self, name: str) -> str | None:
        """The value of a media feature, or ``None`` when unknown."""
        if name == "prefers-color-scheme":
            return self.colorScheme
        if name == "prefers-reduced-motion":
            return "reduce" if self.reducedMotion else "no-preference"
        if name in ("hover", "any-hover"):
            return "hover" if self.hover else "none"
        if name in ("pointer", "any-pointer"):
            return self.pointer
        return None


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
            return self.name in {"all", "screen"}
        if self.kind == "decl":
            return _isSupportedProperty(self.name)
        if self.kind == "orientation":
            landscape = viewport.width >= viewport.height
            return (self.name == "landscape") == landscape
        if self.kind == "feature":
            extent = viewport.width if self.name == "width" else viewport.height
            if not isinstance(self.value, (int, float)):
                return False
            if self.op == ">=":
                return extent >= self.value
            if self.op == "<=":
                return extent <= self.value
            if self.op == ">":
                return extent > self.value
            if self.op == "<":
                return extent < self.value
            return extent == self.value
        return False


def _test(
    condition: Condition | None,
    viewport: Size,
    environment: Environment | None = None,
) -> bool:
    return condition is not None and condition.test(viewport, environment)


def _isSupportedProperty(name: str) -> bool:
    return (
        name in STYLE_FIELDS
        or name in STYLE_ALIASES
        or name in _SHORTHAND_FIELDS
        or name == "border"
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
    "hover",
    "any-hover",
    "pointer",
    "any-pointer",
}


def _mediaFeature(text: str) -> Condition | None:
    text = text.strip().lower()
    if text in _ENVIRONMENT_FEATURES:
        return Condition("env", name=text, value="")
    ranged = re.fullmatch(r"(width|height)\s*(<=|>=|<|>|=)\s*([\d.]+)\s*(px|em|rem)?", text)
    if ranged:
        name, op, value, unit = ranged.groups()
        number = float(value) * (16 if unit in ("em", "rem") else 1)
        return Condition("feature", name=name, op=op, value=number)
    if ":" not in text:
        return None
    name, _, valueText = text.partition(":")
    name = name.strip()
    valueText = valueText.strip()
    if name in _ENVIRONMENT_FEATURES:
        return Condition("env", name=name, value=valueText)
    if name in {"width", "height", "min-width", "max-width", "min-height", "max-height"}:
        match = re.fullmatch(r"([\d.]+)\s*(px|em|rem)?", valueText)
        if match is None:
            return None
        number = float(match.group(1))
        if match.group(2) in ("em", "rem"):
            number *= 16
        axis = "width" if "width" in name else "height"
        op = ">=" if name.startswith("min-") else "<=" if name.startswith("max-") else "="
        return Condition("feature", name=axis, op=op, value=number)
    if name == "orientation" and valueText in {"landscape", "portrait"}:
        return Condition("orientation", name=valueText)
    return None


def parseMediaQuery(text: str) -> Condition | None:
    """Parse a media query list into a condition, or ``None`` if unsupported."""
    alternatives: list[Condition] = []
    for chunk in text.split(","):
        chunk = chunk.strip().lower()
        if not chunk:
            continue
        condition: Condition | None = None
        typeMatch = re.match(r"^(all|screen|print|speech|tv|handheld)\b", chunk)
        if typeMatch:
            condition = Condition("type", name=typeMatch.group(1))
            chunk = chunk[typeMatch.end() :].strip()
            if chunk.startswith("and"):
                chunk = chunk[3:].strip()
        while chunk:
            notMatch = re.match(r"not\s+\(([^)]*)\)", chunk)
            if notMatch:
                inner = _mediaFeature(notMatch.group(1))
                if inner is None:
                    return None
                negated = Condition("not", right=inner)
                condition = (
                    negated
                    if condition is None
                    else Condition("and", left=condition, right=negated)
                )
                chunk = chunk[notMatch.end() :].strip()
                if chunk.startswith("and"):
                    chunk = chunk[3:].strip()
                elif chunk:
                    return None
                continue
            featureMatch = re.match(r"\(([^)]*)\)", chunk)
            if featureMatch is None:
                return None
            feature = _mediaFeature(featureMatch.group(1))
            if feature is None:
                return None
            condition = (
                feature if condition is None else Condition("and", left=condition, right=feature)
            )
            chunk = chunk[featureMatch.end() :].strip()
            if chunk.startswith("and"):
                chunk = chunk[3:].strip()
            elif chunk:
                return None
        if condition is not None:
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
    if text.startswith("(") and text.endswith(")"):
        inside = text[1:-1].strip()
        if ":" in inside:
            name, _, _value = inside.partition(":")
            return Condition("decl", name=name.strip().lower())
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


def parseCssDocument(text: str) -> tuple[list[CSSRule], dict[str, Keyframes]]:
    """Parse CSS text into rules and ``@keyframes`` definitions."""
    text = re.sub(r"/\*.*?\*/", "", text, flags=re.S)
    state = _ParseState()
    rules = _parseRules(text, None, None, (), (), state)
    return rules, state.keyframes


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


@dataclass
class _ParseState:
    """Mutable state shared while parsing one stylesheet."""

    counter: int = 0
    keyframes: dict[str, Keyframes] = field(default_factory=dict)
    layers: dict[tuple[str, ...], int] = field(default_factory=dict)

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


def _parseRules(
    text: str,
    media: Condition | None,
    supports: Condition | None,
    containers: tuple[ContainerQuery, ...],
    layerPath: tuple[str, ...],
    state: _ParseState,
) -> list[CSSRule]:
    rules: list[CSSRule] = []
    index = 0
    while index < len(text):
        brace = text.find("{", index)
        semicolon = text.find(";", index)
        if semicolon != -1 and (brace == -1 or semicolon < brace):
            statement = text[index:semicolon].strip()
            index = semicolon + 1
            if statement.lower().startswith("@layer"):
                for part in statement[6:].split(","):
                    name = part.strip().lower()
                    if name:
                        state.layer(tuple(token for token in name.split(".") if token))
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
                )
            )
            continue
        declarations, important = parseDeclarations(body)
        if not declarations:
            continue
        for part in prelude.split(","):
            selector = parseSelector(part)
            if selector is None:
                continue
            rules.append(
                CSSRule(
                    selector=selector,
                    declarations=dict(declarations),
                    order=state.counter,
                    important=frozenset(important),
                    media=media,
                    supports=supports,
                    containers=containers,
                    layerOrder=state.layers.get(layerPath),
                )
            )
            state.counter += 1
    return rules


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


def stylesheetFromCss(text: str) -> StyleSheet:
    """Build a ``StyleSheet`` holding the parsed rules and keyframes."""
    rules, keyframes = parseCssDocument(_expandApply(text))
    return StyleSheet(classes={}, rules=tuple(rules), keyframes=keyframes)


# -- cascade ----------------------------------------------------------------


_VARIABLE = re.compile(r"var\(\s*(--[\w-]+)\s*(?:,\s*([^)]*))?\)")


def _substituteVariables(value: str, variables: Mapping[str, str], depth: int = 0) -> str:
    if depth > 8 or "var(" not in value:
        return value

    def replace(match: re.Match[str]) -> str:
        return variables.get(match.group(1), match.group(2) or "")

    return _substituteVariables(_VARIABLE.sub(replace, value), variables, depth + 1)


class _RuleIndex:
    """Rules grouped by the selector part that filters them out fastest."""

    __slots__ = ("byClass", "byId", "byTag", "hasContainers", "universal")

    def __init__(self, rules: tuple[CSSRule, ...]) -> None:
        self.byClass: dict[str, list[CSSRule]] = {}
        self.byId: dict[str, list[CSSRule]] = {}
        self.byTag: dict[str, list[CSSRule]] = {}
        self.universal: list[CSSRule] = []
        self.hasContainers = False
        for rule in rules:
            if rule.containers:
                self.hasContainers = True
            selector = rule.selector
            if selector.classes:
                # Any class of a compound selector is a valid bucket: the full
                # ``matches`` check still verifies the remaining classes.
                self.byClass.setdefault(min(selector.classes), []).append(rule)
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
            found.extend(self.byClass.get(name, ()))
        return found


def _ruleIndex(sheet: StyleSheet) -> _RuleIndex:
    """The cached rule index of *sheet*, built on first use."""
    index = getattr(sheet, "_ruleIndex", None)
    if index is None:
        index = _RuleIndex(getattr(sheet, "rules", ()))
        object.__setattr__(sheet, "_ruleIndex", index)
    return index


def hasContainerQueries(sheet: StyleSheet) -> bool:
    """Whether any rule of *sheet* depends on a container ancestor."""
    return _ruleIndex(sheet).hasContainers


def _styleCache(sheet: StyleSheet) -> dict[tuple[Any, ...], Style]:
    """Resolved styles of *sheet*, keyed by everything the cascade reads."""
    cache = getattr(sheet, "_styleCache", None)
    if cache is None:
        cache = {}
        object.__setattr__(sheet, "_styleCache", cache)
    return cache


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
) -> Style:
    """Apply the cascade of *sheet* for an element, then its inline classes."""
    cache = _styleCache(sheet)
    classes = frozenset((className or "").split())
    matchNode = matchNode or MatchNode(
        kind=kind,
        elementId=elementId,
        classes=classes,
        root=True,
        scope=True,
    )
    cacheKey = (
        className,
        kind,
        elementId,
        viewport,
        environment,
        container,
        containerNames,
        repr(matchNode),
        pseudoElement,
    )
    try:
        cached = cache.get(cacheKey)
    except TypeError:  # unhashable value somewhere in the key
        cached = None
    if cached is not None:
        return cached

    def remember(style: Style) -> Style:
        if len(cache) >= 4096:
            cache.clear()
        cache[cacheKey] = style
        return style

    known = [name for name in (className or "").split() if name in sheet.classes]
    base = sheet.resolve(" ".join(known)) if known else _EMPTY_STYLE
    rules = []
    for rule in _ruleIndex(sheet).candidates(kind, elementId, classes):
        if not rule.selector.matches(
            kind,
            elementId,
            classes,
            node=matchNode,
            pseudoElement=pseudoElement,
        ):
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
    if not rules:
        return remember(base)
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
    variables = {name: value for name, value in merged.items() if name.startswith("--")}
    resolved = {
        name: _substituteVariables(value, variables)
        for name, value in merged.items()
        if not name.startswith("--")
    }
    style = styleFromMapping(resolved)
    if style is None:
        return remember(base)
    return remember(mergeStyles(base, style))
