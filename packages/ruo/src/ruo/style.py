"""Typed styles, design tokens and className resolution."""

from __future__ import annotations

import copy
import operator
import weakref
from collections.abc import Mapping
from dataclasses import dataclass, field, fields
from typing import Any, Literal

__all__ = [
    "AUTO",
    "DEFAULT_THEME",
    "FIT_CONTENT",
    "MAX_CONTENT",
    "MIN_CONTENT",
    "Length",
    "Percent",
    "Style",
    "StyleSheet",
    "Theme",
    "defineStyles",
    "mergeStyles",
]


@dataclass(frozen=True)
class Percent:
    """A length relative to the containing block."""

    value: float


class _Auto:
    def __repr__(self) -> str:
        return "auto"


class _ContentSize:
    def __init__(self, name: str) -> None:
        self.name = name

    def __repr__(self) -> str:
        return self.name


AUTO = _Auto()
MIN_CONTENT = _ContentSize("min-content")
MAX_CONTENT = _ContentSize("max-content")
FIT_CONTENT = _ContentSize("fit-content")

Length = float | Percent | _Auto | _ContentSize
LengthInput = Length | str | int | None

Display = Literal[
    "flex",
    "block",
    "grid",
    "none",
    "inline",
    "inline-block",
    "inline-flex",
    "inline-grid",
]
Position = Literal["relative", "static", "absolute", "fixed", "sticky"]
FlexDirection = Literal["row", "column", "row-reverse", "column-reverse"]
Justify = Literal[
    "flex-start",
    "flex-end",
    "center",
    "space-between",
    "space-around",
    "space-evenly",
    "start",
    "end",
    "left",
    "right",
    "normal",
]
Align = Literal[
    "stretch",
    "flex-start",
    "flex-end",
    "center",
    "baseline",
    "start",
    "end",
    "self-start",
    "self-end",
    "normal",
]
CornerShape = Literal["round", "squircle", "square", "bevel", "scoop", "notch"]
Overflow = Literal["visible", "hidden", "scroll", "auto", "clip"]
TextAlign = Literal["left", "center", "right", "justify", "start", "end"]
Cursor = Literal[
    "auto",
    "default",
    "pointer",
    "text",
    "move",
    "grab",
    "grabbing",
    "not-allowed",
    "crosshair",
    "ew-resize",
    "ns-resize",
    "col-resize",
    "row-resize",
]


