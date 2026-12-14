"""QR code encoding (byte mode, versions 1-10) and terminal rendering.

Dependency-free: the Ruo Go pairing address is encoded here and drawn in the
terminal with UTF-8 half blocks. Versions 1 to 10 hold up to 213 bytes at
error level M, far more than a ``ruo://machine:port?token=...`` address.
"""

from __future__ import annotations

__all__ = ["qrMatrix", "terminalQr"]

# Level indicator bits of the format information (not the L/M/Q/H order).
_LEVEL_BITS = {"L": 0b01, "M": 0b00, "Q": 0b11, "H": 0b10}

# Per version and level: (ec codewords per block, short blocks, short data
# codewords, long blocks, long data codewords). A long block holds one more
# data codeword than a short one. From the QR specification's table.
_BLOCKS: dict[tuple[int, str], tuple[int, int, int, int, int]] = {
    (1, "L"): (7, 1, 19, 0, 0),
    (1, "M"): (10, 1, 16, 0, 0),
    (1, "Q"): (13, 1, 13, 0, 0),
    (1, "H"): (17, 1, 9, 0, 0),
    (2, "L"): (10, 1, 34, 0, 0),
    (2, "M"): (16, 1, 28, 0, 0),
    (2, "Q"): (22, 1, 22, 0, 0),
    (2, "H"): (28, 1, 16, 0, 0),
    (3, "L"): (15, 1, 55, 0, 0),
    (3, "M"): (26, 1, 44, 0, 0),
    (3, "Q"): (18, 2, 17, 0, 0),
    (3, "H"): (22, 2, 13, 0, 0),
    (4, "L"): (20, 1, 80, 0, 0),
    (4, "M"): (18, 2, 32, 0, 0),
    (4, "Q"): (26, 2, 24, 0, 0),
    (4, "H"): (16, 4, 9, 0, 0),
    (5, "L"): (26, 1, 108, 0, 0),
    (5, "M"): (24, 2, 43, 0, 0),
    (5, "Q"): (18, 2, 15, 2, 16),
    (5, "H"): (22, 2, 11, 2, 12),
    (6, "L"): (18, 2, 68, 0, 0),
    (6, "M"): (16, 4, 27, 0, 0),
    (6, "Q"): (24, 4, 19, 0, 0),
    (6, "H"): (28, 4, 15, 0, 0),
    (7, "L"): (20, 2, 78, 0, 0),
    (7, "M"): (18, 4, 31, 0, 0),
    (7, "Q"): (18, 2, 14, 4, 15),
    (7, "H"): (26, 4, 13, 1, 14),
    (8, "L"): (24, 2, 97, 0, 0),
    (8, "M"): (22, 2, 38, 2, 39),
    (8, "Q"): (22, 4, 18, 2, 19),
    (8, "H"): (26, 4, 14, 2, 15),
    (9, "L"): (30, 2, 116, 0, 0),
    (9, "M"): (22, 3, 36, 2, 37),
    (9, "Q"): (20, 4, 16, 4, 17),
    (9, "H"): (24, 4, 12, 4, 13),
    (10, "L"): (18, 2, 68, 2, 69),
    (10, "M"): (26, 4, 43, 1, 44),
    (10, "Q"): (24, 6, 19, 2, 20),
    (10, "H"): (28, 6, 15, 2, 16),
}
_VERSIONS = tuple(sorted({version for version, _level in _BLOCKS}))

# Row and column centers of the alignment patterns per version.
_ALIGNMENT: dict[int, tuple[int, ...]] = {
    1: (),
    2: (6, 18),
    3: (6, 22),
    4: (6, 26),
    5: (6, 30),
    6: (6, 34),
    7: (6, 22, 38),
    8: (6, 24, 42),
    9: (6, 26, 46),
    10: (6, 28, 50),
}


# -- Reed-Solomon over GF(256), primitive polynomial 0x11D ------------------


def _gfTables() -> tuple[list[int], list[int]]:
    exp = [0] * 512
    log = [0] * 256
    value = 1
    for power in range(255):
        exp[power] = value
        log[value] = power
        value <<= 1
        if value & 0x100:
            value ^= 0x11D
    for power in range(255, 512):
        exp[power] = exp[power - 255]
    return exp, log


