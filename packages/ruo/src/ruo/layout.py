"""Flexbox, grid and block layout in pure Python.

The engine is shared by every backend, so an app lays out identically on all
platforms. Text is measured through a callback provided by the host.
"""

from __future__ import annotations

import math
import os
import re
import weakref
from collections.abc import Callable, Mapping
from dataclasses import dataclass, field
from typing import Any

from ruo.style import (
    AUTO,
    DEFAULT_THEME,
    FIT_CONTENT,
    MAX_CONTENT,
    MIN_CONTENT,
    LengthInput,
    Percent,
    Style,
    Theme,
    mergeStyles,
    replaceStyle,
)

__all__ = ["Box", "Frame", "MeasureText", "Size", "layout", "layoutSubtree"]


@dataclass(frozen=True)
class Size:
    """A width and a height."""

    width: float
    height: float


@dataclass(frozen=True)
class Frame:
    """A positioned rectangle."""

    x: float
    y: float
    width: float
    height: float


MeasureText = Callable[[str, Style, float], Size]
MeasureBaseline = Callable[[str, Style, float], tuple[float, float] | None]


@dataclass
class Box:
    """A layout node: style, optional text and children."""

    style: Style = field(default_factory=Style)
    text: str | None = None
    children: list[Box] = field(default_factory=list)
    frame: Frame | None = None
    # Weak, so a tree has no parent/child cycle and CPython frees it as soon
    # as the last strong reference is dropped (no cyclic GC needed).
    _parent: weakref.ReferenceType[Box] | None = field(default=None, repr=False, compare=False)
    fresh: bool = field(default=False, repr=False, compare=False)
    ownChange: bool = field(default=False, repr=False, compare=False)
    sourceStyle: Style | None = field(default=None, repr=False, compare=False)
    constraints: Constraints | None = field(default=None, repr=False, compare=False)
    origin: tuple[float, float] = field(default=(0.0, 0.0), repr=False, compare=False)
    lastSize: Size | None = field(default=None, repr=False, compare=False)
    layoutKey: tuple[object, ...] | None = field(default=None, repr=False, compare=False)

    @property
    def parent(self) -> Box | None:
        return self._parent() if self._parent is not None else None

    @parent.setter
    def parent(self, value: Box | None) -> None:
        self._parent = weakref.ref(value) if value is not None else None


@dataclass(frozen=True)
class Constraints:
    """The inputs of one ``_box`` call, reused for incremental layout."""

    forcedW: float | None
    forcedH: float | None
    availW: float
    availH: float
    stretch: bool


@dataclass
class _GridItem:
    box: Box
    row: int
    column: int
    width: float
    height: float
    marginT: float
    marginR: float
    marginB: float
    marginL: float
    span: int = 1
    rowSpan: int = 1


def _gridLine(value: object, columns: int) -> tuple[int | None, int]:
    """(0-based start or ``None`` for auto, span) for ``grid-column``/``grid-row``.

    *columns* is the explicit track count, used to resolve negative lines;
    with no explicit tracks a negative line is treated as auto.
    """
    if value is None:
        return None, 1
    parts = [part.strip().lower() for part in str(value).split("/")]

    def line(text: str) -> int | None:
        try:
            number = int(text)
        except ValueError:
            return None
        if number > 0:
            return number
        if number < 0 and columns + 2 + number > 0:
            return columns + 2 + number
        return None

    def span(text: str) -> int | None:
        if text.startswith("span"):
            try:
                return max(int(text[4:].strip()), 1)
            except ValueError:
                return None
        return None

    first = parts[0]
    second = parts[1] if len(parts) > 1 else "auto"
    start = line(first)
    count = span(first) or span(second)
    if start is not None and count is None:
        end = line(second)
        count = end - start if end is not None and end > start else 1
    return (start - 1 if start is not None else None), (count or 1)


def _placeGrid(items: list[Box], columns: int, rows: int) -> list[tuple[Box, int, int, int, int]]:
    """Row-major auto-placement with ``grid-column``/``grid-row`` lines and spans.

    Returns ``(box, row, column, rowSpan, columnSpan)``. Cells are tracked so
    spanning and explicitly placed items never overlap (sparse packing).
    """
    occupied: set[tuple[int, int]] = set()
    placements: list[tuple[Box, int, int, int, int]] = []
    cursorRow = cursorColumn = 0

    def fits(row: int, column: int, rowSpan: int, columnSpan: int) -> bool:
        if column + columnSpan > columns:
            return False
        return all(
            (r, c) not in occupied
            for r in range(row, row + rowSpan)
            for c in range(column, column + columnSpan)
        )

    for child in items:
        columnStart, columnSpan = _gridLine(child.style.gridColumn, columns)
        rowStart, rowSpan = _gridLine(child.style.gridRow, rows)
        columnSpan = min(columnSpan, columns)
        if columnStart is not None:
            columnStart = min(columnStart, columns - 1)
            columnSpan = min(columnSpan, columns - columnStart)
        if rowStart is not None:
            row = rowStart
            if columnStart is not None:
                column = columnStart
            else:
                column = next((c for c in range(columns) if fits(row, c, rowSpan, columnSpan)), 0)
        else:
            row, column = cursorRow, cursorColumn
            while True:
                if columnStart is not None:
                    if columnStart < column:
                        row, column = row + 1, 0
                        continue
                    column = columnStart
                if fits(row, column, rowSpan, columnSpan):
                    break
                column += 1
                if column + columnSpan > columns:
                    row, column = row + 1, 0
            cursorRow, cursorColumn = row, column + columnSpan
            if cursorColumn >= columns:
                cursorRow, cursorColumn = cursorRow + 1, 0
        for r in range(row, row + rowSpan):
            for c in range(column, column + columnSpan):
                occupied.add((r, c))
        placements.append((child, row, column, rowSpan, columnSpan))
    return placements


def _loadNative() -> tuple[Any, Any, Any] | None:
    """The Rust layout core, unless missing or disabled by ``RUO_LAYOUT=python``."""
    if os.environ.get("RUO_LAYOUT", "").strip().lower() == "python":
        return None
    try:
        from ruo_native import layout as nativeLayout
        from ruo_native import layout_instances as nativeInstances
        from ruo_native import layout_subtree as nativeSubtree
    except ImportError:
        return None
    return nativeLayout, nativeSubtree, nativeInstances


def nativeInstanceLayout() -> Any | None:
    """``ruo_native.layout_instances``, or None without the native core."""
    return _native[2] if _native is not None else None


def _nativeContext() -> tuple[Any, ...]:
    return (Frame, Size, Constraints, Percent, AUTO, MIN_CONTENT, MAX_CONTENT, FIT_CONTENT)


#: ``(layout, layout_subtree)`` of ``ruo_native``, or None. The native core
#: covers the common flex subset and returns a miss for anything else, so the
#: Python engine below stays the reference and the fallback.
_native = _loadNative()


def layout(
    root: Box,
    available: Size,
    measure: MeasureText,
    theme: Theme = DEFAULT_THEME,
    baseline: MeasureBaseline | None = None,
    env: Mapping[str, float] | None = None,
) -> None:
    """Lay out *root* and fill every ``frame``.

    *env* holds the platform values of CSS ``env()`` (safe-area insets, ...).
    The native core does not know them, so a layout that needs them stays in
    Python.
    """
    if (
        not env
        and _native is not None
        and _native[0](root, available.width, available.height, measure, _nativeContext())
    ):
        return
    engine = _Engine(measure, theme, env)
    engine.baseline = baseline
    engine.run(root, available)


def layoutSubtree(
    box: Box,
    measure: MeasureText,
    theme: Theme = DEFAULT_THEME,
    *,
    natural: bool = False,
    viewport: Size | None = None,
    reuseClean: bool = False,
    env: Mapping[str, float] | None = None,
) -> Size:
    """Re-run layout for *box* with the constraints of its previous layout.

    Used for incremental layout: only the changed subtree (and its ancestors
    when its size changes) is recomputed. With *natural*, the parent-imposed
    width and height are dropped, so the box measures itself again. With
    *reuseClean*, descendants whose ``fresh`` flag is False (the runtime kept
    them and their whole subtree) are moved instead of laid out again when
    their constraints did not change.
    """
    constraints = box.constraints
    if constraints is None:
        raise ValueError("box has never been laid out")
    if not env and _native is not None:
        size = _native[1](
            box,
            measure,
            _nativeContext(),
            natural,
            reuseClean,
            (viewport.width, viewport.height) if viewport is not None else None,
        )
        if size is not None:
            return Size(size[0], size[1])
    engine = _Engine(measure, theme, env)
    engine.reuseClean = reuseClean
    if viewport is not None:
        engine.rootFrame = Frame(0, 0, viewport.width, viewport.height)
    return engine._box(
        box,
        box.origin[0],
        box.origin[1],
        None if natural else constraints.forcedW,
        None if natural else constraints.forcedH,
        constraints.availW,
        constraints.availH,
        constraints.stretch,
    )


_LENGTH_UNITS = (
    "px",
    "em",
    "rem",
    "vw",
    "vh",
    "vmin",
    "vmax",
    "dvh",
    "dvw",
    "pt",
    "pc",
    "in",
    "cm",
    "mm",
    "q",
    "%",
)


def _unitToPx(value: float, unit: str, base: float, viewport: Size) -> float:
    if unit in ("", "px"):
        return value
    if unit == "%":
        return base * value / 100
    if unit in ("em", "rem"):
        return value * 16
    if unit == "vw":
        return viewport.width * value / 100
    if unit == "vh":
        return viewport.height * value / 100
    if unit == "dvh":
        return viewport.height * value / 100
    if unit == "dvw":
        return viewport.width * value / 100
    if unit == "vmin":
        return min(viewport.width, viewport.height) * value / 100
    if unit == "vmax":
        return max(viewport.width, viewport.height) * value / 100
    if unit == "pt":
        return value * 96 / 72
    if unit == "pc":
        return value * 16
    if unit == "in":
        return value * 96
    if unit == "cm":
        return value * 96 / 2.54
    if unit == "mm":
        return value * 96 / 25.4
    if unit == "q":
        return value * 96 / 101.6
    raise ValueError(f"unsupported unit {unit}")


