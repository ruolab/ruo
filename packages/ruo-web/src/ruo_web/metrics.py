"""Real text metrics for the web backend.

The browser lays text out with the font it was served. To compute the same
geometry server-side, this module reads the metrics straight from that font
file: ``head`` (units per em), ``hhea``/``hmtx`` (advance widths) and ``cmap``
(character to glyph mapping). Word wrapping and the 1.4 line height mirror the
CSS the DOM client emits for text.

The advance sum includes GPOS pair kerning from the ``kern`` feature. Line
breaking mirrors the browser: the separating space is not counted in the fit
decision, because it hangs at the end of the line.

Without fontconfig (or a readable font file) :func:`measureText` returns
``None`` and the caller keeps its rough estimate.
"""

from __future__ import annotations

import struct
import subprocess
from functools import lru_cache
from pathlib import Path

from ruo.layout import Size
from ruo.style import Style

__all__ = ["fontPath", "measureText"]

#: The font the DOM client declares first (see the served @font-face rules).
_DEFAULT_FAMILY = "Adwaita Sans"
#: The browser's default font size when the style sets none.
_DEFAULT_SIZE = 16.0
#: The line height the DOM client sets on text nodes.
_LINE_HEIGHT = 1.4


@lru_cache(maxsize=8)
def fontPath(family: str = _DEFAULT_FAMILY, bold: bool = False) -> Path | None:
    """The font file fontconfig resolves for *family*, if any."""
    query = f"{family}:weight=bold" if bold else family
    try:
        result = subprocess.run(
            ["fc-match", query, "-f", "%{file}"],
            capture_output=True,
            text=True,
            timeout=2,
        )
    except (OSError, subprocess.SubprocessError):
        return None
    path = Path(result.stdout.strip())
    return path if result.returncode == 0 and path.is_file() else None


def _tables(data: bytes) -> dict[str, tuple[int, int]]:
    """Table tag -> (offset, length) from the font directory."""
    count = struct.unpack(">H", data[4:6])[0]
    tables: dict[str, tuple[int, int]] = {}
    for index in range(count):
        entry = 12 + index * 16
        tag = data[entry : entry + 4].decode("latin-1")
        offset, length = struct.unpack(">II", data[entry + 8 : entry + 16])
        tables[tag] = (offset, length)
    return tables


def _characterMap(data: bytes, tables: dict[str, tuple[int, int]]) -> dict[int, int]:
    """codepoint -> glyph id, from the Unicode BMP ``cmap`` subtable (format 4)."""
    if "cmap" not in tables:
        return {}
    cmap = tables["cmap"][0]
    count = struct.unpack(">H", data[cmap + 2 : cmap + 4])[0]
    subtable: int | None = None
    for index in range(count):
        entry = cmap + 4 + index * 8
        platform, encoding, offset = struct.unpack(">HHI", data[entry : entry + 8])
        if (platform, encoding) in ((3, 1), (0, 3), (0, 4)):
            subtable = cmap + offset
    if subtable is None:
        return {}
    if struct.unpack(">H", data[subtable : subtable + 2])[0] != 4:
        return {}
    segments = struct.unpack(">H", data[subtable + 6 : subtable + 8])[0] // 2
    ends = struct.unpack(f">{segments}H", data[subtable + 14 : subtable + 14 + segments * 2])
    startsBase = subtable + 16 + segments * 2
    starts = struct.unpack(f">{segments}H", data[startsBase : startsBase + segments * 2])
    deltasBase = startsBase + segments * 2
    deltas = struct.unpack(f">{segments}h", data[deltasBase : deltasBase + segments * 2])
    rangesBase = deltasBase + segments * 2
    ranges = struct.unpack(f">{segments}H", data[rangesBase : rangesBase + segments * 2])

    mapping: dict[int, int] = {}
    for segment in range(segments):
        start, end = starts[segment], ends[segment]
        if start > end:
            continue
        for code in range(start, min(end, 0xFFFE) + 1):
            if ranges[segment] == 0:
                mapping[code] = (code + deltas[segment]) & 0xFFFF
            else:
                glyphAt = rangesBase + segment * 2 + ranges[segment] + (code - start) * 2
                glyph = struct.unpack(">H", data[glyphAt : glyphAt + 2])[0]
                if glyph:
                    mapping[code] = (glyph + deltas[segment]) & 0xFFFF
    return mapping


def _u16(data: bytes, offset: int) -> int:
    return int(struct.unpack_from(">H", data, offset)[0])


def _i16(data: bytes, offset: int) -> int:
    return int(struct.unpack_from(">h", data, offset)[0])