_EXP, _LOG = _gfTables()


def _multiply(left: int, right: int) -> int:
    if left == 0 or right == 0:
        return 0
    return _EXP[_LOG[left] + _LOG[right]]


def _generator(degree: int) -> list[int]:
    """The RS generator polynomial of *degree* ec codewords."""
    polynomial = [1]
    for power in range(degree):
        factor = _EXP[power]
        product = [0] * (len(polynomial) + 1)
        for index, coefficient in enumerate(polynomial):
            product[index] ^= coefficient
            product[index + 1] ^= _multiply(coefficient, factor)
        polynomial = product
    return polynomial


def _remainder(data: list[int], generator: list[int]) -> list[int]:
    """The RS error correction codewords of one data block."""
    remainder = [0] * (len(generator) - 1)
    for byte in data:
        factor = byte ^ remainder[0]
        remainder = [*remainder[1:], 0]
        if factor:
            for index, coefficient in enumerate(generator[1:]):
                remainder[index] ^= _multiply(factor, coefficient)
    return remainder


# -- codeword stream -------------------------------------------------------


def _capacity(version: int, level: str) -> int:
    """Data codewords of one symbol."""
    _ec, short, shortData, long, longData = _BLOCKS[version, level]
    return short * shortData + long * longData


def _pickVersion(byteCount: int, level: str) -> int:
    for version in _VERSIONS:
        header = 4 + (8 if version < 10 else 16)
        if byteCount * 8 + header <= _capacity(version, level) * 8:
            return version
    largest = _pickCapacity(10, level)
    raise ValueError(
        f"{byteCount} bytes do not fit in a QR code: version 10, level {level} holds {largest}"
    )


def _pickCapacity(version: int, level: str) -> int:
    header = 4 + (8 if version < 10 else 16)
    return (_capacity(version, level) * 8 - header) // 8