def _lengthTokens(text: str) -> list[tuple[str, object]] | None:
    tokens: list[tuple[str, object]] = []
    index = 0
    while index < len(text):
        char = text[index]
        if char.isspace():
            index += 1
            continue
        if char in "+-*/(),":
            tokens.append(("op", char))
            index += 1
            continue
        if char.isdigit() or char == ".":
            end = index
            while end < len(text) and (text[end].isdigit() or text[end] == "."):
                end += 1
            number = float(text[index:end])
            unitStart = end
            while end < len(text) and (text[end].isalpha() or text[end] == "%"):
                end += 1
            tokens.append(("value", (number, text[unitStart:end].lower())))
            index = end
            continue
        if char.isalpha():
            end = index
            while end < len(text) and (text[end].isalpha() or text[end] == "-"):
                end += 1
            tokens.append(("func", text[index:end].lower()))
            index = end
            continue
        return None
    return tokens


class _LengthParser:
    """Recursive descent over CSS length math: calc(), min(), max(), clamp()."""

    def __init__(
        self,
        tokens: list[tuple[str, object]],
        base: float,
        viewport: Size,
        env: Mapping[str, float] | None = None,
    ) -> None:
        self.tokens = tokens
        self.index = 0
        self.base = base
        self.viewport = viewport
        self.env = env or {}

    def done(self) -> bool:
        return self.index == len(self.tokens)

    def parse(self) -> float:
        return self._expression()

    def _peek(self) -> tuple[str, object] | None:
        return self.tokens[self.index] if self.index < len(self.tokens) else None

    def _take(self) -> tuple[str, object]:
        token = self._peek()
        if token is None:
            raise ValueError("unexpected end of length")
        self.index += 1
        return token

    def _expect(self, symbol: str) -> None:
        if self._take() != ("op", symbol):
            raise ValueError(symbol)

    def _expression(self) -> float:
        value = self._term()
        while True:
            token = self._peek()
            if token is None or token[0] != "op":
                return value
            symbol = token[1]
            if not isinstance(symbol, str) or symbol not in "+-":
                return value
            self._take()
            right = self._term()
            value = value + right if symbol == "+" else value - right

    def _term(self) -> float:
        value = self._factor()
        while True:
            token = self._peek()
            if token is None or token[0] != "op":
                return value
            symbol = token[1]
            if not isinstance(symbol, str) or symbol not in "*/":
                return value
            self._take()
            right = self._factor()
            value = value * right if symbol == "*" else value / right

    def _factor(self) -> float:
        kind, payload = self._take()
        if kind == "value":
            assert isinstance(payload, tuple)
            number, unit = payload
            return _unitToPx(float(number), str(unit), self.base, self.viewport)
        if kind == "op" and payload == "-":
            return -self._factor()
        if kind == "op" and payload == "(":
            value = self._expression()
            self._expect(")")
            return value
        if kind == "func":
            self._expect("(")
            if payload == "round":
                return self._round()
            if payload == "env":
                return self._env()
            args = [self._expression()]
            while self._peek() == ("op", ","):
                self._take()
                args.append(self._expression())
            self._expect(")")
            if payload == "calc":
                if len(args) != 1:
                    raise ValueError("calc")
                return args[0]
            if payload == "min":
                return min(args)
            if payload == "max":
                return max(args)
            if payload == "clamp":
                if len(args) != 3:
                    raise ValueError("clamp")
                low, value, high = args
                return max(low, min(value, high))
            if payload == "abs" and len(args) == 1:
                return abs(args[0])
            if payload == "sign" and len(args) == 1:
                return float((args[0] > 0) - (args[0] < 0))
            if payload == "sqrt" and len(args) == 1:
                return math.sqrt(args[0])
            if payload == "exp" and len(args) == 1:
                return math.exp(args[0])
            if payload == "pow" and len(args) == 2:
                return math.pow(args[0], args[1])
            if payload == "hypot" and args:
                return math.hypot(*args)
            if payload == "log" and len(args) in (1, 2):
                return math.log(args[0]) if len(args) == 1 else math.log(args[0], args[1])
            if payload == "mod" and len(args) == 2:
                return args[0] - math.floor(args[0] / args[1]) * args[1]
            if payload == "rem" and len(args) == 2:
                return args[0] - math.trunc(args[0] / args[1]) * args[1]
            raise ValueError(str(payload))
        raise ValueError(kind)

    def _env(self) -> float:
        """CSS ``env(name[, fallback])``: a platform value, else the fallback."""
        token = self._take()
        if token[0] != "func":
            raise ValueError("env")
        name = str(token[1])
        fallback = 0.0
        if self._peek() == ("op", ","):
            self._take()
            fallback = self._expression()
        self._expect(")")
        return self.env.get(name, fallback)

    def _round(self) -> float:
        """CSS ``round([strategy,] value[, step])``."""
        strategy = "nearest"
        token = self._peek()
        if (
            token is not None
            and token[0] == "func"
            and token[1]
            in {
                "nearest",
                "up",
                "down",
                "to-zero",
            }
        ):
            saved = self.index
            self._take()
            if self._peek() == ("op", ","):
                strategy = str(token[1])
                self._take()
            else:
                self.index = saved
        value = self._expression()
        step = 1.0
        if self._peek() == ("op", ","):
            self._take()
            step = self._expression()
        self._expect(")")
        if step == 0:
            return value
        lower = math.floor(value / step) * step
        upper = math.ceil(value / step) * step
        if strategy == "up":
            return upper
        if strategy == "down":
            return lower
        if strategy == "to-zero":
            return math.trunc(value / step) * step
        return min((lower, upper), key=lambda candidate: (abs(candidate - value), -candidate))


def _evalLength(
    text: str, base: float, viewport: Size, env: Mapping[str, float] | None = None
) -> float | None:
    """Evaluate a CSS length expression, or ``None`` when unsupported."""
    tokens = _lengthTokens(text)
    if not tokens:
        return None
    parser = _LengthParser(tokens, base, viewport, env)
    try:
        value = parser.parse()
    except (ValueError, ZeroDivisionError):
        return None
    if not parser.done() or not math.isfinite(value):
        return None
    return value


def _trackTokens(template: str) -> list[str]:
    """Split a grid template, expanding ``repeat(n, ...)``."""
    tokens: list[str] = []
    index = 0
    while index < len(template):
        char = template[index]
        if char.isspace():
            index += 1
            continue
        if template.startswith("repeat(", index):
            depth = 1
            end = index + 7
            while end < len(template) and depth:
                if template[end] == "(":
                    depth += 1
                elif template[end] == ")":
                    depth -= 1
                end += 1
            inner = template[index + 7 : end - 1]
            countText, _, rest = inner.partition(",")
            try:
                count = int(countText.strip())
            except ValueError:
                count = 1
            tokens.extend(_trackTokens(rest) * max(count, 0))
            index = end
            continue
        end = index
        while end < len(template) and not template[end].isspace():
            end += 1
        tokens.append(template[index:end])
        index = end
    return tokens


def _trackLength(token: str, available: float) -> float:
    token = token.strip().lower()
    try:
        if token.endswith("%"):
            return available * float(token[:-1]) / 100
        if token.endswith("px"):
            return float(token[:-2])
        return float(token)
    except ValueError:
        return 0.0


def _parseTrack(token: str, available: float) -> tuple[str, float, float]:
    """(kind, value, minimum) for one grid track token."""
    token = token.strip().lower()
    if token.startswith("minmax(") and token.endswith(")"):
        parts = [part.strip() for part in token[7:-1].split(",", 1)]
        minimum = _trackLength(parts[0], available) if parts else 0.0
        kind, value, _ = _parseTrack(parts[1] if len(parts) > 1 else "auto", available)
        if kind == "fr":
            return "fr", value, minimum
        return "px", max(value, minimum), 0.0
    if token.endswith("fr"):
        try:
            return "fr", float(token[:-2]), 0.0
        except ValueError:
            return "fr", 1.0, 0.0
    if token.endswith("%"):
        return "px", _trackLength(token, available), 0.0
    if token.endswith("px"):
        return "px", _trackLength(token, available), 0.0
    if token in {"auto", "min-content", "max-content", "fit-content"}:
        return "fr", 1.0, 0.0
    try:
        return "px", float(token), 0.0
    except ValueError:
        return "fr", 1.0, 0.0


_ANCHOR_FUNCTION = re.compile(r"anchor\(\s*(--[\w-]+)?\s*([\w-]*)\s*\)", re.IGNORECASE)


def _anchorLength(
    value: Any,
    prop: str,
    containing: Frame,
    anchorFrame: Frame | None,
) -> Any:
    """Resolve ``anchor(<name>? <side>)`` for one inset property."""
    if not isinstance(value, str) or "anchor(" not in value.lower():
        return value
    axis = "y" if prop in ("top", "bottom") else "x"

    def replace(match: re.Match[str]) -> str:
        if anchorFrame is None:
            return "0px"
        side = (match.group(2) or prop).lower()
        if axis == "y":
            if side in ("top", "start"):
                point = anchorFrame.y
            elif side in ("bottom", "end"):
                point = anchorFrame.y + anchorFrame.height
            else:
                point = anchorFrame.y + anchorFrame.height / 2
            length = (
                point - containing.y if prop == "top" else containing.y + containing.height - point
            )
        else:
            if side in ("left", "start"):
                point = anchorFrame.x
            elif side in ("right", "end"):
                point = anchorFrame.x + anchorFrame.width
            else:
                point = anchorFrame.x + anchorFrame.width / 2
            length = (
                point - containing.x if prop == "left" else containing.x + containing.width - point
            )
        return f"{length:g}px"

    return _ANCHOR_FUNCTION.sub(replace, value)