def _valueRecordSize(valueFormat: int) -> int:
    """Bytes of a ValueRecord: two per set flag."""
    return 2 * bin(valueFormat).count("1")


def _xAdvance(data: bytes, offset: int, valueFormat: int) -> int:
    """The xAdvance of the ValueRecord at *offset* (0 when absent)."""
    if not valueFormat & 0x0004:
        return 0
    # xPlacement and yPlacement come before xAdvance in a ValueRecord.
    return _i16(data, offset + 2 * bin(valueFormat & 0x0003).count("1"))


def _coverage(data: bytes, offset: int) -> dict[int, int]:
    """glyph -> coverage index (formats 1 and 2)."""
    fmt = _u16(data, offset)
    mapping: dict[int, int] = {}
    if fmt == 1:
        for index in range(_u16(data, offset + 2)):
            mapping[_u16(data, offset + 4 + index * 2)] = index
    elif fmt == 2:
        for entry in range(_u16(data, offset + 2)):
            record = offset + 4 + entry * 6
            start = _u16(data, record)
            end = _u16(data, record + 2)
            startIndex = _u16(data, record + 4)
            for glyph in range(start, end + 1):
                mapping[glyph] = startIndex + glyph - start
    return mapping


def _classDef(data: bytes, offset: int) -> dict[int, int]:
    """glyph -> class (formats 1 and 2)."""
    fmt = _u16(data, offset)
    classes: dict[int, int] = {}
    if fmt == 1:
        start = _u16(data, offset + 2)
        for index in range(_u16(data, offset + 4)):
            classes[start + index] = _u16(data, offset + 6 + index * 2)
    elif fmt == 2:
        for entry in range(_u16(data, offset + 2)):
            record = offset + 4 + entry * 6
            start = _u16(data, record)
            end = _u16(data, record + 2)
            value = _u16(data, record + 4)
            for glyph in range(start, end + 1):
                classes[glyph] = value
    return classes


class _Kerning:
    """Pair kerning read from the font's GPOS ``kern`` feature.

    Only the horizontal advance adjustment is kept, which is what text
    measurement needs. Pairs are stored per glyph pair (format 1) or as class
    tables evaluated on demand (format 2), so a large class table costs
    nothing until a pair is actually measured.
    """

    def __init__(self, data: bytes) -> None:
        self.data = data
        self.pairs: dict[tuple[int, int], int] = {}
        #: (class1, class2, class2 count, record size, records offset, format).
        self.classes: list[tuple[dict[int, int], dict[int, int], int, int, int, int]] = []
        self._cache: dict[tuple[int, int], int] = {}

    def between(self, first: int, second: int) -> int:
        """The horizontal advance adjustment for a glyph pair, in font units."""
        key = (first, second)
        cached = self._cache.get(key)
        if cached is not None:
            return cached
        value = self.pairs.get(key, 0)
        for class1, class2, class2Count, recordSize, records, valueFormat in self.classes:
            index = class1.get(first, 0) * class2Count + class2.get(second, 0)
            value += _xAdvance(self.data, records + index * recordSize, valueFormat)
        self._cache[key] = value
        return value


def _pairPos(data: bytes, subtable: int, kerning: _Kerning) -> None:
    """Read one PairPos subtable (formats 1 and 2) into *kerning*."""
    if _u16(data, subtable) not in (1, 2):
        return
    coverage = _coverage(data, subtable + _u16(data, subtable + 2))
    valueFormat1 = _u16(data, subtable + 4)
    valueFormat2 = _u16(data, subtable + 6)

    if _u16(data, subtable) == 1:
        recordSize = 2 + _valueRecordSize(valueFormat1) + _valueRecordSize(valueFormat2)
        firstByIndex = {index: glyph for glyph, index in coverage.items()}
        for index in range(_u16(data, subtable + 8)):
            first = firstByIndex.get(index)
            if first is None:
                continue
            pairSet = subtable + _u16(data, subtable + 10 + index * 2)
            for entry in range(_u16(data, pairSet)):
                record = pairSet + 2 + entry * recordSize
                second = _u16(data, record)
                advance = _xAdvance(data, record + 2, valueFormat1)
                if advance:
                    kern = kerning.pairs
                    kern[(first, second)] = kern.get((first, second), 0) + advance
        return

    class1 = _classDef(data, subtable + _u16(data, subtable + 8))
    class2 = _classDef(data, subtable + _u16(data, subtable + 10))
    class2Count = _u16(data, subtable + 14)
    recordSize = _valueRecordSize(valueFormat1) + _valueRecordSize(valueFormat2)
    kerning.classes.append((class1, class2, class2Count, recordSize, subtable + 16, valueFormat1))


