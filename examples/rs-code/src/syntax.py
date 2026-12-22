"""A small line tokenizer for the editor's syntax colors.

``tokenize(line, language)`` returns ``(text, kind)`` pairs whose texts
concatenated give back the line exactly. The kinds name a theme color:
plain, keyword, control, string, comment, number, function, type, constant,
operator, decorator, property, value, tag.
"""

from __future__ import annotations

import re
from itertools import pairwise

Token = tuple[str, str]

PYTHON_KEYWORDS = frozenset(
    """and as assert async await break class continue def del elif else except
    finally for from global if import in is lambda match nonlocal not or pass
    raise return try while with yield""".split()
)
PYTHON_CONTROL = frozenset(
    """if elif else for while return match case try except finally raise with
    break continue yield await async assert""".split()
)
PYTHON_CONSTANTS = frozenset({"True", "False", "None", "self", "cls", "NotImplemented"})
PYTHON_TYPES = frozenset(
    """str int float bool list dict set tuple bytes object type range len print
    enumerate zip sorted min max sum any all isinstance super property
    classmethod staticmethod Exception ValueError TypeError KeyError""".split()
)

JS_KEYWORDS = frozenset(
    """const let var function return if else for while class extends import
    from export default async await new typeof instanceof try catch finally
    throw switch case break continue""".split()
)

_IDENTIFIER = re.compile(r"[A-Za-z_$][\w$]*")
_NUMBER = re.compile(r"\d[\w.]*")


Segment = tuple[str, str, bool, bool]  # (text, kind, selected, caret)


def segments(
    line: str,
    language: str = "plain",
    selection: tuple[int, int] | None = None,
    caret: int | None = None,
    composing: str = "",
) -> list[Segment]:
    """Tokens split at the selection bounds, the caret and the IME text.

    Every returned segment is entirely selected or not, and holds the caret
    or not, so the renderer only maps flags to colors. *composing* is the IME
    text, drawn at the caret with the "composing" kind before it is committed.
    """
    result: list[Segment] = []
    index = 0
    for text, kind in tokenize(line, language):
        start, end = index, index + len(text)
        index = end
        cuts = {start, end}
        for bound in selection or ():
            if start < bound < end:
                cuts.add(bound)
        if caret is not None and start < caret < end:
            cuts.add(caret)
        ordered = sorted(cuts)
        for begin, stop in pairwise(ordered):
            selected = selection is not None and begin >= selection[0] and stop <= selection[1]
            isCaret = caret is not None and begin <= caret < stop
            if composing and isCaret:
                if caret > begin:
                    result.append((line[begin:caret], kind, selected, True))
                result.append((composing, "composing", False, False))
                if caret < stop:
                    result.append((line[caret:stop], kind, selected, False))
                continue
            result.append((line[begin:stop], kind, selected, isCaret))
    if caret is not None and caret >= len(line):
        if composing:
            result.append((composing, "composing", False, False))
        # The caret at the end of the line sits on a trailing space.
        result.append((" ", "plain", False, True))
    return result


def tokenize(line: str, language: str = "plain") -> list[Token]:
    """Split one line into colored tokens."""
    if language == "python":
        return _code(line, PYTHON_KEYWORDS, PYTHON_CONTROL, "#")
    if language == "javascript":
        return _code(line, JS_KEYWORDS, PYTHON_CONTROL, "//")
    if language == "css":
        return _css(line)
    if language == "toml":
        return _toml(line)
    if language == "markdown":
        return _markdown(line)
    if language == "json":
        return _json(line)
    return [(line, "plain")] if line else []


def _stringEnd(line: str, start: int) -> int:
    """The end index of the string literal starting at *start*."""
    quote = line[start]
    triple = line.startswith(quote * 3, start)
    i = start + (3 if triple else 1)
    while i < len(line):
        if line[i] == "\\":
            i += 2
            continue
        if triple and line.startswith(quote * 3, i):
            return i + 3
        if not triple and line[i] == quote:
            return i + 1
        i += 1
    return len(line)