def _dataCodewords(data: bytes, version: int, level: str) -> list[int]:
    capacity = _capacity(version, level)
    countBits = 8 if version < 10 else 16
    bits: list[int] = [0, 1, 0, 0]  # byte mode
    bits += [(len(data) >> shift) & 1 for shift in range(countBits - 1, -1, -1)]
    for byte in data:
        bits += [(byte >> shift) & 1 for shift in range(7, -1, -1)]
    bits += [0] * min(4, capacity * 8 - len(bits))  # terminator
    bits += [0] * (-len(bits) % 8)  # byte boundary
    codewords = [int("".join(map(str, bits[i : i + 8])), 2) for i in range(0, len(bits), 8)]
    pads = (0xEC, 0x11)
    while len(codewords) < capacity:
        codewords.append(pads[(len(codewords) - len(bits) // 8) % 2])
    return codewords


def _interleaved(version: int, level: str, data: list[int]) -> list[int]:
    """Data and ec codewords interleaved block by block, as placed in the symbol."""
    ec, short, shortData, long, longData = _BLOCKS[version, level]
    generator = _generator(ec)
    blocks: list[tuple[list[int], list[int]]] = []
    position = 0
    for count, size in ((short, shortData), (long, longData)):
        for _ in range(count):
            chunk = data[position : position + size]
            position += size
            blocks.append((chunk, _remainder(chunk, generator)))
    out: list[int] = []
    for index in range(max(len(chunk) for chunk, _ in blocks)):
        out += [chunk[index] for chunk, _ in blocks if index < len(chunk)]
    for index in range(ec):
        out += [ecc[index] for _, ecc in blocks]
    return out


# -- symbol ----------------------------------------------------------------


def _maskBit(row: int, col: int, mask: int) -> bool:
    match mask:
        case 0:
            return (row + col) % 2 == 0
        case 1:
            return row % 2 == 0
        case 2:
            return col % 3 == 0
        case 3:
            return (row + col) % 3 == 0
        case 4:
            return (row // 2 + col // 3) % 2 == 0
        case 5:
            return (row * col) % 2 + (row * col) % 3 == 0
        case 6:
            return ((row * col) % 2 + (row * col) % 3) % 2 == 0
        case _:
            return ((row + col) % 2 + (row * col) % 3) % 2 == 0


def _formatBits(level: str, mask: int) -> int:
    data = (_LEVEL_BITS[level] << 3) | mask
    remainder = data << 10
    for bit in range(14, 9, -1):
        if remainder & (1 << bit):
            remainder ^= 0x537 << (bit - 10)
    return ((data << 10) | remainder) ^ 0x5412


def _versionBits(version: int) -> int:
    remainder = version << 12
    for bit in range(17, 11, -1):
        if remainder & (1 << bit):
            remainder ^= 0x1F25 << (bit - 12)
    return (version << 12) | remainder


def _symbol(
    version: int, level: str, codewords: list[int], mask: int, *, final: bool = True
) -> list[list[bool]]:
    size = 17 + 4 * version
    modules = [[False] * size for _ in range(size)]
    reserved = [[False] * size for _ in range(size)]

    def put(row: int, col: int, dark: bool) -> None:
        modules[row][col] = dark
        reserved[row][col] = True

    # Finder patterns and their separators, in three corners.
    for cornerRow, cornerCol in ((0, 0), (0, size - 7), (size - 7, 0)):
        for rowOffset in range(-1, 8):
            for colOffset in range(-1, 8):
                row, col = cornerRow + rowOffset, cornerCol + colOffset
                if not (0 <= row < size and 0 <= col < size):
                    continue
                inside = 0 <= rowOffset <= 6 and 0 <= colOffset <= 6
                dark = inside and (
                    rowOffset in (0, 6)
                    or colOffset in (0, 6)
                    or (2 <= rowOffset <= 4 and 2 <= colOffset <= 4)
                )
                put(row, col, dark)

    # Timing patterns, then alignment patterns (which interrupt the timing).
    for index in range(8, size - 8):
        put(6, index, index % 2 == 0)
        put(index, 6, index % 2 == 0)
    positions = _ALIGNMENT[version]
    corners = (
        {
            (positions[0], positions[0]),
            (positions[0], positions[-1]),
            (positions[-1], positions[0]),
        }
        if positions
        else set()
    )
    for centerRow in positions:
        for centerCol in positions:
            if (centerRow, centerCol) in corners:
                continue
            for rowOffset in range(-2, 3):
                for colOffset in range(-2, 3):
                    put(
                        centerRow + rowOffset,
                        centerCol + colOffset,
                        max(abs(rowOffset), abs(colOffset)) != 1,
                    )

    # Reserve the format information, the dark module and the version blocks.
    for index in range(9):
        if index != 6:
            reserved[8][index] = True
            reserved[index][8] = True
    for index in range(8):
        reserved[8][size - 1 - index] = True
        reserved[size - 1 - index][8] = True
    modules[size - 8][8] = True
    if version >= 7:
        for index in range(18):
            reserved[index // 3][size - 11 + index % 3] = True
            reserved[size - 11 + index % 3][index // 3] = True

    # Data modules, in two-column strips from the right, zigzag.
    bits = [(codeword >> shift) & 1 for codeword in codewords for shift in range(7, -1, -1)]
    index = 0
    upward = True
    col = size - 1
    while col > 0:
        if col == 6:
            col -= 1
        for step in range(size):
            row = size - 1 - step if upward else step
            for column in (col, col - 1):
                if reserved[row][column]:
                    continue
                dark = bool(bits[index]) if index < len(bits) else False
                index += 1
                modules[row][column] = dark ^ _maskBit(row, column, mask)
        upward = not upward
        col -= 2

    # Format information, both copies, and the version information. The mask
    # penalty is evaluated without them (ISO/IEC 18004, 7.8).
    if not final:
        return modules
    formatBits = _formatBits(level, mask)
    for bit in range(15):
        dark = bool((formatBits >> bit) & 1)
        if bit < 6:
            modules[bit][8] = dark
        elif bit < 8:
            modules[bit + 1][8] = dark
        else:
            modules[size - 15 + bit][8] = dark
        if bit < 8:
            modules[8][size - 1 - bit] = dark
        elif bit == 8:
            modules[8][7] = dark
        else:
            modules[8][14 - bit] = dark
    if version >= 7:
        versionBits = _versionBits(version)
        for bit in range(18):
            dark = bool((versionBits >> bit) & 1)
            modules[bit // 3][size - 11 + bit % 3] = dark
            modules[size - 11 + bit % 3][bit // 3] = dark
    return modules


_FINDER_LIKE = [True, False, True, True, True, False, True]


def _finderLikeScore(line: list[bool]) -> int:
    """Rule 3 of the mask penalty: 1:1:3:1:1 patterns next to a light area."""
    score = 0
    size = len(line)
    index = 0
    while index <= size - 7:
        if line[index : index + 7] == _FINDER_LIKE:
            end = index + 7
            if not any(line[max(index - 4, 0) : index]) or not any(line[end : end + 4]):
                score += 40
                index = end
                continue
        index += 1
    return score


def _penalty(modules: list[list[bool]]) -> int:
    size = len(modules)
    score = 0

    # Rule 1: runs of five or more same-colored modules.
    lines = [list(row) for row in modules] + [
        list(column) for column in zip(*modules, strict=True)
    ]
    for line in lines:
        run = 1
        for index in range(1, size):
            if line[index] == line[index - 1]:
                run += 1
            else:
                if run >= 5:
                    score += 3 + run - 5
                run = 1
        if run >= 5:
            score += 3 + run - 5

    # Rule 2: same-colored 2x2 blocks.
    for row in range(size - 1):
        for col in range(size - 1):
            corner = modules[row + 1][col + 1]
            if modules[row][col] == modules[row][col + 1] == modules[row + 1][col] == corner:
                score += 3

    # Rule 3: finder-like 1:1:3:1:1 patterns with four light modules before or
    # after (the quiet zone counts as light outside the symbol).
    for line in lines:
        score += _finderLikeScore(line)

    # Rule 4: balance of dark and light modules.
    dark = sum(sum(row) for row in modules)
    percent = dark * 100 / (size * size)
    score += 10 * int(abs(percent - 50) // 5)

    return score


def qrMatrix(data: str, *, error: str = "M", mask: int | None = None) -> list[list[bool]]:
    """The QR modules of *data* (byte mode, UTF-8), ``True`` for a dark cell.

    The smallest version that fits is used, and with *mask* left out, the mask
    with the lowest penalty is kept, as the specification requires. *error*
    is one of ``L``, ``M``, ``Q`` or ``H``; *mask* pins one of the eight masks.
    """
    level = error.upper()
    if level not in _LEVEL_BITS:
        raise ValueError(f"unknown error level: {error}")
    if mask is not None and not 0 <= mask <= 7:
        raise ValueError(f"mask must be between 0 and 7: {mask}")
    encoded = data.encode("utf-8")
    version = _pickVersion(len(encoded), level)
    codewords = _interleaved(version, level, _dataCodewords(encoded, version, level))
    if mask is not None:
        return _symbol(version, level, codewords, mask)
    best: tuple[int, int] | None = None
    for mask in range(8):
        penalty = _penalty(_symbol(version, level, codewords, mask, final=False))
        if best is None or penalty < best[0]:
            best = (penalty, mask)
    assert best is not None
    return _symbol(version, level, codewords, best[1])


def terminalQr(data: str, *, error: str = "M", quiet: int = 2) -> str:
    """*data* as a QR code drawn with UTF-8 half blocks, for a terminal.

    Two dark modules are packed per character cell (upper and lower half), so
    the code stays square in a monospace font. *quiet* is the light margin, in
    modules, around the symbol.
    """
    modules = qrMatrix(data, error=error)
    width = len(modules) + 2 * quiet
    blank = [False] * width
    padded = [blank] * quiet
    padded += [[False] * quiet + row + [False] * quiet for row in modules]
    padded += [blank] * quiet
    if len(padded) % 2:
        padded.append(blank)
    blocks = {
        (False, False): " ",
        (True, False): "\u2584",  # lower half dark
        (False, True): "\u2580",  # upper half dark
        (True, True): "\u2588",
    }
    lines = []
    for index in range(0, len(padded), 2):
        upper, lower = padded[index], padded[index + 1]
        lines.append("".join(blocks[(lower[col], upper[col])] for col in range(width)))
    return "\n".join(lines)