@dataclass(frozen=True)
class Style:
    """A set of style properties. ``None`` means "not set"."""

    # layout
    display: Display | None = None
    position: Position | None = None
    inset: LengthInput = None
    top: LengthInput = None
    right: LengthInput = None
    bottom: LengthInput = None
    left: LengthInput = None
    width: LengthInput = None
    height: LengthInput = None
    minWidth: LengthInput = None
    maxWidth: LengthInput = None
    minHeight: LengthInput = None
    maxHeight: LengthInput = None
    aspectRatio: float | None = None
    margin: LengthInput = None
    marginHorizontal: LengthInput = None
    marginVertical: LengthInput = None
    marginTop: LengthInput = None
    marginRight: LengthInput = None
    marginBottom: LengthInput = None
    marginLeft: LengthInput = None
    marginStart: LengthInput = None
    marginEnd: LengthInput = None
    padding: LengthInput = None
    paddingHorizontal: LengthInput = None
    paddingVertical: LengthInput = None
    paddingTop: LengthInput = None
    paddingRight: LengthInput = None
    paddingBottom: LengthInput = None
    paddingLeft: LengthInput = None
    paddingStart: LengthInput = None
    paddingEnd: LengthInput = None
    gap: LengthInput = None
    rowGap: LengthInput = None
    columnGap: LengthInput = None
    flex: float | int | str | None = None
    flexDirection: FlexDirection | None = None
    flexWrap: Literal["nowrap", "wrap", "wrap-reverse"] | None = None
    justifyContent: Justify | None = None
    alignItems: Align | None = None
    alignSelf: Align | str | None = None
    alignContent: Align | str | None = None
    justifyItems: Align | str | None = None
    justifySelf: Align | str | None = None
    placeItems: Align | str | None = None
    placeContent: Align | str | None = None
    flexGrow: float | None = None
    flexShrink: float | None = None
    flexBasis: LengthInput = None
    order: int | None = None
    gridTemplateColumns: str | None = None
    gridTemplateRows: str | None = None
    gridAutoFlow: Literal["row", "column"] | None = None
    gridColumn: str | int | None = None
    gridRow: str | int | None = None
    boxSizing: Literal["border-box", "content-box"] | None = None
    # Anchor positioning: @position-try fallbacks resolved by the runtime.
    positionTryFallbacks: str | None = None
    positionTryOrder: str | None = None
    positionTryStyles: tuple[Style, ...] | None = None
    positionAnchor: str | None = None
    anchorName: str | None = None

    # paint and text (forwarded to the backend)
    backgroundColor: str | None = None
    # Hint for the UI (and the window decorations): "light", "dark" or both.
    colorScheme: Literal["normal", "light", "dark", "light dark", "dark light"] | None = None
    backgroundImage: str | None = None
    backgroundSize: str | None = None
    backgroundPosition: str | None = None
    backgroundRepeat: str | None = None
    backgroundClip: str | None = None
    backgroundOrigin: str | None = None
    color: str | None = None
    borderRadius: LengthInput = None
    # Per-corner radius; CSS accepts one value or two (horizontal / vertical).
    borderTopLeftRadius: LengthInput = None
    borderTopRightRadius: LengthInput = None
    borderBottomRightRadius: LengthInput = None
    borderBottomLeftRadius: LengthInput = None
    # CSS corner-shape shorthand: 1-4 keyword or superellipse() values.
    cornerShape: CornerShape | str | None = None
    borderWidth: LengthInput = None
    borderColor: str | None = None
    borderTopWidth: LengthInput = None
    borderRightWidth: LengthInput = None
    borderBottomWidth: LengthInput = None
    borderLeftWidth: LengthInput = None
    borderTopColor: str | None = None
    borderRightColor: str | None = None
    borderBottomColor: str | None = None
    borderLeftColor: str | None = None
    borderStyle: str | None = None
    borderTopStyle: str | None = None
    borderRightStyle: str | None = None
    borderBottomStyle: str | None = None
    borderLeftStyle: str | None = None
    borderImage: str | None = None
    # Where the border sits relative to the element edge. CSS borders are
    # "inset"; "center" and "outset" mimic Figma-style strokes.
    borderAlign: Literal["inset", "center", "outset"] | None = None
    opacity: float | None = None
    backdropBlur: float | None = None
    backdropFilter: str | None = None
    filter: str | None = None
    mixBlendMode: str | None = None
    isolation: str | None = None
    boxShadow: str | None = None
    outline: str | None = None
    outlineColor: str | None = None
    outlineWidth: LengthInput = None
    outlineOffset: LengthInput = None
    outlineStyle: str | None = None
    overflow: Overflow | None = None
    overflowX: Overflow | None = None
    overflowY: Overflow | None = None
    scrollbarWidth: str | int | float | None = None
    scrollbarColor: str | None = None
    scrollbarThumbColor: str | None = None
    scrollbarTrackColor: str | None = None
    scrollbarRadius: LengthInput = None
    scrollbarGutter: str | None = None
    clipPath: str | None = None
    maskImage: str | None = None
    maskSize: str | None = None
    maskPosition: str | None = None
    maskRepeat: str | None = None
    maskComposite: str | None = None
    maskMode: str | None = None
    maskOrigin: str | None = None
    maskClip: str | None = None
    maskType: str | None = None
    scrollSnapType: str | None = None
    scrollSnapAlign: str | None = None
    zIndex: int | None = None
    cursor: Cursor | str | None = None
    pointerEvents: Literal["auto", "none", "box-none", "box-only"] | None = None
    userSelect: Literal["auto", "none", "text", "all", "contain"] | None = None
    visibility: Literal["visible", "hidden", "collapse"] | None = None
    fontFamily: str | None = None
    fontStyle: Literal["normal", "italic", "oblique"] | str | None = None
    fontVariant: str | None = None
    fontStretch: str | int | None = None
    fontKerning: str | None = None
    fontFeatureSettings: str | None = None
    fontVariantAlternates: str | None = None
    fontVariationSettings: str | None = None
    wordSpacing: LengthInput = None
    fontSize: float | None = None
    fontWeight: int | str | None = None
    lineHeight: float | int | str | None = None
    textAlign: TextAlign | None = None
    textIndent: LengthInput = None
    textShadow: str | None = None
    lineClamp: int | None = None
    hyphens: Literal["none", "manual", "auto"] | None = None
    letterSpacing: float | None = None
    textDecorationLine: str | None = None
    textDecorationColor: str | None = None
    textDecorationStyle: str | None = None
    textUnderlineOffset: LengthInput = None
    textTransform: Literal["none", "uppercase", "lowercase", "capitalize"] | None = None
    whiteSpace: str | None = None
    textWrap: str | None = None
    wordBreak: str | None = None
    overflowWrap: str | None = None
    textOverflow: Literal["clip", "ellipsis"] | str | None = None
    objectFit: Literal["fill", "contain", "cover", "none", "scale-down"] | None = None
    objectPosition: str | None = None

    # transforms / motion / interaction (accepted for web/RN compatibility)
    transform: str | list[Any] | None = None
    transformOrigin: str | None = None
    perspective: LengthInput = None
    perspectiveOrigin: str | None = None
    transformStyle: Literal["flat", "preserve-3d"] | None = None
    backfaceVisibility: Literal["visible", "hidden"] | None = None
    offsetPath: str | None = None
    offsetDistance: LengthInput = None
    offsetRotate: str | None = None
    offsetAnchor: str | None = None
    offsetPosition: str | None = None
    offset: str | None = None
    transition: str | None = None
    transitionProperty: str | None = None
    transitionDuration: str | int | float | None = None
    transitionTimingFunction: str | None = None
    transitionDelay: str | int | float | None = None
    transitionBehavior: str | None = None
    animation: str | None = None
    animationName: str | None = None
    animationDuration: str | int | float | None = None
    animationTimingFunction: str | None = None
    animationDelay: str | int | float | None = None
    animationIterationCount: str | int | float | None = None
    animationDirection: str | None = None
    animationFillMode: str | None = None
    animationPlayState: str | None = None
    animationComposition: str | None = None
    animationTimeline: str | None = None
    animationRangeStart: str | None = None
    animationRangeEnd: str | None = None
    animationRange: str | None = None

    # text flow / tables / columns / logical direction
    direction: Literal["ltr", "rtl"] | None = None
    writingMode: str | None = None
    float: Literal["left", "right", "none"] | None = None
    clear: Literal["left", "right", "both", "none"] | None = None
    verticalAlign: str | None = None
    columnCount: int | None = None
    columnWidth: LengthInput = None
    columnRule: str | None = None
    columnSpan: str | None = None
    tableLayout: str | None = None
    borderCollapse: str | None = None
    borderSpacing: LengthInput = None
    captionSide: str | None = None
    listStyleType: str | None = None
    listStylePosition: str | None = None
    listStyleImage: str | None = None

    # responsive / container queries (accepted; layout support can be added later)
    containerType: Literal["normal", "size", "inline-size"] | str | None = None
    containerName: str | None = None
    container: str | None = None
    contentVisibility: Literal["visible", "auto", "hidden"] | str | None = None
    contain: str | None = None


