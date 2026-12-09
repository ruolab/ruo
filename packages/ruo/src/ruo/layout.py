"""Flexbox, grid and block layout in pure Python.

The engine is shared by every backend, so an app lays out identically on all
platforms. Text is measured through a callback provided by the host.
"""

from __future__ import annotations

from collections.abc import Callable
from dataclasses import dataclass, field

from ruo.style import DEFAULT_THEME, LengthInput, Percent, Style, Theme

__all__ = ["Box", "Frame", "MeasureText", "Size", "layout"]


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


@dataclass
class Box:
    """A layout node: style, optional text and children."""

    style: Style = field(default_factory=Style)
    text: str | None = None
    children: list[Box] = field(default_factory=list)
    frame: Frame | None = None


def layout(root: Box, available: Size, measure: MeasureText, theme: Theme = DEFAULT_THEME) -> None:
    """Lay out *root* and fill every ``frame``."""
    _Engine(measure, theme).run(root, available)


class _Engine:
    def __init__(self, measure: MeasureText, theme: Theme) -> None:
        self.measure = measure
        self.theme = theme
        self.rootFrame = Frame(0, 0, 0, 0)

    def run(self, root: Box, available: Size) -> None:
        self.rootFrame = Frame(0, 0, available.width, available.height)
        self._box(root, 0, 0, None, None, available.width, available.height, True)

    # -- helpers -----------------------------------------------------------

    def _len(self, value: LengthInput, base: float) -> float | None:
        resolved = self.theme.resolveLength(value)
        if isinstance(resolved, Percent):
            return base * resolved.value / 100
        if isinstance(resolved, float):
            return resolved
        return None

    def _edges(self, style: Style, prefix: str, base: float) -> tuple[float, float, float, float]:
        shorthand = getattr(style, prefix)
        out: list[float] = []
        for side in ("Top", "Right", "Bottom", "Left"):
            specific = getattr(style, prefix + side)
            out.append(self._len(specific if specific is not None else shorthand, base) or 0.0)
        return (out[0], out[1], out[2], out[3])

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

    def _justify(self, mode: str, free: float, count: int) -> tuple[float, float]:
        if free <= 0 or count == 0:
            return 0.0, 0.0
        if mode == "center":
            return free / 2, 0.0
        if mode == "flex-end":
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
        style = box.style
        if style.display == "none":
            box.frame = Frame(x, y, 0, 0)
            return Size(0, 0)

        padT, padR, padB, padL = self._edges(style, "padding", availW)
        border = self._len(style.borderWidth, availW) or 0.0
        extraW = padL + padR + 2 * border
        extraH = padT + padB + 2 * border

        width = forcedW if forcedW is not None else self._len(style.width, availW)
        if width is None and stretch:
            width = availW
        height = forcedH if forcedH is not None else self._len(style.height, availH)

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

        if box.text is not None and not box.children:
            measured = self.measure(box.text, style, contentW)
            if width is None:
                width = self._clamp(measured.width + extraW, style, availW, "w")
            if height is None:
                height = self._clamp(measured.height + extraH, style, availH, "h")
            box.frame = Frame(x, y, width, height)
            return Size(width, height)

        innerX = x + padL + border
        innerY = y + padT + border
        for child in box.children:
            if child.style.display == "none":
                child.frame = Frame(0, 0, 0, 0)
        if style.display == "grid":
            usedW, usedH = self._grid(box, innerX, innerY, contentW, contentH)
        else:
            usedW, usedH = self._flow(box, innerX, innerY, contentW, contentH)

        if width is None:
            width = self._clamp(usedW + extraW, style, availW, "w")
        if height is None:
            height = self._clamp(usedH + extraH, style, availH, "h")

        frame = Frame(x, y, width, height)
        box.frame = frame
        self._outOfFlow(box, frame, border)
        return Size(width, height)

    # -- flow --------------------------------------------------------------

    def _flow(
        self, box: Box, x: float, y: float, contentW: float, contentH: float | None
    ) -> tuple[float, float]:
        style = box.style
        direction = style.flexDirection or "column"
        if style.display == "block":
            direction = "column"
        items = [
            child
            for child in box.children
            if child.style.display != "none" and child.style.position not in ("absolute", "fixed")
        ]
        rowGap = self._len(style.rowGap if style.rowGap is not None else style.gap, contentW) or 0.0
        colGap = (
            self._len(style.columnGap if style.columnGap is not None else style.gap, contentW)
            or 0.0
        )
        if direction in ("row", "row-reverse"):
            return self._row(box, items, x, y, contentW, contentH, colGap, rowGap)
        return self._column(box, items, x, y, contentW, contentH, rowGap, colGap)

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
    ) -> tuple[float, float]:
        align = "stretch" if box.style.display == "block" else (box.style.alignItems or "stretch")
        margins = [self._edges(child.style, "margin", contentW) for child in items]
        widths: list[float] = []
        aligns: list[str] = []
        for index, child in enumerate(items):
            _, marginR, _, marginL = margins[index]
            childAlign = child.style.alignSelf or align
            aligns.append(childAlign)
            width = self._len(child.style.width, contentW)
            if width is None and childAlign == "stretch":
                width = max(contentW - marginL - marginR, 0.0)
            if width is None:
                width = self._intrinsicWidth(child, contentW)
            widths.append(width)

        heights = [
            self._box(child, 0, 0, widths[index], None, contentW, contentH or 0.0).height
            for index, child in enumerate(items)
        ]
        total = (
            sum(heights)
            + sum(margin[0] + margin[2] for margin in margins)
            + mainGap * max(len(items) - 1, 0)
        )
        grow = [child.style.flexGrow or 0.0 for child in items]
        shrink = [child.style.flexShrink or 0.0 for child in items]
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
                        max(value + free * weight / factors, 0.0)
                        for value, weight in zip(heights, weights, strict=False)
                    ]
            total = (
                sum(finals)
                + sum(margin[0] + margin[2] for margin in margins)
                + mainGap * max(len(items) - 1, 0)
            )
        offset, extra = self._justify(
            box.style.justifyContent or "flex-start", (contentH or total) - total, len(items)
        )
        cursor = y + offset
        maxRight = 0.0
        for index, child in enumerate(items):
            marginT, marginR, marginB, marginL = margins[index]
            if aligns[index] == "center":
                childX = x + marginL + (contentW - widths[index] - marginL - marginR) / 2
            elif aligns[index] == "flex-end":
                childX = x + contentW - widths[index] - marginR
            else:
                childX = x + marginL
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
        return maxRight, contentH if contentH is not None else total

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
    ) -> tuple[float, float]:
        align = box.style.alignItems or "stretch"
        margins = [self._edges(child.style, "margin", contentW) for child in items]
        bases: list[float] = []
        for child in items:
            base = self._len(child.style.width, contentW)
            if base is None:
                base = self._len(child.style.flexBasis, contentW)
            if base is None:
                base = self._intrinsicWidth(child, contentW)
            bases.append(max(base, 0.0))

        total = (
            sum(bases)
            + sum(margin[1] + margin[3] for margin in margins)
            + mainGap * max(len(items) - 1, 0)
        )
        grow = [child.style.flexGrow or 0.0 for child in items]
        shrink = [child.style.flexShrink or 0.0 for child in items]
        widths = list(bases)
        free = contentW - total
        if free > 0 and any(grow):
            factors = sum(grow)
            widths = [
                value + free * factor / factors for value, factor in zip(bases, grow, strict=False)
            ]
        elif free < 0 and any(shrink):
            weights = [
                value * (factor or 1.0) for value, factor in zip(bases, shrink, strict=False)
            ]
            factors = sum(weights)
            if factors:
                widths = [
                    max(value + free * weight / factors, 0.0)
                    for value, weight in zip(bases, weights, strict=False)
                ]
        total = (
            sum(widths)
            + sum(margin[1] + margin[3] for margin in margins)
            + mainGap * max(len(items) - 1, 0)
        )
        offset, extra = self._justify(
            box.style.justifyContent or "flex-start", contentW - total, len(items)
        )
        cursor = x + offset
        placed: list[tuple[Box, float, float, float, float]] = []
        heights: list[float] = []
        for index, child in enumerate(items):
            marginT, marginR, _, marginL = margins[index]
            size = self._box(
                child, cursor + marginL, y + marginT, widths[index], None, contentW, contentH or 0.0
            )
            heights.append(size.height)
            placed.append((child, cursor + marginL, widths[index], marginT, marginR))
            cursor += marginL + widths[index] + marginR + mainGap + extra

        maxH = max(heights, default=0.0)
        for (child, childX, childW, marginT, marginB), height in zip(placed, heights, strict=False):
            childAlign = child.style.alignSelf or align
            if childAlign == "stretch" and contentH is not None:
                finalH = max(contentH - marginT - marginB, 0.0)
                self._box(child, childX, y + marginT, childW, finalH, contentW, contentH)
            elif childAlign == "center":
                self._box(
                    child,
                    childX,
                    y + marginT + (maxH - height) / 2,
                    childW,
                    height,
                    contentW,
                    contentH or 0.0,
                )
            elif childAlign == "flex-end":
                self._box(
                    child,
                    childX,
                    y + marginT + (maxH - height),
                    childW,
                    height,
                    contentW,
                    contentH or 0.0,
                )
        return contentW, contentH if contentH is not None else maxH

    # -- grid --------------------------------------------------------------

    def _tracks(self, template: str | None, available: float) -> list[float]:
        if not template:
            return [available]
        specs: list[tuple[str, float]] = []
        fixed = 0.0
        fractions = 0.0
        for entry in template.split():
            if entry.endswith("fr"):
                value = float(entry[:-2])
                specs.append(("fr", value))
                fractions += value
            elif entry == "auto":
                specs.append(("fr", 1.0))
                fractions += 1.0
            else:
                value = float(entry[:-2] if entry.endswith("px") else entry)
                specs.append(("px", value))
                fixed += value
        remaining = max(available - fixed, 0.0)
        return [
            value if kind == "px" else (remaining * value / fractions if fractions else 0.0)
            for kind, value in specs
        ]

    def _grid(
        self, box: Box, x: float, y: float, contentW: float, contentH: float | None
    ) -> tuple[float, float]:
        items = [
            child
            for child in box.children
            if child.style.display != "none" and child.style.position not in ("absolute", "fixed")
        ]
        tracks = self._tracks(box.style.gridTemplateColumns, contentW)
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
        columns = len(tracks)
        cursorY = y
        totalH = 0.0
        for start in range(0, len(items), columns):
            row = items[start : start + columns]
            rowH = 0.0
            cursorX = x
            for index, child in enumerate(row):
                cellW = tracks[index]
                marginT, marginR, marginB, marginL = self._edges(child.style, "margin", cellW)
                size = self._box(
                    child,
                    cursorX + marginL,
                    cursorY + marginT,
                    max(cellW - marginL - marginR, 0.0),
                    None,
                    cellW,
                    contentH or 0.0,
                )
                rowH = max(rowH, size.height + marginT + marginB)
                cursorX += cellW + colGap
            cursorY += rowH + rowGap
            totalH += rowH + rowGap
        usedH = contentH if contentH is not None else max(totalH - rowGap, 0.0)
        return contentW, usedH

    # -- out of flow -------------------------------------------------------

    def _outOfFlow(self, box: Box, frame: Frame, border: float) -> None:
        for child in box.children:
            position = child.style.position
            if position not in ("absolute", "fixed") or child.style.display == "none":
                continue
            if position == "fixed":
                containing = self.rootFrame
            else:
                containing = Frame(
                    frame.x + border,
                    frame.y + border,
                    frame.width - 2 * border,
                    frame.height - 2 * border,
                )
            left = self._len(child.style.left, containing.width)
            right = self._len(child.style.right, containing.width)
            top = self._len(child.style.top, containing.height)
            bottom = self._len(child.style.bottom, containing.height)
            width = self._len(child.style.width, containing.width)
            height = self._len(child.style.height, containing.height)
            if width is None and left is not None and right is not None:
                width = max(containing.width - left - right, 0.0)
            if height is None and top is not None and bottom is not None:
                height = max(containing.height - top - bottom, 0.0)
            marginT, marginR, marginB, marginL = self._edges(
                child.style, "margin", containing.width
            )
            childX = containing.x + (left if left is not None else 0.0) + marginL
            childY = containing.y + (top if top is not None else 0.0) + marginT
            if left is None and right is not None and width is not None:
                childX = containing.x + containing.width - right - width - marginR
            if top is None and bottom is not None and height is not None:
                childY = containing.y + containing.height - bottom - height - marginB
            self._box(child, childX, childY, width, height, containing.width, containing.height)

    # -- intrinsic ---------------------------------------------------------

    def _intrinsicWidth(self, box: Box, available: float) -> float:
        padL = self._edges(box.style, "padding", available)[3]
        padR = self._edges(box.style, "padding", available)[1]
        border = self._len(box.style.borderWidth, available) or 0.0
        padW = padL + padR + 2 * border
        if box.text is not None and not box.children:
            return self.measure(box.text, box.style, available).width + padW
        explicit = self._len(box.style.width, available)
        if explicit is not None:
            return explicit
        children = [
            child
            for child in box.children
            if child.style.display != "none" and child.style.position not in ("absolute", "fixed")
        ]
        if not children:
            return padW
        direction = box.style.flexDirection or "column"
        if direction in ("row", "row-reverse"):
            inner = sum(self._intrinsicWidth(child, available) for child in children)
        else:
            inner = max(self._intrinsicWidth(child, available) for child in children)
        return inner + padW