_ANCHOR_SIZE_FUNCTION = re.compile(r"anchor-size\(\s*(--[\w-]+)?\s*([\w-]*)\s*\)", re.IGNORECASE)


def _anchorSize(value: Any, prop: str, anchorFrame: Frame | None) -> Any:
    """Resolve ``anchor-size(<name>? width|height|inline|block)``."""
    if not isinstance(value, str) or "anchor-size(" not in value.lower():
        return value

    def replace(match: re.Match[str]) -> str:
        if anchorFrame is None:
            return "0px"
        side = (match.group(2) or prop).lower()
        if side in ("width", "inline"):
            return f"{anchorFrame.width:g}px"
        if side in ("height", "block"):
            return f"{anchorFrame.height:g}px"
        return "0px"

    return _ANCHOR_SIZE_FUNCTION.sub(replace, value)


class _Engine:
    def __init__(
        self, measure: MeasureText, theme: Theme, env: Mapping[str, float] | None = None
    ) -> None:
        self.measure = measure
        self.theme = theme
        #: Platform values of CSS ``env()``, empty when none are provided.
        self.env = env or {}
        #: Incremental runs skip unchanged subtrees whose constraints match.
        self.reuseClean = False
        self.baseline: MeasureBaseline | None = None
        self.rootFrame = Frame(0, 0, 0, 0)
        self._intrinsicCache: dict[tuple[int, float], float] = {}
        self._minContentCache: dict[tuple[int, float], float] = {}
        self._edgesCache: dict[tuple[int, str, float], tuple[float, float, float, float]] = {}
        self._borderCache: dict[tuple[int, float], tuple[float, float, float, float]] = {}

    def run(self, root: Box, available: Size) -> None:
        self.rootFrame = Frame(0, 0, available.width, available.height)
        self._box(root, 0, 0, None, None, available.width, available.height, True)

    # -- helpers -----------------------------------------------------------

    def _evaluateLength(self, value: object, base: float) -> float | None:
        """CSS math and viewport units, before the theme's simple values."""
        if not isinstance(value, str):
            return None
        text = value.strip().lower()
        if not (
            text.startswith(
                (
                    "calc(",
                    "min(",
                    "max(",
                    "clamp(",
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
                    "env(",
                )
            )
            or any(unit in text for unit in ("vw", "vh", "vmin", "vmax", "dvh"))
        ):
            return None
        return _evalLength(text, base, Size(self.rootFrame.width, self.rootFrame.height), self.env)

    def _len(self, value: LengthInput, base: float) -> float | None:
        if value is None:
            return None
        if isinstance(value, (int, float)):
            return float(value)
        if isinstance(value, Percent):
            return base * value.value / 100
        evaluated = self._evaluateLength(value, base)
        if evaluated is not None:
            return evaluated
        resolved = self.theme.resolveLength(value)
        if isinstance(resolved, Percent):
            return base * resolved.value / 100
        if isinstance(resolved, float):
            return resolved
        return None

    def _horizontalExtra(self, style: Style, available: float) -> float:
        _padT, padR, _padB, padL = self._edges(style, "padding", available)
        _borderT, borderR, _borderB, borderL = self._borderEdges(style, available)
        return padL + padR + borderL + borderR

    def _intrinsicWidth(self, box: Box, available: float) -> float:
        key = (id(box), available)
        cached = self._intrinsicCache.get(key)
        if cached is not None:
            return cached
        value = self._computeIntrinsicWidth(box, available)
        self._intrinsicCache[key] = value
        return value

    def _computeIntrinsicWidth(self, box: Box, available: float) -> float:
        extra = self._horizontalExtra(box.style, available)
        if box.text is not None and not box.children:
            return self.measure(box.text, box.style, 0).width + extra
        widths: list[float] = []
        for child in box.children:
            if child.style.display == "none" or child.style.position in ("absolute", "fixed"):
                continue
            w = self._len(child.style.width, available)
            if w is None:
                w = self._intrinsicWidth(child, available)
            m = self._edges(child.style, "margin", available)
            widths.append(w + m[1] + m[3])
        if not widths:
            return extra
        direction = box.style.flexDirection or "column"
        if box.style.display == "block":
            # Inline-level children flow on one line: the max-content width is
            # their sum, like a browser's inline formatting context.
            inlineFlow = all(
                self._isInlineBox(child)
                for child in box.children
                if child.style.display != "none"
                and child.style.position not in ("absolute", "fixed")
            )
            direction = "row" if inlineFlow else "column"
        if direction in ("row", "row-reverse") and box.style.flexWrap != "wrap":
            gap = (
                self._len(
                    box.style.columnGap if box.style.columnGap is not None else box.style.gap,
                    available,
                )
                or 0.0
            )
            return sum(widths) + gap * max(len(widths) - 1, 0) + extra
        return max(widths) + extra

    def _minContentWidth(self, box: Box, available: float) -> float:
        """The narrowest a box can be without overflowing its content."""
        key = (id(box), available)
        cached = self._minContentCache.get(key)
        if cached is not None:
            return cached
        value = self._computeMinContentWidth(box, available)
        self._minContentCache[key] = value
        return value

    def _computeMinContentWidth(self, box: Box, available: float) -> float:
        extra = self._horizontalExtra(box.style, available)
        if box.text is not None and not box.children:
            words = box.text.split()
            widest = max((self.measure(word, box.style, 0).width for word in words), default=0.0)
            return widest + extra
        widths: list[float] = []
        for child in box.children:
            if child.style.display == "none" or child.style.position in ("absolute", "fixed"):
                continue
            explicit = self._len(child.style.width, available)
            minimum = self._minContentWidth(child, available)
            m = self._edges(child.style, "margin", available)
            widths.append((minimum if explicit is None else min(explicit, minimum)) + m[1] + m[3])
        if not widths:
            return extra
        direction = box.style.flexDirection or "column"
        if direction in ("row", "row-reverse") and box.style.flexWrap != "wrap":
            return sum(widths) + extra
        return max(widths) + extra

    def _contentWidth(self, box: Box, keyword: object, available: float) -> float | None:
        if keyword is MAX_CONTENT:
            return self._intrinsicWidth(box, available)
        if keyword is MIN_CONTENT:
            return self._minContentWidth(box, available)
        if keyword is FIT_CONTENT:
            min_w = self._minContentWidth(box, available)
            max_w = self._intrinsicWidth(box, available)
            return max(min_w, min(max_w, available))
        return None

    def _resolveBoxSize(self, value: LengthInput, box: Box, available: float) -> float | None:
        evaluated = self._evaluateLength(value, available)
        if evaluated is not None:
            return max(evaluated, 0.0)
        resolved = self.theme.resolveLength(value)
        if isinstance(resolved, Percent):
            return available * resolved.value / 100
        if isinstance(resolved, float):
            return resolved
        if resolved in (MIN_CONTENT, MAX_CONTENT, FIT_CONTENT):
            return self._contentWidth(box, resolved, available)
        return None

    def _autoMarginSides(self, style: Style, axis: str) -> tuple[bool, bool]:
        """Whether the start/end margins on *axis* are ``auto``."""
        if axis == "x":
            sides, axis_value = ("Left", "Right"), style.marginHorizontal
        else:
            sides, axis_value = ("Top", "Bottom"), style.marginVertical
        flags: list[bool] = []
        for side in sides:
            value = getattr(style, f"margin{side}")
            if value is None:
                value = axis_value
            if value is None:
                value = style.margin
            flags.append(isinstance(value, str) and value.strip().lower() == "auto")
        return flags[0], flags[1]

    def _borderEdges(self, style: Style, base: float) -> tuple[float, float, float, float]:
        """(top, right, bottom, left) border widths in CSS pixels."""
        key = (id(style), base)
        cached = self._borderCache.get(key)
        if cached is not None:
            return cached
        uniform = max(self._len(style.borderWidth, base) or 0.0, 0.0)

        def side(value: LengthInput) -> float:
            if value is None:
                return uniform
            return max(self._len(value, base) or 0.0, 0.0)

        edges = (
            side(style.borderTopWidth),
            side(style.borderRightWidth),
            side(style.borderBottomWidth),
            side(style.borderLeftWidth),
        )
        self._borderCache[key] = edges
        return edges

    def _edges(self, style: Style, prefix: str, base: float) -> tuple[float, float, float, float]:
        key = (id(style), prefix, base)
        cached = self._edgesCache.get(key)
        if cached is not None:
            return cached
        shorthand = getattr(style, prefix)
        horizontal = getattr(style, f"{prefix}Horizontal", None)
        vertical = getattr(style, f"{prefix}Vertical", None)
        start = getattr(style, f"{prefix}Start", None)
        end = getattr(style, f"{prefix}End", None)
        out: list[float] = []
        for side, axis, logical in (
            ("Top", vertical, None),
            ("Right", horizontal, end),
            ("Bottom", vertical, None),
            ("Left", horizontal, start),
        ):
            specific = getattr(style, prefix + side)
            value = specific
            if value is None:
                value = logical
            if value is None:
                value = axis
            if value is None:
                value = shorthand
            # margin: auto is treated as 0 in layout sizing; alignment handles centering.
            if isinstance(value, str) and value.strip().lower() == "auto":
                out.append(0.0)
                continue
            out.append(self._len(value, base) or 0.0)
        edges = (out[0], out[1], out[2], out[3])
        self._edgesCache[key] = edges
        return edges

    def _flex(self, style: Style) -> tuple[float, float, LengthInput]:
        """Resolve flex shorthand to (grow, shrink, basis) using web semantics."""
        grow = style.flexGrow
        shrink = style.flexShrink
        basis = style.flexBasis
        flex = style.flex
        if flex is not None:
            if isinstance(flex, (int, float)):
                value = float(flex)
                if value > 0:
                    grow = value if grow is None else grow
                    shrink = 1.0 if shrink is None else shrink
                    basis = 0.0 if basis is None else basis
                elif value == 0:
                    grow = 0.0 if grow is None else grow
                    shrink = 1.0 if shrink is None else shrink
                    basis = "auto" if basis is None else basis
                else:
                    grow = 0.0 if grow is None else grow
                    shrink = 1.0 if shrink is None else shrink
                    basis = "auto" if basis is None else basis
            elif isinstance(flex, str):
                token = flex.strip().lower()
                if token == "auto":
                    grow, shrink, basis = 1.0, 1.0, "auto"
                elif token in {"none", "initial"}:
                    grow = 0.0
                    shrink = 0.0 if token == "none" else 1.0
                    basis = "auto"
                else:
                    try:
                        return self._flex(
                            Style(
                                flex=float(token), flexGrow=grow, flexShrink=shrink, flexBasis=basis
                            )
                        )
                    except ValueError:
                        basis = flex if basis is None else basis
        return (grow or 0.0, 1.0 if shrink is None else shrink, "auto" if basis is None else basis)

    def _clamp(self, value: float, style: Style, base: float, axis: str) -> float:
        if axis == "w":
            low, high = self._len(style.minWidth, base), self._len(style.maxWidth, base)
        else:
            low, high = self._len(style.minHeight, base), self._len(style.maxHeight, base)
        if low is not None:
            value = max(value, low)
        if high is not None:
            value = min(value, high)
        return value

    def _alignName(self, value: str | None) -> str:
        if value is None:
            return "stretch"
        v = value.strip().lower()
        aliases = {
            "start": "flex-start",
            "end": "flex-end",
            "self-start": "flex-start",
            "self-end": "flex-end",
            "normal": "stretch",
        }
        return aliases.get(v, v)

    def _justify(self, mode: str, free: float, count: int) -> tuple[float, float]:
        if free <= 0 or count == 0:
            return 0.0, 0.0
        mode = self._alignName(mode)
        if mode == "center":
            return free / 2, 0.0
        if mode in {"flex-end", "end", "right"}:
            return free, 0.0
        if mode == "space-between" and count > 1:
            return 0.0, free / (count - 1)
        if mode == "space-around":
            return free / count / 2, free / count
        if mode == "space-evenly":
            return free / (count + 1), free / (count + 1)
        return 0.0, 0.0

    # -- main --------------------------------------------------------------

    def _box(
        self,
        box: Box,
        x: float,
        y: float,
        forcedW: float | None,
        forcedH: float | None,
        availW: float,
        availH: float,
        stretch: bool = False,
    ) -> Size:
        constraints = Constraints(forcedW, forcedH, availW, availH, stretch)
        if (
            self.reuseClean
            and not box.fresh
            and box.lastSize is not None
            and box.frame is not None
            and box.constraints == constraints
        ):
            # A reused subtree (``fresh`` is False only when the runtime kept
            # the box and, transitively, its children) laid out under the same
            # constraints lands on the same frames: just move it.
            return self._placeMeasured(box, x, y)
        box.origin = (x, y)
        box.constraints = constraints
        size = self._computeBox(box, x, y, forcedW, forcedH, availW, availH, stretch)
        self._applyRelativeOffset(box, availW, availH)
        box.lastSize = size
        return size

    def _applyRelativeOffset(self, box: Box, availW: float, availH: float) -> None:
        """Offset a box visually without moving its siblings (CSS relative)."""
        style = box.style
        if style.position in ("absolute", "fixed", "sticky"):
            return
        left = self._len(style.left, availW)
        right = self._len(style.right, availW)
        top = self._len(style.top, availH)
        bottom = self._len(style.bottom, availH)
        dx = left if left is not None else (-right if right is not None else 0.0)
        dy = top if top is not None else (-bottom if bottom is not None else 0.0)
        if dx or dy:
            self._translateBox(box, dx, dy, updateOrigin=False)

    def _automaticMinWidth(self, box: Box, available: float) -> float:
        """CSS automatic minimum size of a flex item (min-width: auto)."""
        if box.style.overflow not in (None, "visible"):
            return 0.0
        content = self._minContentWidth(box, available)
        specified = self._resolveBoxSize(box.style.width, box, available)
        if specified is not None:
            return min(specified, content)
        return content

    def _shrinkFloor(self, child: Box, height: float, available: float) -> float:
        """CSS automatic minimum size of a flex item on the block axis.

        The floor is the item's min-content height: an empty box shrinks to
        its padding, a box with content keeps enough to hold it, and an
        explicit min-height always wins.
        """
        if child.style.overflow not in (None, "visible"):
            return 0.0
        minimum = self._len(child.style.minHeight, available)
        if minimum is not None:
            return minimum
        if child.text is not None and not child.children:
            return height
        return min(self._minContentHeight(child, available), height)

    def _minContentHeight(self, box: Box, available: float) -> float:
        """The shortest a box can be without overflowing its content."""
        if box.text is not None and not box.children:
            return self.measure(box.text, box.style, 0).height
        heights: list[float] = []
        for child in box.children:
            if child.style.display == "none" or child.style.position in ("absolute", "fixed"):
                continue
            explicit = self._len(child.style.height, available)
            minimum = self._minContentHeight(child, available)
            m = self._edges(child.style, "margin", available)
            heights.append((minimum if explicit is None else min(explicit, minimum)) + m[0] + m[2])
        direction = box.style.flexDirection or "column"
        if direction in ("column", "column-reverse"):
            return sum(heights)
        return max(heights, default=0.0)

    def _placeMeasured(self, box: Box, x: float, y: float, forcedH: float | None = None) -> Size:
        """Move an already laid out box instead of laying it out again.

        Only valid when the new forced height equals the measured height: the
        only difference with the previous call is then the position. The
        relative offset applied by the measure call is preserved.
        """
        dx = x - box.origin[0]
        dy = y - box.origin[1]
        if dx or dy:
            self._translateBox(box, dx, dy)
        size = box.lastSize or Size(0, 0)
        if forcedH is not None:
            box.constraints = Constraints(
                box.constraints.forcedW if box.constraints else None,
                forcedH,
                box.constraints.availW if box.constraints else 0.0,
                box.constraints.availH if box.constraints else 0.0,
                box.constraints.stretch if box.constraints else False,
            )
        return size

    def _translateBox(self, box: Box, dx: float, dy: float, *, updateOrigin: bool = True) -> None:
        frame = box.frame
        if frame is not None:
            box.frame = Frame(frame.x + dx, frame.y + dy, frame.width, frame.height)
        if updateOrigin:
            box.origin = (box.origin[0] + dx, box.origin[1] + dy)
        for child in box.children:
            self._translateBox(child, dx, dy, updateOrigin=updateOrigin)

    def _computeBox(
        self,
        box: Box,
        x: float,
        y: float,
        forcedW: float | None,
        forcedH: float | None,
        availW: float,
        availH: float,
        stretch: bool = False,
    ) -> Size:
        style = box.style
        if style.display == "none":
            box.frame = Frame(x, y, 0, 0)
            return Size(0, 0)

        padT, padR, padB, padL = self._edges(style, "padding", availW)
        borderT, borderR, borderB, borderL = self._borderEdges(style, availW)
        extraW = padL + padR + borderL + borderR
        extraH = padT + padB + borderT + borderB

        resolvedH = None if forcedH is not None else self.theme.resolveLength(style.height)
        width = forcedW if forcedW is not None else self._resolveBoxSize(style.width, box, availW)
        if width is None and stretch:
            width = availW
        # a percentage height needs a definite containing height; otherwise it
        # behaves like auto (CSS 2.1 §10.5).
        if (
            forcedH is None
            and availH <= 0
            and isinstance(self.theme.resolveLength(style.height), Percent)
        ):
            height = None
        else:
            height = (
                forcedH if forcedH is not None else self._resolveBoxSize(style.height, box, availH)
            )

        boxSizing = style.boxSizing or "border-box"

        def _boxAdjust(value: float | None, extra: float) -> float | None:
            if value is None:
                return None
            return value + extra if boxSizing == "content-box" else value

        width = _boxAdjust(width, extraW) if forcedW is None else width
        height = _boxAdjust(height, extraH) if forcedH is None else height

        if style.aspectRatio is not None:
            if width is not None and height is None:
                height = width / style.aspectRatio
            elif height is not None and width is None:
                width = height * style.aspectRatio

        if width is not None:
            width = self._clamp(width, style, availW, "w")
        if height is not None:
            height = self._clamp(height, style, availH, "h")

        contentW = max((width - extraW) if width is not None else availW, 0.0)
        contentH = max(height - extraH, 0.0) if height is not None else None

        # content-keyword heights are resolved after children layout.
        deferHeight = forcedH is None and resolvedH in (MIN_CONTENT, MAX_CONTENT, FIT_CONTENT)

        if contentH is None and not deferHeight:
            # An auto height bounded by min-height is definite for the
            # children: the browser lets flex items grow and stretch into it
            # (the root's min-height: 100dvh is the common case).
            minimumH = self._len(style.minHeight, availH)
            if minimumH is not None:
                contentH = max(minimumH - extraH, 0.0)

        if box.text is not None and not box.children:
            measured = self.measure(box.text, style, contentW)
            if width is None:
                width = self._clamp(measured.width + extraW, style, availW, "w")
            if height is None:
                height = self._clamp(measured.height + extraH, style, availH, "h")
            box.frame = Frame(x, y, width, height)
            return Size(width, height)

        innerX = x + padL + borderL
        innerY = y + padT + borderT
        for child in box.children:
            if child.style.display == "none":
                child.frame = Frame(0, 0, 0, 0)
        if style.display in ("grid", "inline-grid"):
            usedW, usedH = self._grid(box, innerX, innerY, contentW, contentH)
        else:
            usedW, usedH = self._flow(box, innerX, innerY, contentW, contentH)

        if width is None:
            width = self._clamp(usedW + extraW, style, availW, "w")
        if height is None or deferHeight:
            height = self._clamp(usedH + extraH, style, availH, "h")

        frame = Frame(x, y, width, height)
        box.frame = frame
        self._outOfFlow(box, frame, (borderT, borderR, borderB, borderL))
        return Size(width, height)

    # -- flow --------------------------------------------------------------

    def _flow(
        self, box: Box, x: float, y: float, contentW: float, contentH: float | None
    ) -> tuple[float, float]:
        style = box.style
        writingMode = (style.writingMode or "horizontal-tb").strip().lower()
        vertical = writingMode.startswith(("vertical", "sideways"))
        direction = style.flexDirection or "column"
        reverse = vertical and "rl" in writingMode
        if style.display == "block":
            direction = "row" if vertical else "column"
        items = [
            child
            for child in box.children
            if child.style.display != "none" and child.style.position not in ("absolute", "fixed")
        ]
        items.sort(key=lambda child: child.style.order or 0)
        rowGap = self._len(style.rowGap if style.rowGap is not None else style.gap, contentW) or 0.0
        colGap = (
            self._len(style.columnGap if style.columnGap is not None else style.gap, contentW)
            or 0.0
        )
        if direction in ("row", "row-reverse"):
            return self._row(box, items, x, y, contentW, contentH, colGap, rowGap, reverse=reverse)
        return self._column(box, items, x, y, contentW, contentH, rowGap, colGap)

    def _findAnchor(self, box: Box, name: str) -> Box | None:
        """Nearest laid-out box named *name* among siblings and ancestors."""
        current: Box | None = box
        seen: set[int] = set()
        while current is not None:
            for candidate in current.children:
                if id(candidate) in seen:
                    continue
                seen.add(id(candidate))
                if candidate.style.anchorName == name and candidate.frame is not None:
                    return candidate
            current = current.parent
        return None

    def _isInlineBox(self, child: Box) -> bool:
        if child.text is not None and not child.children:
            return True
        return child.style.display in ("inline", "inline-block", "inline-flex", "inline-grid")

    def _inlineFlow(
        self,
        box: Box,
        items: list[Box],
        x: float,
        y: float,
        contentW: float,
        contentH: float | None,
        gap: float,
    ) -> tuple[float, float]:
        """Lay inline-level children into line boxes with vertical-align."""
        lines: list[list[tuple[Box, float, float, float, float, str]]] = []
        current: list[tuple[Box, float, float, float, float, str]] = []
        used = 0.0
        for child in items:
            _marginT, marginR, _marginB, marginL = self._edges(child.style, "margin", contentW)
            available = max(contentW - used - marginL - marginR, 0.0)
            width = self._resolveBoxSize(child.style.width, child, contentW)
            if width is None:
                width = min(
                    self._intrinsicWidth(child, available or contentW), available or contentW
                )
            measured = self._box(
                child, 0.0, 0.0, width, None, available or contentW, contentH or 0.0
            )
            outer = marginL + width + marginR
            if current and used + outer > contentW:
                lines.append(current)
                current = []
                used = 0.0
                available = max(contentW - marginL - marginR, 0.0)
                measured = self._box(child, 0.0, 0.0, width, None, available, contentH or 0.0)
            alignment = str(child.style.verticalAlign or "baseline").strip().lower()
            current.append((child, width, measured.height, marginL, marginR, alignment))
            used += outer
        if current:
            lines.append(current)

        cursorY = y
        for line in lines:
            heights = [height for _c, _w, height, _l, _r, _v in line]
            baselineItems = [
                (child, height)
                for child, _w, height, _l, _r, value in line
                if value in ("baseline", "")
            ]

            def ascentOf(child: Box, height: float) -> float:
                if self.baseline is not None and child.text is not None:
                    measured = self.baseline(child.text, child.style, height)
                    if measured is not None:
                        return min(max(measured[0], 0.0), height)
                return height * 0.8

            maxAscent = max(
                (ascentOf(child, height) for child, height in baselineItems), default=0.0
            )
            maxDescent = max(
                (height - ascentOf(child, height) for child, height in baselineItems),
                default=0.0,
            )
            lineHeight = max(max(heights, default=0.0), maxAscent + maxDescent)
            rtlBase = (box.style.direction or "ltr").strip().lower() == "rtl"
            baseLevel = 1 if rtlBase else 0
            levels: list[int] = []
            for child, _width, _height, _marginL, _marginR, _alignment in line:
                childDirection = (
                    (child.style.direction or box.style.direction or "ltr").strip().lower()
                )
                runRtl = childDirection.startswith("rtl")
                levels.append(baseLevel if runRtl == rtlBase else baseLevel + 1)
            order = list(range(len(line)))
            highest = max(levels, default=0)
            lowestOdd = min((level for level in levels if level % 2 == 1), default=highest + 1)
            for level in range(highest, lowestOdd - 1, -1):
                index = 0
                while index < len(order):
                    if levels[order[index]] < level:
                        index += 1
                        continue
                    end = index
                    while end < len(order) and levels[order[end]] >= level:
                        end += 1
                    order[index:end] = reversed(order[index:end])
                    index = end
            ordered = [line[position] for position in order]
            totalWidth = sum(
                marginL + width + marginR for _c, width, _h, marginL, marginR, _a in ordered
            )
            cursorX = x + max(contentW - totalWidth, 0.0) if rtlBase else x
            for child, width, height, marginL, marginR, alignment in ordered:
                if alignment in ("top", "text-top"):
                    offset = 0.0
                elif alignment in ("bottom", "text-bottom"):
                    offset = lineHeight - height
                elif alignment == "middle":
                    offset = (lineHeight - height) / 2
                else:
                    offset = maxAscent - ascentOf(child, height)
                childX = cursorX + marginL
                cursorX += marginL + width + marginR
                self._box(
                    child,
                    childX,
                    cursorY + max(offset, 0.0),
                    width,
                    height,
                    contentW,
                    contentH or 0.0,
                )
            cursorY += lineHeight + gap
        return contentW, max(cursorY - y - gap, 0.0)

    def _column(
        self,
        box: Box,
        items: list[Box],
        x: float,
        y: float,
        contentW: float,
        contentH: float | None,
        mainGap: float,
        crossGap: float,
        wrapped: bool = False,
    ) -> tuple[float, float]:
        if (
            not wrapped
            and items
            and contentH is not None
            and box.style.flexWrap in ("wrap", "wrap-reverse")
        ):
            return self._columnWrap(box, items, x, y, contentW, contentH, mainGap, crossGap)
        if box.style.display == "block" and any(
            child.style.float in ("left", "right") for child in items
        ):
            return self._columnWithFloats(box, items, x, y, contentW, contentH, mainGap)
        if box.style.display == "block" and (box.style.columnCount or box.style.columnWidth):
            return self._multiColumn(box, items, x, y, contentW, contentH, crossGap)
        if (
            box.style.display == "block"
            and items
            and all(self._isInlineBox(item) for item in items)
        ):
            return self._inlineFlow(box, items, x, y, contentW, contentH, mainGap)
        align = (
            "stretch"
            if box.style.display == "block"
            else self._alignName(box.style.alignItems or "stretch")
        )
        margins = [self._edges(child.style, "margin", contentW) for child in items]
        widths: list[float] = []
        aligns: list[str] = []
        for index, child in enumerate(items):
            _, marginR, _, marginL = margins[index]
            childAlign = self._alignName(child.style.alignSelf or align)
            aligns.append(childAlign)
            width = self._resolveBoxSize(child.style.width, child, contentW)
            if width is None and childAlign == "stretch":
                width = max(contentW - marginL - marginR, 0.0)
            if width is None:
                width = min(
                    self._intrinsicWidth(child, contentW), max(contentW - marginL - marginR, 0.0)
                )
            widths.append(max(self._clamp(width, child.style, contentW, "w"), 0.0))

        heights = [
            self._box(child, 0, 0, widths[index], None, contentW, contentH or 0.0).height
            for index, child in enumerate(items)
        ]
        total = (
            sum(heights)
            + sum(margin[0] + margin[2] for margin in margins)
            + mainGap * max(len(items) - 1, 0)
        )
        grow = [self._flex(child.style)[0] for child in items]
        shrink = [self._flex(child.style)[1] for child in items]
        floors = [
            self._shrinkFloor(child, height, contentH or 0.0)
            for child, height in zip(items, heights, strict=False)
        ]
        finals = list(heights)
        if contentH is not None:
            free = contentH - total
            if free > 0 and any(grow):
                factors = sum(grow)
                finals = [
                    value + free * factor / factors
                    for value, factor in zip(heights, grow, strict=False)
                ]
            elif free < 0 and any(shrink):
                weights = [
                    value * (factor or 1.0) for value, factor in zip(heights, shrink, strict=False)
                ]
                factors = sum(weights)
                if factors:
                    finals = [
                        max(value + free * weight / factors, floor)
                        for value, weight, floor in zip(heights, weights, floors, strict=False)
                    ]
            finals = [
                self._clamp(value, child.style, contentH, "h")
                for value, child in zip(finals, items, strict=False)
            ]
            total = (
                sum(finals)
                + sum(margin[0] + margin[2] for margin in margins)
                + mainGap * max(len(items) - 1, 0)
            )
        autosY = [self._autoMarginSides(child.style, "y") for child in items]
        autoCountY = sum(int(start) + int(end) for start, end in autosY)
        freeAfter = (contentH if contentH is not None else total) - total
        autoSizeY = freeAfter / autoCountY if autoCountY and freeAfter > 0 else 0.0
        if autoSizeY:
            offset, extra = 0.0, 0.0
        else:
            offset, extra = self._justify(
                box.style.justifyContent or "flex-start", freeAfter, len(items)
            )
        cursor = y + offset
        maxRight = 0.0
        for index, child in enumerate(items):
            marginT, marginR, marginB, marginL = margins[index]
            topAuto, bottomAuto = autosY[index]
            if topAuto:
                marginT += autoSizeY
            if bottomAuto:
                marginB += autoSizeY
            leftAuto, rightAuto = self._autoMarginSides(child.style, "x")
            alignment = aligns[index]
            if (box.style.direction or "ltr").strip().lower() == "rtl":
                # RTL: the cross-start edge is on the right.
                if alignment in ("flex-start", "start", "stretch"):
                    alignment = "flex-end"
                elif alignment in ("flex-end", "end"):
                    alignment = "flex-start"
            if leftAuto and rightAuto:
                childX = x + (contentW - widths[index]) / 2
            elif leftAuto:
                childX = x + contentW - widths[index] - marginR
            elif rightAuto:
                childX = x + marginL
            elif alignment == "center":
                childX = x + marginL + (contentW - widths[index] - marginL - marginR) / 2
            elif alignment == "flex-end":
                childX = x + contentW - widths[index] - marginR
            else:
                childX = x + marginL
            if finals[index] == heights[index]:
                size = self._placeMeasured(child, childX, cursor + marginT, finals[index])
            else:
                size = self._box(
                    child,
                    childX,
                    cursor + marginT,
                    widths[index],
                    finals[index],
                    contentW,
                    contentH or 0.0,
                )
            cursor += marginT + size.height + marginB + mainGap + extra
            maxRight = max(maxRight, marginL + size.width + marginR)
        if box.style.flexDirection == "column-reverse":
            span = contentH if contentH is not None else total
            for child in items:
                frame = child.frame
                if frame is None:
                    continue
                delta = 2 * y + span - 2 * frame.y - frame.height
                if delta:
                    self._translateBox(child, 0, delta)
        return maxRight, contentH if contentH is not None else total

    def _columnWithFloats(
        self,
        box: Box,
        items: list[Box],
        x: float,
        y: float,
        contentW: float,
        contentH: float | None,
        mainGap: float,
    ) -> tuple[float, float]:
        """Block flow with left/right floats and ``clear``.

        Floats are taken out of normal flow and stack on their side; following
        block boxes are narrowed and shifted next to them until the floats'
        bottom edge is passed. This is a simplified CSS float model: no line
        boxes, shape-outside or float wrapping across text lines.
        """
        floats: list[tuple[str, Frame]] = []
        cursor = y
        maxRight = 0.0
        for child in items:
            side = child.style.float
            marginT, marginR, marginB, marginL = self._edges(child.style, "margin", contentW)
            if side in ("left", "right"):
                width = self._resolveBoxSize(child.style.width, child, contentW)
                if width is None:
                    width = self._intrinsicWidth(child, contentW)
                width = max(min(width, contentW - marginL - marginR), 0.0)
                top = cursor
                sameSide = [
                    frame
                    for floatSide, frame in floats
                    if floatSide == side and frame.y + frame.height > top
                ]
                if sameSide:
                    top = max(frame.y + frame.height for frame in sameSide)
                leftOffset = sum(
                    frame.width
                    for floatSide, frame in floats
                    if floatSide == "left" and frame.y + frame.height > top
                )
                rightOffset = sum(
                    frame.width
                    for floatSide, frame in floats
                    if floatSide == "right" and frame.y + frame.height > top
                )
                floatX = (
                    x + leftOffset + marginL
                    if side == "left"
                    else x + contentW - width - rightOffset - marginR
                )
                size = self._box(
                    child,
                    floatX,
                    top + marginT,
                    width,
                    None,
                    contentW,
                    contentH or 0.0,
                )
                floats.append(
                    (side, Frame(floatX, top + marginT, size.width, size.height + marginB))
                )
                maxRight = max(maxRight, floatX + size.width + marginR)
                continue

            clear = child.style.clear
            if clear in ("left", "both"):
                bottoms = [
                    frame.y + frame.height for floatSide, frame in floats if floatSide == "left"
                ]
                if bottoms:
                    cursor = max(cursor, max(bottoms))
            if clear in ("right", "both"):
                bottoms = [
                    frame.y + frame.height for floatSide, frame in floats if floatSide == "right"
                ]
                if bottoms:
                    cursor = max(cursor, max(bottoms))

            active = [
                (floatSide, frame)
                for floatSide, frame in floats
                if frame.y <= cursor < frame.y + frame.height
            ]
            leftWidth = sum(frame.width for floatSide, frame in active if floatSide == "left")
            rightWidth = sum(frame.width for floatSide, frame in active if floatSide == "right")
            available = max(contentW - leftWidth - rightWidth, 0.0)
            explicit = self._resolveBoxSize(child.style.width, child, contentW)
            width = (
                min(explicit, max(available - marginL - marginR, 0.0))
                if explicit is not None
                else max(available - marginL - marginR, 0.0)
            )
            size = self._box(
                child,
                x + leftWidth + marginL,
                cursor + marginT,
                width,
                None,
                contentW,
                contentH or 0.0,
            )
            cursor += marginT + size.height + marginB + mainGap
            maxRight = max(maxRight, leftWidth + marginL + size.width + marginR)

        floatBottom = max((frame.y + frame.height for _side, frame in floats), default=y)
        totalHeight = max(cursor - mainGap, floatBottom) - y
        return maxRight, totalHeight

    def _multiColumn(
        self,
        box: Box,
        items: list[Box],
        x: float,
        y: float,
        contentW: float,
        contentH: float | None,
        gap: float,
    ) -> tuple[float, float]:
        """CSS multi-column layout: balance items across columns."""
        count = int(box.style.columnCount or 0)
        columnWidth = self._len(box.style.columnWidth, contentW) if box.style.columnWidth else None
        if count <= 0 and columnWidth:
            count = max(int((contentW + gap) // (columnWidth + gap)), 1)
        count = max(count, 1)
        if count == 1:
            return self._column(box, items, x, y, contentW, contentH, 0.0, gap)
        width = max((contentW - gap * (count - 1)) / count, 0.0)

        heights: list[float] = []
        for child in items:
            children = [child]
            measured = self._column(
                Box(style=replaceStyle(box.style, columnCount=None, columnWidth=None)),
                children,
                0,
                0,
                width,
                None,
                0.0,
                gap,
            )[1]
            heights.append(measured)
        total = sum(heights)
        target = total / count
        columns: list[list[int]] = []
        current: list[int] = []
        used = 0.0
        for index, height in enumerate(heights):
            current.append(index)
            used += height
            if used >= target and len(columns) < count - 1:
                columns.append(current)
                current = []
                used = 0.0
        if current:
            columns.append(current)

        tallest = 0.0
        for columnIndex, indexes in enumerate(columns):
            columnX = x + columnIndex * (width + gap)
            cursor = y
            for itemIndex in indexes:
                child = items[itemIndex]
                size = self._box(child, columnX, cursor, width, None, width, contentH or 0.0)
                cursor += size.height
            tallest = max(tallest, cursor - y)
        return contentW, tallest

    def _columnWrap(
        self,
        box: Box,
        items: list[Box],
        x: float,
        y: float,
        contentW: float,
        contentH: float,
        mainGap: float,
        crossGap: float,
    ) -> tuple[float, float]:
        """Lay out wrapping columns: break items into columns, then place them."""
        widths: list[float] = []
        heights: list[float] = []
        for child in items:
            marginT, marginR, marginB, marginL = self._edges(child.style, "margin", contentW)
            width = self._resolveBoxSize(child.style.width, child, contentW)
            if width is None:
                width = self._intrinsicWidth(child, contentW)
            width = max(self._clamp(width, child.style, contentW, "w"), 0.0)
            measured = self._box(child, 0, 0, width, None, contentW, contentH).height
            widths.append(width + marginL + marginR)
            heights.append(measured + marginT + marginB)

        columns: list[list[int]] = []
        current: list[int] = []
        used = 0.0
        for index in range(len(items)):
            outer = heights[index]
            extra = mainGap if current else 0.0
            if current and used + extra + outer > contentH:
                columns.append(current)
                current = []
                used = 0.0
                extra = 0.0
            current.append(index)
            used += extra + outer
        if current:
            columns.append(current)
        if box.style.flexWrap == "wrap-reverse":
            columns.reverse()

        columnWidths = [max(widths[index] for index in column) for column in columns]
        alignContent, _justify = self._contentAlignment(box.style)
        totalW = sum(columnWidths) + crossGap * max(len(columns) - 1, 0)
        if (
            box.style.alignContent is None
            and box.style.placeContent is None
            and contentW > totalW
            and columnWidths
        ):
            # CSS default align-content: normal behaves as stretch: the extra
            # cross space is shared by the columns, like the browser.
            share = (contentW - totalW) / len(columnWidths)
            columnWidths = [columnW + share for columnW in columnWidths]
            totalW = contentW
        offsetX, extraGap = self._justify(alignContent, contentW - totalW, len(columns))
        crossGap += extraGap

        cursor = x + offsetX
        for column, columnW in zip(columns, columnWidths, strict=True):
            columnItems = [items[index] for index in column]
            self._column(
                box, columnItems, cursor, y, columnW, contentH, mainGap, crossGap, wrapped=True
            )
            cursor += columnW + crossGap
        return contentW, contentH

    def _flexBase(self, child: Box, available: float) -> float:
        _grow, _shrink, basis = self._flex(child.style)
        base = self._resolveBoxSize(child.style.width, child, available)
        if base is None and child.style.aspectRatio is not None:
            # A known height and an aspect ratio give the width (CSS).
            height = self._resolveBoxSize(child.style.height, child, available)
            if height is not None:
                base = height * child.style.aspectRatio
        basisLen = self._len(basis, available)
        if base is None:
            base = basisLen
        if base is None:
            base = self._intrinsicWidth(child, available)
        return max(base, 0.0)

    def _row(
        self,
        box: Box,
        items: list[Box],
        x: float,
        y: float,
        contentW: float,
        contentH: float | None,
        mainGap: float,
        crossGap: float,
        wrapped: bool = False,
        reverse: bool = False,
    ) -> tuple[float, float]:
        if not wrapped and items and box.style.flexWrap in ("wrap", "wrap-reverse"):
            return self._rowWrap(box, items, x, y, contentW, contentH, mainGap, crossGap)
        align = self._alignName(box.style.alignItems)
        margins = [self._edges(child.style, "margin", contentW) for child in items]
        bases = [self._flexBase(child, contentW) for child in items]

        total = (
            sum(bases)
            + sum(margin[1] + margin[3] for margin in margins)
            + mainGap * max(len(items) - 1, 0)
        )
        grows = [self._flex(child.style)[0] for child in items]
        shrinks = [self._flex(child.style)[1] for child in items]
        widths = list(bases)
        free = contentW - total
        if free > 0 and any(grows):
            factors = sum(grows)
            widths = [
                value + free * factor / factors for value, factor in zip(bases, grows, strict=False)
            ]
        elif free < 0 and any(shrinks):
            weights = [
                value * (factor or 1.0) for value, factor in zip(bases, shrinks, strict=False)
            ]
            factors = sum(weights)
            if factors:
                widths = [
                    value + free * weight / factors
                    for value, weight in zip(widths, weights, strict=False)
                ]
        # The automatic minimum size applies after flexing, like min-width:auto.
        widths = [
            max(value, self._automaticMinWidth(child, contentW))
            for value, child in zip(widths, items, strict=False)
        ]
        widths = [
            self._clamp(value, child.style, contentW, "w")
            for value, child in zip(widths, items, strict=False)
        ]
        total = (
            sum(widths)
            + sum(margin[1] + margin[3] for margin in margins)
            + mainGap * max(len(items) - 1, 0)
        )
        autos = [self._autoMarginSides(child.style, "x") for child in items]
        autoCount = sum(int(start) + int(end) for start, end in autos)
        freeAfter = contentW - total
        autoSize = freeAfter / autoCount if autoCount and freeAfter > 0 else 0.0
        if autoSize:
            # auto margins absorb the free space; alignment is ignored (CSS flexbox)
            offset, extra = 0.0, 0.0
        else:
            offset, extra = self._justify(
                box.style.justifyContent or "flex-start", freeAfter, len(items)
            )
        cursor = x + offset
        placed: list[tuple[Box, float, float, float, float]] = []
        heights: list[float] = []
        for index, child in enumerate(items):
            marginT, marginR, _, marginL = margins[index]
            leftAuto, rightAuto = autos[index]
            if leftAuto:
                marginL += autoSize
            if rightAuto:
                marginR += autoSize
            size = self._box(
                child, cursor + marginL, y + marginT, widths[index], None, contentW, contentH or 0.0
            )
            heights.append(size.height)
            placed.append((child, cursor + marginL, widths[index], marginT, marginR))
            cursor += marginL + widths[index] + marginR + mainGap + extra

        maxH = max(heights, default=0.0)
        # The line's cross size: the definite container height when there is
        # one (CSS aligns within the line, not within the tallest item).
        lineH = contentH if contentH is not None else maxH
        for (child, childX, childW, marginT, marginB), height in zip(placed, heights, strict=False):
            childAlign = child.style.alignSelf or align
            # CSS stretches only an auto cross size: an explicit height wins.
            autoHeight = self._resolveBoxSize(child.style.height, child, contentH or 0.0) is None
            if childAlign == "stretch" and contentH is not None and autoHeight:
                finalH = max(contentH - marginT - marginB, 0.0)
                if finalH == height:
                    self._placeMeasured(child, childX, y + marginT, finalH)
                else:
                    self._box(child, childX, y + marginT, childW, finalH, contentW, contentH)
            elif childAlign == "center":
                self._placeMeasured(child, childX, y + marginT + (lineH - height) / 2, height)
            elif childAlign == "flex-end":
                self._placeMeasured(child, childX, y + marginT + (lineH - height), height)
        if (
            reverse
            or box.style.flexDirection == "row-reverse"
            or (box.style.direction or "ltr").strip().lower() == "rtl"
        ):
            for child in items:
                frame = child.frame
                if frame is None:
                    continue
                delta = 2 * x + contentW - 2 * frame.x - frame.width
                if delta:
                    self._translateBox(child, delta, 0)
        return contentW, contentH if contentH is not None else maxH

    def _rowWrap(
        self,
        box: Box,
        items: list[Box],
        x: float,
        y: float,
        contentW: float,
        contentH: float | None,
        mainGap: float,
        crossGap: float,
    ) -> tuple[float, float]:
        """Lay out a wrapping row: break items into lines, then stack lines."""
        margins = [self._edges(child.style, "margin", contentW) for child in items]
        bases = [self._flexBase(child, contentW) for child in items]
        lines: list[list[int]] = []
        current: list[int] = []
        used = 0.0
        for index in range(len(items)):
            outer = bases[index] + margins[index][1] + margins[index][3]
            extra = mainGap if current else 0.0
            if current and used + extra + outer > contentW:
                lines.append(current)
                current = []
                used = 0.0
                extra = 0.0
            current.append(index)
            used += extra + outer
        if current:
            lines.append(current)
        if box.style.flexWrap == "wrap-reverse":
            lines.reverse()

        heights: list[float] = []
        for line in lines:
            lineItems = [items[index] for index in line]
            _width, lineH = self._row(
                box, lineItems, 0.0, 0.0, contentW, None, mainGap, crossGap, wrapped=True
            )
            heights.append(lineH)

        alignContent, _justify = self._contentAlignment(box.style)
        totalH = sum(heights) + crossGap * max(len(lines) - 1, 0)
        offsetY = 0.0
        if contentH is not None:
            if (
                box.style.alignContent is None
                and box.style.placeContent is None
                and contentH > totalH
                and heights
            ):
                # CSS default align-content: normal behaves as stretch: the
                # extra cross space is shared by the lines, like the browser.
                share = (contentH - totalH) / len(heights)
                heights = [height + share for height in heights]
                totalH = contentH
            offsetY, extraGap = self._justify(alignContent, contentH - totalH, len(lines))
            crossGap += extraGap

        cursor = y + offsetY
        for line, lineH in zip(lines, heights, strict=True):
            lineItems = [items[index] for index in line]
            self._row(box, lineItems, x, cursor, contentW, lineH, mainGap, crossGap, wrapped=True)
            cursor += lineH + crossGap
        return contentW, contentH if contentH is not None else totalH

    # -- grid --------------------------------------------------------------

    def _tracks(self, template: str | None, available: float, gap: float = 0.0) -> list[float]:
        if not template:
            return [available]
        specs = [_parseTrack(token, available) for token in _trackTokens(template)]
        if not specs:
            return [available]
        fixed = sum(value for kind, value, _minimum in specs if kind == "px")
        fractions = sum(value for kind, value, _minimum in specs if kind == "fr")
        # Fractions share what the fixed tracks and the gaps between tracks leave.
        remaining = max(available - fixed - gap * (len(specs) - 1), 0.0)
        return [
            max(
                minimum,
                value if kind == "px" else (remaining * value / fractions if fractions else 0.0),
            )
            for kind, value, minimum in specs
        ]

    def _itemsAlignment(self, style: Style) -> tuple[str, str]:
        """(align, justify) from align/justify-items and place-items."""
        align = self._alignName(style.alignItems)
        justify = self._alignName(style.justifyItems)
        if style.placeItems:
            parts = str(style.placeItems).split()
            if parts:
                align = self._alignName(parts[0])
                justify = self._alignName(parts[1]) if len(parts) > 1 else align
        return align, justify

    def _contentAlignment(self, style: Style) -> tuple[str, str]:
        """(align, justify) from align/justify-content and place-content."""
        align = self._alignName(style.alignContent or "start")
        justify = self._alignName(style.justifyContent or "start")
        if style.placeContent:
            parts = str(style.placeContent).split()
            if parts:
                align = self._alignName(parts[0])
                justify = self._alignName(parts[1]) if len(parts) > 1 else align
        return align, justify

    def _grid(
        self, box: Box, x: float, y: float, contentW: float, contentH: float | None
    ) -> tuple[float, float]:
        items = [
            child
            for child in box.children
            if child.style.display != "none" and child.style.position not in ("absolute", "fixed")
        ]
        items.sort(key=lambda child: child.style.order or 0)
        colGap = (
            self._len(
                box.style.columnGap if box.style.columnGap is not None else box.style.gap, contentW
            )
            or 0.0
        )
        rowGap = (
            self._len(box.style.rowGap if box.style.rowGap is not None else box.style.gap, contentW)
            or 0.0
        )
        tracks = self._tracks(box.style.gridTemplateColumns, contentW, colGap)
        columns = max(len(tracks), 1)
        align, justify = self._itemsAlignment(box.style)

        rowTracks = (
            self._tracks(box.style.gridTemplateRows, contentH or 0.0, rowGap)
            if box.style.gridTemplateRows
            else []
        )
        columnFlow = bool(rowTracks) and (box.style.gridAutoFlow or "").startswith("column")
        placements: list[tuple[Box, int, int, int, int]] = []
        if columnFlow:
            rows = len(rowTracks)
            for index, child in enumerate(items):
                placements.append((child, index % rows, index // rows, 1, 1))
        else:
            placements = _placeGrid(items, columns, len(rowTracks))
        neededColumns = max(
            (column + span for _child, _row, column, _rowSpan, span in placements), default=1
        )
        if neededColumns > len(tracks):
            remaining = max(contentW - sum(tracks) - colGap * max(len(tracks) - 1, 0), 0.0)
            extra = neededColumns - len(tracks)
            share = max((remaining - colGap * extra) / extra, 0.0)
            tracks.extend([share] * extra)
            columns = len(tracks)
        neededRows = max(
            (row + rowSpan for _child, row, _column, rowSpan, _span in placements), default=1
        )

        records: list[_GridItem] = []
        rowHeights: list[float] = [0.0] * neededRows
        spanning: list[tuple[int, int, float]] = []
        for child, rowIndex, columnIndex, rowSpan, span in placements:
            cellW = sum(tracks[columnIndex : columnIndex + span]) + colGap * (span - 1)
            marginT, marginR, marginB, marginL = self._edges(child.style, "margin", cellW)
            itemJustify = self._alignName(child.style.justifySelf or justify)
            explicit = self._resolveBoxSize(child.style.width, child, cellW)
            if itemJustify == "stretch" and explicit is None:
                width = max(cellW - marginL - marginR, 0.0)
            elif explicit is not None:
                width = min(explicit, max(cellW - marginL - marginR, 0.0))
            else:
                width = min(
                    self._intrinsicWidth(child, cellW),
                    max(cellW - marginL - marginR, 0.0),
                )
            size = self._box(child, 0, 0, width, None, cellW, contentH or 0.0)
            records.append(
                _GridItem(
                    child,
                    rowIndex,
                    columnIndex,
                    width,
                    size.height,
                    marginT,
                    marginR,
                    marginB,
                    marginL,
                    span,
                    rowSpan,
                )
            )
            outer = size.height + marginT + marginB
            if rowSpan == 1:
                rowHeights[rowIndex] = max(rowHeights[rowIndex], outer)
            else:
                spanning.append((rowIndex, rowSpan, outer))
        for index in range(min(len(rowTracks), neededRows)):
            rowHeights[index] = rowTracks[index]
        for rowIndex, rowSpan, outer in spanning:
            # A spanning item grows its last auto row by what the rows lack.
            covered = sum(rowHeights[rowIndex : rowIndex + rowSpan]) + rowGap * (rowSpan - 1)
            last = rowIndex + rowSpan - 1
            if outer > covered and last >= len(rowTracks):
                rowHeights[last] += outer - covered

        alignContent, justifyContent = self._contentAlignment(box.style)
        totalH = sum(rowHeights) + rowGap * max(len(rowHeights) - 1, 0)
        offsetY = 0.0
        if contentH is not None:
            if (
                box.style.alignContent is None
                and box.style.placeContent is None
                and contentH > totalH
                and rowHeights
            ):
                # CSS default align-content: normal behaves as stretch for
                # grid: the extra space is shared by the rows, like the browser.
                share = (contentH - totalH) / len(rowHeights)
                rowHeights = [height + share for height in rowHeights]
                totalH = contentH
            offsetY, extraRow = self._justify(alignContent, contentH - totalH, len(rowHeights))
            rowGap += extraRow
        totalW = sum(tracks) + colGap * max(columns - 1, 0)
        offsetX, extraCol = self._justify(justifyContent, contentW - totalW, columns)
        colGap += extraCol

        trackX: list[float] = []
        cursorX = x + offsetX
        for track in tracks:
            trackX.append(cursorX)
            cursorX += track + colGap
        rowY: list[float] = []
        cursorY = y + offsetY
        for rowH in rowHeights:
            rowY.append(cursorY)
            cursorY += rowH + rowGap

        for item in records:
            child = item.box
            cellW = sum(tracks[item.column : item.column + item.span]) + colGap * (item.span - 1)
            cellX = trackX[item.column]
            cellY = rowY[item.row]
            rowH = sum(rowHeights[item.row : item.row + item.rowSpan]) + rowGap * (item.rowSpan - 1)
            itemAlign = self._alignName(child.style.alignSelf or align)
            itemJustify = self._alignName(child.style.justifySelf or justify)
            if itemJustify == "center":
                childX = (
                    cellX + item.marginL + (cellW - item.marginL - item.marginR - item.width) / 2
                )
            elif itemJustify == "flex-end":
                childX = cellX + cellW - item.marginR - item.width
            else:
                childX = cellX + item.marginL
            if itemAlign == "stretch" and child.style.height is None:
                finalH = max(rowH - item.marginT - item.marginB, 0.0)
                childY = cellY + item.marginT
                if finalH == item.height:
                    self._placeMeasured(child, childX, childY, finalH)
                else:
                    self._box(child, childX, childY, item.width, finalH, cellW, contentH or 0.0)
            elif itemAlign == "center":
                childY = (
                    cellY + item.marginT + (rowH - item.marginT - item.marginB - item.height) / 2
                )
                self._placeMeasured(child, childX, childY, item.height)
            elif itemAlign == "flex-end":
                childY = cellY + rowH - item.marginB - item.height
                self._placeMeasured(child, childX, childY, item.height)
            else:
                childY = cellY + item.marginT
                self._placeMeasured(child, childX, childY, item.height)

        return contentW, contentH if contentH is not None else totalH

    # -- out of flow -------------------------------------------------------

    def _outOfFlow(self, box: Box, frame: Frame, border: tuple[float, float, float, float]) -> None:
        borderT, borderR, borderB, borderL = border
        for child in box.children:
            position = child.style.position
            if position not in ("absolute", "fixed") or child.style.display == "none":
                continue
            if position == "fixed":
                containing = self.rootFrame
            else:
                containing = Frame(
                    frame.x + borderL,
                    frame.y + borderT,
                    frame.width - borderL - borderR,
                    frame.height - borderT - borderB,
                )
            fallbacks = child.style.positionTryStyles or ()
            attempts = (child.style, *(mergeStyles(child.style, item) for item in fallbacks))

            def place(
                attempt: Style,
                child: Box = child,
                containing: Frame = containing,
                box: Box = box,
            ) -> Frame | None:
                anchorName = attempt.positionAnchor
                anchorFrame = None
                if isinstance(anchorName, str) and anchorName:
                    anchorBox = self._findAnchor(box, anchorName)
                    if anchorBox is not None:
                        anchorFrame = anchorBox.frame
                if anchorFrame is not None:
                    resolved = {
                        prop: _anchorLength(getattr(attempt, prop), prop, containing, anchorFrame)
                        for prop in ("top", "right", "bottom", "left")
                        if getattr(attempt, prop) is not None
                    }
                    for prop in ("width", "height"):
                        if getattr(attempt, prop) is not None:
                            resolved[prop] = _anchorSize(getattr(attempt, prop), prop, anchorFrame)
                    attempt = replaceStyle(attempt, **resolved)
                inset = attempt.inset
                left = self._len(
                    attempt.left if attempt.left is not None else inset, containing.width
                )
                right = self._len(
                    attempt.right if attempt.right is not None else inset, containing.width
                )
                top = self._len(
                    attempt.top if attempt.top is not None else inset, containing.height
                )
                bottom = self._len(
                    attempt.bottom if attempt.bottom is not None else inset,
                    containing.height,
                )
                width = self._len(attempt.width, containing.width)
                height = self._len(attempt.height, containing.height)
                if width is None and left is not None and right is not None:
                    width = max(containing.width - left - right, 0.0)
                if height is None and top is not None and bottom is not None:
                    height = max(containing.height - top - bottom, 0.0)
                marginT, marginR, marginB, marginL = self._edges(
                    attempt, "margin", containing.width
                )
                childX = containing.x + (left if left is not None else 0.0) + marginL
                childY = containing.y + (top if top is not None else 0.0) + marginT
                if left is None and right is not None and width is not None:
                    childX = containing.x + containing.width - right - width - marginR
                if top is None and bottom is not None and height is not None:
                    childY = containing.y + containing.height - bottom - height - marginB
                self._box(
                    child,
                    childX,
                    childY,
                    width,
                    height,
                    containing.width,
                    containing.height,
                )
                placed = child.frame
                if placed is not None:
                    # An auto-sized box still anchors to bottom/right after
                    # its measured size is known.
                    if top is None and bottom is not None:
                        desiredY = (
                            containing.y + containing.height - bottom - placed.height - marginB
                        )
                        if desiredY != placed.y:
                            self._translateBox(child, 0, desiredY - placed.y)
                    if left is None and right is not None:
                        desiredX = containing.x + containing.width - right - placed.width - marginR
                        if desiredX != placed.x:
                            self._translateBox(child, desiredX - placed.x, 0)
                return child.frame

            def fits(placed: Frame, containing: Frame = containing) -> bool:
                return (
                    placed.x >= containing.x - 0.5
                    and placed.y >= containing.y - 0.5
                    and placed.x + placed.width <= containing.x + containing.width + 0.5
                    and placed.y + placed.height <= containing.y + containing.height + 0.5
                )

            order = str(child.style.positionTryOrder or "").strip().lower()
            ordered = order in (
                "most-width",
                "most-height",
                "most-block-size",
                "most-inline-size",
            )
            if ordered:
                best: tuple[float, Style] | None = None
                for attempt in attempts:
                    placed = place(attempt)
                    if placed is None or not fits(placed):
                        continue
                    score = (
                        placed.width
                        if order in ("most-width", "most-inline-size")
                        else placed.height
                    )
                    if best is None or score > best[0]:
                        best = (score, attempt)
                if best is not None:
                    place(best[1])
            else:
                for attempt in attempts:
                    placed = place(attempt)
                    if placed is None or fits(placed) or attempt is attempts[-1]:
                        break