#: Every Style field, read in C: the generated ``__eq__``/``__hash__`` load
#: each of the ~200 fields in Python bytecode, which dominates style diffing.
_STYLE_FIELDS = operator.attrgetter(
    *(item.name for item in fields(Style) if item.compare and item.hash is not False)
)


#: id -> (weak style, hash). Styles are immutable once shared, so their hash is
#: computed once; the weak reference keeps a reused id from matching.
_styleHashes: dict[int, tuple[weakref.ref[Style], int]] = {}


def _cachedHash(style: Style) -> int | None:
    entry = _styleHashes.get(id(style))
    if entry is not None and entry[0]() is style:
        return entry[1]
    return None


def _styleEq(self: Style, other: object) -> Any:
    if self is other:
        return True
    if other.__class__ is not self.__class__:
        return NotImplemented
    mine = _cachedHash(self)
    if mine is not None:
        theirs = _cachedHash(other)
        if theirs is not None and theirs != mine:
            return False
    # Every field takes part in equality and an instance dict holds exactly the
    # fields, so comparing the dicts in C avoids building two 200-item tuples.
    return bool(self.__dict__ == other.__dict__)


def _styleHash(self: Style) -> int:
    cached = _cachedHash(self)
    if cached is not None:
        return cached
    value = hash(_STYLE_FIELDS(self))
    if len(_styleHashes) >= 1 << 15:
        _styleHashes.clear()
    _styleHashes[id(self)] = (weakref.ref(self), value)
    return value