def _code(
    line: str, keywords: frozenset[str], control: frozenset[str], comment: str
) -> list[Token]:
    tokens: list[Token] = []
    i = 0
    previous = ""
    while i < len(line):
        char = line[i]
        if line.startswith(comment, i):
            tokens.append((line[i:], "comment"))
            break
        if char in "\"'":
            end = _stringEnd(line, i)
            tokens.append((line[i:end], "string"))
            i = end
            continue
        if char.isdigit():
            match = _NUMBER.match(line, i)
            end = match.end() if match else i + 1
            tokens.append((line[i:end], "number"))
            i = end
            continue
        if char == "@":
            match = _IDENTIFIER.match(line, i + 1)
            if match:
                tokens.append((line[i : match.end()], "decorator"))
                i = match.end()
                continue
        match = _IDENTIFIER.match(line, i)
        if match:
            word = match.group()
            end = match.end()
            kind = "plain"
            if word in keywords:
                kind = "control" if word in control else "keyword"
            elif word in PYTHON_CONSTANTS:
                kind = "constant"
            elif word in PYTHON_TYPES:
                kind = "type"
            elif previous in ("def", "async") and line[end:].lstrip().startswith("("):
                kind = "function"
            elif previous == "class":
                kind = "type"
            elif line[end:].lstrip().startswith("("):
                kind = "function"
            tokens.append((word, kind))
            previous = word
            i = end
            continue
        tokens.append((char, "operator"))
        i += 1
    return tokens


def _css(line: str) -> list[Token]:
    stripped = line.strip()
    if not stripped:
        return []
    start = line.index(stripped)
    tokens: list[Token] = [(" " * start, "plain")] if start else []
    comment = stripped.find("/*")
    if comment == 0:
        return [*tokens, (stripped, "comment")]
    if ":" in stripped and not stripped.endswith("{") and not stripped.startswith("@"):
        name, _, value = stripped.partition(":")
        tokens.append((name, "property"))
        tokens.append((":", "operator"))
        tokens.extend(_cssValue(value))
        return tokens
    if stripped.startswith("@"):
        tokens.append((stripped, "keyword"))
        return tokens
    if stripped.endswith("{") or stripped.endswith("}"):
        tokens.append((stripped, "tag"))
        return tokens
    return [*tokens, (stripped, "plain")]


def _cssValue(value: str) -> list[Token]:
    tokens: list[Token] = []
    for part in re.split(r"(#[0-9A-Fa-f]{3,8}|\b\d+(?:\.\d+)?(?:px|em|rem|%|s|deg)?\b)", value):
        if not part:
            continue
        if part.startswith("#") or part[0].isdigit():
            tokens.append((part, "number"))
        elif part.strip():
            tokens.append((part, "value"))
        else:
            tokens.append((part, "plain"))
    return tokens


def _toml(line: str) -> list[Token]:
    stripped = line.strip()
    if not stripped:
        return []
    if stripped.startswith("#"):
        return [(line, "comment")]
    tokens: list[Token] = []
    if stripped.startswith("[") and stripped.endswith("]"):
        return [(line, "type")]
    name, equal, rest = line.partition("=")
    if equal:
        tokens.append((name, "property"))
        tokens.append(("=", "operator"))
        tokens.extend(_tomlValue(rest))
        return tokens
    return [(line, "plain")]


def _tomlValue(value: str) -> list[Token]:
    tokens: list[Token] = []
    for part in re.split(r'("(?:[^"\\]|\\.)*"|\b\d+(?:\.\d+)?\b|\btrue\b|\bfalse\b)', value):
        if not part:
            continue
        if part.startswith('"'):
            tokens.append((part, "string"))
        elif part[0].isdigit():
            tokens.append((part, "number"))
        elif part in ("true", "false"):
            tokens.append((part, "constant"))
        else:
            tokens.append((part, "plain"))
    return tokens


def _markdown(line: str) -> list[Token]:
    stripped = line.strip()
    if not stripped:
        return []
    if stripped.startswith("#"):
        return [(line, "keyword")]
    if stripped.startswith("```"):
        return [(line, "comment")]
    if stripped.startswith("- ") or stripped.startswith("* "):
        return [("- ", "operator"), (stripped[2:], "plain")]
    tokens: list[Token] = []
    for part in re.split(r"(`[^`]*`|\*\*[^*]+\*\*)", line):
        if not part:
            continue
        if part.startswith("`"):
            tokens.append((part, "string"))
        elif part.startswith("**"):
            tokens.append((part, "function"))
        else:
            tokens.append((part, "plain"))
    return tokens


def _json(line: str) -> list[Token]:
    tokens: list[Token] = []
    pattern = r'("(?:[^"\\]|\\.)*"|\b\d+(?:\.\d+)?\b|\btrue\b|\bfalse\b|\bnull\b)'
    for part in re.split(pattern, line):
        if not part:
            continue
        if part.startswith('"'):
            tokens.append((part, "string"))
        elif part[0].isdigit():
            tokens.append((part, "number"))
        elif part in ("true", "false", "null"):
            tokens.append((part, "constant"))
        else:
            tokens.append((part, "plain"))
    return tokens