def _kerning(data: bytes, tables: dict[str, tuple[int, int]]) -> _Kerning:
    """Pair kerning from the GPOS ``kern`` feature (empty without GPOS)."""
    kerning = _Kerning(data)
    if "GPOS" not in tables:
        return kerning
    gpos = tables["GPOS"][0]
    featureList = gpos + _u16(data, gpos + 6)
    lookupList = gpos + _u16(data, gpos + 8)

    lookups: set[int] = set()
    for index in range(_u16(data, featureList)):
        record = featureList + 2 + index * 6
        if data[record : record + 4] != b"kern":
            continue
        feature = featureList + _u16(data, record + 4)
        for lookup in range(_u16(data, feature + 2)):
            lookups.add(_u16(data, feature + 4 + lookup * 2))

    for lookup in sorted(lookups):
        table = lookupList + _u16(data, lookupList + 2 + lookup * 2)
        lookupType = _u16(data, table)
        for index in range(_u16(data, table + 4)):
            subtable = table + _u16(data, table + 6 + index * 2)
            if lookupType == 9:  # extension: the real subtable is nested
                if _u16(data, subtable + 2) != 2:
                    continue
                subtable += struct.unpack_from(">I", data, subtable + 4)[0]
            elif lookupType != 2:
                continue
            _pairPos(data, subtable, kerning)
    return kerning


@lru_cache(maxsize=8)
def _metrics(path: str) -> tuple[int, dict[int, int], dict[int, int], _Kerning]:
    """Font metrics: units per em, advances, glyph ids and pair kerning."""
    data = Path(path).read_bytes()
    tables = _tables(data)
    head = tables["head"][0]
    unitsPerEm = struct.unpack(">H", data[head + 18 : head + 20])[0]
    hhea = tables["hhea"][0]
    horizontalMetrics = struct.unpack(">H", data[hhea + 34 : hhea + 36])[0]
    hmtx = tables["hmtx"][0]

    def advance(glyph: int) -> int:
        index = min(glyph, horizontalMetrics - 1)
        return int(struct.unpack(">H", data[hmtx + index * 4 : hmtx + index * 4 + 2])[0])

    glyphs = _characterMap(data, tables)
    advances = {code: advance(glyph) for code, glyph in glyphs.items()}
    return unitsPerEm, advances, glyphs, _kerning(data, tables)


def _advances(style: Style) -> tuple[int, dict[int, int], dict[int, int], _Kerning] | None:
    family = style.fontFamily if isinstance(style.fontFamily, str) else _DEFAULT_FAMILY
    bold = style.fontWeight in ("bold", 700, "700", "bold ") or style.fontWeight == 600
    path = fontPath(family.split(",")[0].strip().strip('"'), bold=bool(bold))
    if path is None:
        return None
    try:
        return _metrics(str(path))
    except (OSError, KeyError, struct.error):
        return None


def measureText(text: str, style: Style, maxWidth: float) -> Size | None:
    """The text size the browser will paint, or ``None`` without a font."""
    loaded = _advances(style)
    if loaded is None:
        return None
    unitsPerEm, advances, glyphs, kerning = loaded
    size = style.fontSize if isinstance(style.fontSize, (int, float)) else _DEFAULT_SIZE
    scale = float(size) / unitsPerEm
    letterSpacing = (
        float(style.letterSpacing) if isinstance(style.letterSpacing, (int, float)) else 0.0
    )

    def widthOf(fragment: str) -> float:
        total = 0.0
        previous: int | None = None
        for char in fragment:
            glyph = glyphs.get(ord(char), 0)
            total += advances.get(ord(char), 0) * scale
            if previous is not None:
                # Pair kerning from GPOS, like the browser's shaper.
                total += kerning.between(previous, glyph) * scale
            previous = glyph
        return total + len(fragment) * letterSpacing

    lineHeight = float(size) * _LINE_HEIGHT
    if maxWidth <= 0:
        return Size(widthOf(text), lineHeight)
    # Greedy word wrapping, like the browser's line breaking: the separating
    # space is not counted in the fit decision (it hangs at the line end).
    spaceWidth = advances.get(ord(" "), 0) * scale
    lines: list[str] = []
    current = ""
    for word in text.split(" "):
        candidate = word if not current else f"{current} {word}"
        if current and widthOf(candidate) - spaceWidth > maxWidth:
            lines.append(current)
            current = word
        else:
            current = candidate
    if current:
        lines.append(current)
    if not lines:
        lines = [""]
    widest = max(widthOf(line) for line in lines)
    clamp = style.lineClamp
    visible = min(len(lines), clamp) if isinstance(clamp, int) and clamp > 0 else len(lines)
    return Size(min(widest, float(maxWidth)), visible * lineHeight)