_STYLE_DEFAULTS: dict[str, Any] = {item.name: item.default for item in fields(Style)}
_STYLE_FIELD_NAMES = frozenset(_STYLE_DEFAULTS)
_generatedStyleInit = Style.__init__


def _styleInit(self: Style, *args: Any, **kwargs: Any) -> None:
    """Fast ``Style(...)``: one C-level dict update instead of ~200 frozen
    ``object.__setattr__`` calls (the generated init cost ~24 µs a style)."""
    if args or not _STYLE_FIELD_NAMES.issuperset(kwargs):
        # Positional or unknown arguments: keep the generated init's behaviour
        # (and its TypeError messages).
        _generatedStyleInit(self, *args, **kwargs)
        return
    values = self.__dict__
    values.update(_STYLE_DEFAULTS)
    values.update(kwargs)


Style.__init__ = _styleInit  # type: ignore[method-assign]
Style.__eq__ = _styleEq  # type: ignore[assignment,method-assign]
Style.__hash__ = _styleHash  # type: ignore[assignment,method-assign]


def mergeStyles(*styles: Style) -> Style:
    """Merge styles left to right; unset properties do not override."""
    if not styles:
        return Style()
    merged = copy.copy(styles[0])
    for style in styles[1:]:
        for name, value in vars(style).items():
            if value is not None:
                object.__setattr__(merged, name, value)
    return merged


def replaceStyle(style: Style, **changes: Any) -> Style:
    """Return a copy of *style* with *changes* applied.

    ``dataclasses.replace`` walks every field of this large dataclass, which
    is measurable in hot paths such as reconciliation and layout.
    """
    clone = copy.copy(style)
    for name, value in changes.items():
        object.__setattr__(clone, name, value)
    return clone


@dataclass(frozen=True)
class Theme:
    """Design tokens."""

    spacing: Mapping[str, float] = field(default_factory=dict)
    radii: Mapping[str, float] = field(default_factory=dict)
    colors: Mapping[str, str] = field(default_factory=dict)
    fonts: Mapping[str, str] = field(default_factory=dict)

    def resolveLength(self, value: LengthInput) -> Length | None:
        """Resolve a token or CSS-like string to a length."""
        if value is None:
            return None
        if isinstance(value, (int, float)):
            return float(value)
        if isinstance(value, (Percent, _Auto, _ContentSize)):
            return value
        text = str(value).strip()
        if not text:
            return None
        lower = text.lower()
        if lower == "auto":
            return AUTO
        if lower in {"min-content", "max-content", "fit-content"}:
            return {
                "min-content": MIN_CONTENT,
                "max-content": MAX_CONTENT,
                "fit-content": FIT_CONTENT,
            }[lower]
        if lower.endswith("px"):
            try:
                return float(lower[:-2])
            except ValueError:
                return None
        if lower.endswith("rem"):
            return float(lower[:-3]) * 16
        if lower.endswith("em"):
            return float(lower[:-2]) * 16
        # CSS functions/viewport/container units are accepted but resolved later by layout.
        if lower.startswith(
            (
                "calc(",
                "clamp(",
                "min(",
                "max(",
                "env(",
                "var(",
                "round(",
                "mod(",
                "rem(",
                "pow(",
                "sqrt(",
                "hypot(",
                "log(",
                "exp(",
                "abs(",
                "sign(",
            )
        ):
            return None
        if lower.endswith(
            (
                "vw",
                "vh",
                "vmin",
                "vmax",
                "dvw",
                "dvh",
                "svw",
                "svh",
                "lvw",
                "lvh",
                "cqw",
                "cqh",
                "cqi",
                "cqb",
                "cqmin",
                "cqmax",
            )
        ):
            return None
        if lower.endswith("%"):
            return Percent(float(lower[:-1]))
        if text in self.spacing:
            return self.spacing[text]
        if text in self.radii:
            return self.radii[text]
        try:
            # CSS allows a unitless zero (and any bare number) as a length.
            return float(text)
        except ValueError:
            pass
        # Unknown/advanced CSS values (calc, clamp, env, var, container units...) are
        # preserved as unsupported by layout instead of crashing.
        return None

    def resolveColor(self, value: str | None) -> str | None:
        """Resolve a color token, keeping raw colors and alpha suffixes."""
        if value is None:
            return None
        name, _, alpha = value.partition("/")
        color = self.colors.get(name, name)
        if not alpha:
            return color
        return f"{color}/{alpha}"


DEFAULT_THEME = Theme(
    spacing={"xs": 4, "sm": 8, "md": 12, "lg": 16, "xl": 24, "2xl": 32},
    radii={"sm": 8, "md": 14, "lg": 20, "xl": 28, "full": 9999},
    colors={
        "bg": "#0B0C10",
        "surface": "#14161C",
        "surface-raised": "#1C1F27",
        "on-surface": "#F2F3F7",
        "on-surface-muted": "#A0A4B0",
        "accent": "#7C5CFF",
        "on-accent": "#FFFFFF",
        "border": "#FFFFFF14",
        "danger": "#FF5C5C",
        "success": "#3DDC97",
        "warning": "#FFC857",
    },
    fonts={"body": "Inter Variable", "title": "Inter Variable", "mono": "JetBrains Mono"},
)


@dataclass(frozen=True)
class StyleSheet:
    """Named styles usable through ``className``."""

    classes: Mapping[str, Style]
    rules: tuple[Any, ...] = ()
    keyframes: Mapping[str, Any] = field(default_factory=dict)
    # Parsed at-rule metadata (@property, @font-face, @page, ...).
    properties: Mapping[str, Any] = field(default_factory=dict)
    fontFaces: tuple[Any, ...] = ()
    pages: tuple[Any, ...] = ()
    counterStyles: Mapping[str, Any] = field(default_factory=dict)
    startingRules: tuple[Any, ...] = ()
    imports: tuple[str, ...] = ()
    viewTransitions: tuple[Any, ...] = ()
    scrollTimelines: Mapping[str, Any] = field(default_factory=dict)
    viewTimelines: Mapping[str, Any] = field(default_factory=dict)
    positionTries: Mapping[str, Any] = field(default_factory=dict)
    fontFeatureValues: Mapping[str, Any] = field(default_factory=dict)

    def resolve(self, className: str | None) -> Style:
        """Merge the classes of *className* in order."""
        if not className:
            return Style()
        merged = Style()
        for name in className.split():
            if name not in self.classes:
                raise KeyError(f"unknown style class: {name}")
            merged = mergeStyles(merged, self.classes[name])
        return merged


def defineStyles(classes: Mapping[str, Style]) -> StyleSheet:
    """Create a stylesheet from named styles."""
    return StyleSheet(dict(classes))
