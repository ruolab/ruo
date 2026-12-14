"""Transform JSX embedded in Python source into plain Python.

The transform is syntax-directed: it scans Python source and, when it finds
``<`` in expression position followed by a capitalized tag name (or a
fragment ``<>``), it parses the JSX element and rewrites it as calls::

    <View className="screen">
        <Text>Hello {name}</Text>
    </View>

becomes::

    View(className="screen", children=[
        Text(children=["Hello ", name]),
    ])

Tags are rewritten in place, so line numbers are preserved and tracebacks
point at the original file. Text inside f-strings and string literals is left
untouched.

Brace blocks accept a Python expression, as in JSX::

    <Text>{name}</Text>
    <Text>{count + 1}</Text>

For convenience they also accept a restricted set of Python statements,
which are rewritten to expressions::

    <View>{if show: <Text>Hi</Text>}</View>
    <View>{for item in items: <Row item={item} />}</View>
    <View>{match state:
        case "loading": <Spinner />
        case _: <Content />}</View>

``if`` / ``elif`` / ``else`` become conditional expressions, ``for`` becomes a
list comprehension (``for ... else`` renders the ``else`` block when the
iterable is empty), ``async for`` becomes an async comprehension, and ``match``
becomes a chain of conditional expressions. Patterns support literals, dotted
values, ``True`` / ``False`` / ``None``, wildcards, captures, ``|`` and guards;
class, sequence and mapping patterns are rejected. Unsupported statements
(assignments, ``while``, ``try``, ``with``...) raise :class:`JSXSyntaxError`.
"""

from __future__ import annotations

import ast
import html
import re
import textwrap
from collections.abc import Callable

__all__ = ["JSXSyntaxError", "transform"]


class JSXSyntaxError(SyntaxError):
    """Raised when a JSX element cannot be parsed."""


_TAG_NAME_RE = re.compile(r"[A-Za-z_][A-Za-z0-9_]*(?:\.[A-Za-z_][A-Za-z0-9_]*)*")

_EXPRESSION_START = frozenset(
    {
        "(",
        "[",
        "{",
        ",",
        ":",
        "=",
        "return",
        "lambda",
        "and",
        "or",
        "not",
        "if",
        "else",
        "in",
        "is",
        "yield",
        "await",
        "assert",
        "raise",
        "for",
        "->",
    }
)


_STATIC_BARE_IMPORT = re.compile(
    r"^(?P<indent>[ \t]*)import\s+(?P<quote>[\"'])(?P<path>[^\"']+)(?P=quote)"
    r"(?:\s+as\s+(?P<alias>[A-Za-z_][\w]*))?\s*$",
    re.MULTILINE,
)
_STATIC_IMPORT = re.compile(
    r"^(?P<indent>[ \t]*)from\s+(?P<quote>[\"'])"
    r"(?P<path>[^\"']+)(?P=quote)\s+import\s+(?P<names>.+?)\s*$",
    re.MULTILINE,
)


def _rewriteStaticImports(source: str) -> str:
    """Rewrite JS-style static imports as asset loads.

    - ``from "data.json" import key`` reads one key of the JSON value;
    - ``from "global.css" import styles`` loads the whole asset;
    - ``import "data.json" as data`` loads the whole asset.

    ``__ruo_static__`` resolves the path relative to the importing file.
    Line numbers are preserved (one line in, one line out).
    """

    def rewrite(match: re.Match[str]) -> str:
        indent = match.group("indent")
        path = match.group("path")
        targets: list[str] = []
        for part in match.group("names").split(","):
            words = part.split()
            if not words:
                continue
            if len(words) == 3 and words[1] == "as":
                targets.append(f"{words[2]} = __ruo_static__({path!r})")
            else:
                targets.append(f"{words[0]} = __ruo_static__({path!r}, key={words[0]!r})")
        return indent + "; ".join(targets)

    source = _STATIC_IMPORT.sub(rewrite, source)
    return _STATIC_BARE_IMPORT.sub(
        lambda match: (
            match.group("indent")
            + (
                f"{match.group('alias')} = __ruo_static__({match.group('path')!r})"
                if match.group("alias")
                else f"__ruo_static__({match.group('path')!r})"
            )
        ),
        source,
    )


def transform(source: str, filename: str = "<unknown>") -> str:
    """Rewrite every JSX element in *source* as Python calls."""
    return _Transformer(_rewriteStaticImports(source), filename).run()


def _braceExpression(
    inner: str,
    filename: str,
    base: int,
    fresh: Callable[[str], str],
) -> str:
    """Rewrite the content of a JSX brace block as one Python expression.

    Expressions are returned unchanged. A restricted set of statements is
    converted: ``if`` / ``elif`` / ``else`` become conditional expressions and
    ``for`` becomes a list comprehension, so that both ``{cond and <X/>}`` and
    ``{if cond: <X/>}`` render.
    """
    source = inner
    if not source.strip():
        return inner
    if source.rstrip().endswith(":"):
        # ``{if cond:}`` / ``{for x in xs:}``: empty body means nothing.
        source = source.rstrip() + " pass"
    source = _normalizeIndent(source, base)

    try:
        ast.parse(source, mode="eval")
    except SyntaxError:
        pass
    else:
        return inner

    statements = _parseStatements(source)
    if statements is None:
        return inner

    return _statementsExpression(statements, filename, fresh)


def _parseStatements(source: str) -> list[ast.stmt] | None:
    """Parse a brace block, allowing ``async`` statements outside a function."""
    try:
        return ast.parse(source, mode="exec").body
    except SyntaxError:
        pass
    try:
        wrapper = ast.parse(
            "async def __ruo_async_block():\n" + textwrap.indent(source, "    ") + "\n"
        )
    except SyntaxError:
        return None
    function = wrapper.body[0]
    if not isinstance(function, ast.AsyncFunctionDef):
        return None
    return function.body


def _normalizeIndent(source: str, base: int) -> str:
    """Dedent a statement block written inside ``{...}``.

    When the block starts on the ``{`` line, the first line lost the
    indentation it had in the source while the other lines kept theirs. Shift
    the following lines by the indentation of the line that contains ``{`` so
    that the statement starts at 0 and its body keeps its relative depth;
    ``else`` / ``elif`` outdented back to the brace line end up aligned with
    their ``if``.
    """
    lines = source.splitlines(keepends=True)
    if not lines or not lines[0].strip():
        return textwrap.dedent(source)

    normalized: list[str] = []
    for index, line in enumerate(lines):
        content = line.rstrip("\r\n")
        ending = line[len(content) :]
        if not content.strip():
            normalized.append(ending)
            continue
        if index == 0:
            shift = 0
        else:
            indent = len(content) - len(content.lstrip(" "))
            shift = max(indent - base, 0)
        normalized.append(" " * shift + content.lstrip(" ") + ending)
    return "".join(normalized)


def _statementsExpression(
    statements: list[ast.stmt], filename: str, fresh: Callable[[str], str]
) -> str:
    if not statements:
        return "None"
    if len(statements) == 1:
        return _statementExpression(statements[0], filename, fresh)
    return "[" + ", ".join(_statementExpression(s, filename, fresh) for s in statements) + "]"


def _statementExpression(node: ast.stmt, filename: str, fresh: Callable[[str], str]) -> str:
    if isinstance(node, ast.Expr):
        return ast.unparse(node.value)
    if isinstance(node, ast.Pass):
        return "None"
    if isinstance(node, ast.If):
        test = ast.unparse(node.test)
        body = _statementsExpression(node.body, filename, fresh)
        orelse = _statementsExpression(node.orelse, filename, fresh) if node.orelse else "None"
        return f"({body} if {test} else {orelse})"
    if isinstance(node, ast.For):
        target = ast.unparse(node.target)
        iterator = ast.unparse(node.iter)
        body = _statementsExpression(node.body, filename, fresh)
        if not node.orelse:
            return f"[{body} for {target} in {iterator}]"
        name = fresh("iter")
        orelse = _statementsExpression(node.orelse, filename, fresh)
        return (
            f"(({name} := list({iterator})), "
            f"([{body} for {target} in {name}] if {name} else {orelse}))[1]"
        )
    if isinstance(node, ast.AsyncFor):
        if node.orelse:
            raise JSXSyntaxError(f"{filename}: 'async for ... else' is not supported in JSX braces")
        target = ast.unparse(node.target)
        iterator = ast.unparse(node.iter)
        body = _statementsExpression(node.body, filename, fresh)
        return f"[{body} async for {target} in {iterator}]"
    if isinstance(node, ast.Match):
        return _matchExpression(node, filename, fresh)
    raise JSXSyntaxError(f"{filename}: unsupported statement in JSX braces: {type(node).__name__}")


def _matchExpression(node: ast.Match, filename: str, fresh: Callable[[str], str]) -> str:
    subject = fresh("subject")
    expression = "None"
    for case in reversed(node.cases):
        test = _patternTest(case.pattern, subject, filename)
        if case.guard is not None:
            test = f"({test} and ({ast.unparse(case.guard)}))"
        body = _statementsExpression(case.body, filename, fresh)
        expression = f"({body} if {test} else {expression})"
    source = ast.unparse(node.subject)
    return f"(({subject} := ({source})), {expression})[1]"


def _patternTest(node: ast.pattern, subject: str, filename: str) -> str:
    if isinstance(node, ast.MatchValue):
        return f"({subject} == {ast.unparse(node.value)})"
    if isinstance(node, ast.MatchSingleton):
        return f"({subject} is {node.value!r})"
    if isinstance(node, ast.MatchAs):
        if node.pattern is None:
            if node.name is None:
                return "True"
            return f"(({node.name} := {subject}), True)[1]"
        test = _patternTest(node.pattern, subject, filename)
        if node.name is None:
            return test
        return f"({test} and (({node.name} := {subject}), True)[1])"
    if isinstance(node, ast.MatchOr):
        tests = [_patternTest(pattern, subject, filename) for pattern in node.patterns]
        return "(" + " or ".join(f"({test})" for test in tests) + ")"
    raise JSXSyntaxError(f"{filename}: unsupported pattern in JSX braces: {type(node).__name__}")


def _cleanText(text: str) -> str:
    """Apply the JSX whitespace rules.

    Ported from Babel's ``cleanJSXElementLiteralChild``: tabs become spaces,
    whitespace touching a newline is trimmed, non-empty lines are joined with
    a single space.
    """
    lines = re.split(r"\r\n|\n|\r", text)

    lastNonEmptyLine = 0
    for index, line in enumerate(lines):
        if line.strip(" \t"):
            lastNonEmptyLine = index

    parts: list[str] = []
    for index, line in enumerate(lines):
        isFirstLine = index == 0
        isLastLine = index == len(lines) - 1
        isLastNonEmptyLine = index == lastNonEmptyLine

        trimmed = line.replace("\t", " ")
        if not isFirstLine:
            trimmed = trimmed.lstrip(" ")
        if not isLastLine:
            trimmed = trimmed.rstrip(" ")

        if trimmed:
            if not isLastNonEmptyLine:
                trimmed += " "
            parts.append(trimmed)

    return "".join(parts)


class _Transformer:
    """Character-level scanner that rewrites JSX in place."""

    def __init__(self, source: str, filename: str) -> None:
        self.source = source
        self.filename = filename
        self.i = 0
        self.out: list[str] = []
        self.last = ""
        self._fresh_count = 0

    # -- entry point ------------------------------------------------------

    def run(self) -> str:
        self._python(stop_at_brace=False)
        return "".join(self.out)

    def _fresh(self, base: str) -> str:
        """Return a name that generated code can use without collisions."""
        self._fresh_count += 1
        return f"__ruo_{base}_{self._fresh_count}"

    # -- low-level helpers -------------------------------------------------

    def _peek(self, offset: int = 0) -> str:
        index = self.i + offset
        return self.source[index] if index < len(self.source) else ""

    def _startswith(self, text: str) -> bool:
        return self.source.startswith(text, self.i)

    def _emit(self, text: str) -> None:
        self.out.append(text)

    def _advance(self, count: int = 1) -> None:
        self.i += count

    def _error(self, message: str) -> JSXSyntaxError:
        line = self.source.count("\n", 0, self.i) + 1
        column = self.i - self.source.rfind("\n", 0, self.i)
        return JSXSyntaxError(f"{self.filename}:{line}:{column}: {message}")

    def _skip_space(self) -> None:
        while self.i < len(self.source) and self.source[self.i] in " \t\r\n":
            self._advance()

    def _expect(self, text: str) -> None:
        if not self._startswith(text):
            raise self._error(f"expected {text!r}")
        self._advance(len(text))

    # -- Python scanning ---------------------------------------------------

    def _python(self, *, stop_at_brace: bool, statement_mode: bool = False) -> None:
        depth = 0
        while self.i < len(self.source):
            ch = self.source[self.i]

            if stop_at_brace and ch == "}" and depth == 0:
                return

            if ch == "\n":
                self._emit(ch)
                self._advance()
                if statement_mode:
                    # A statement suite may put one JSX element per line.
                    self.last = "{"
                continue

            if ch == "#":
                end = self.source.find("\n", self.i)
                end = len(self.source) if end == -1 else end
                self._emit(self.source[self.i : end])
                self._advance(end - self.i)
                continue

            if ch in "'\"":
                self._string()
                self.last = "str"
                continue

            if ch == "<" and self._is_jsx_start():
                self._element()
                continue

            if ch == "{":
                depth += 1
                self._emit(ch)
                self._advance()
                self.last = "{"
                continue

            if ch == "}":
                depth -= 1
                self._emit(ch)
                self._advance()
                self.last = "}"
                continue

            if ch.isalpha() or ch == "_":
                start = self.i
                while self.i < len(self.source) and (
                    self.source[self.i].isalnum() or self.source[self.i] == "_"
                ):
                    self._advance()
                word = self.source[start : self.i]
                self._emit(word)
                self.last = word
                continue

            if ch.isdigit():
                start = self.i
                while self.i < len(self.source) and (
                    self.source[self.i].isalnum() or self.source[self.i] in "._"
                ):
                    self._advance()
                self._emit(self.source[start : self.i])
                self.last = "number"
                continue

            self._emit(ch)
            if not ch.isspace():
                self.last = ch
            self._advance()

    def _string(self) -> None:
        quote = self.source[self.i]
        triple = self._startswith(quote * 3)
        terminator = quote * 3 if triple else quote
        self._emit(terminator)
        self._advance(len(terminator))
        while self.i < len(self.source):
            if self.source[self.i] == "\\":
                self._emit(self.source[self.i : self.i + 2])
                self._advance(2)
                continue
            if self._startswith(terminator):
                self._emit(terminator)
                self._advance(len(terminator))
                return
            self._emit(self.source[self.i])
            self._advance()

    def _brace(self) -> None:
        """Rewrite a ``{...}`` block as a parenthesized expression.

        The scanner is reused to capture the block so nested JSX, strings and
        balanced braces are handled exactly like an expression. Statements are
        converted by :func:`_braceExpression`.
        """
        saved_out = self.out
        saved_last = self.last
        self.out = []
        self.last = "{"
        line_start = self.source.rfind("\n", 0, self.i - 1) + 1
        prefix = self.source[line_start : self.i - 1]
        base = len(prefix) - len(prefix.lstrip(" "))
        statement_mode = (
            re.match(r"\s*(?:async\s+for|if|for|match)\b", self.source[self.i :]) is not None
        )
        self._python(stop_at_brace=True, statement_mode=statement_mode)
        self._expect("}")
        inner = "".join(self.out)
        newlines = inner.count("\n")
        self.out = saved_out
        self.last = saved_last

        expression = _braceExpression(inner, self.filename, base, self._fresh)
        self._emit(f"({expression}),")
        if newlines:
            self._emit("\n" * newlines)
        self.last = ","

    def _is_jsx_start(self) -> bool:
        if self.last not in _EXPRESSION_START:
            return False
        nxt = self._peek(1)
        if nxt == ">":
            return True
        return nxt.isalpha() or nxt == "_"

    # -- JSX parsing --------------------------------------------------------

    def _element(self) -> None:
        self._expect("<")

        if self._peek() == ">":
            self._advance()
            self._emit("[")
            self._children(closing=None)
            self._emit("]")
            self.last = "]"
            return

        name = self._tag_name()
        self._emit("el(")
        self._emit(name)
        self.last = "("
        # Attributes are emitted in their own buffer so the separator before
        # them is only written when there is at least one.
        saved = self.out
        self.out = []
        self_closing = self._attributes()
        attributes = "".join(self.out)
        self.out = saved
        if attributes:
            self._emit(", ")
            self._emit(attributes)

        if self_closing:
            self._emit(")")
            self.last = ")"
            return

        self._emit("children=[" if attributes else ", children=[")
        self._children(closing=name)
        self._emit("])")
        self.last = ")"

    def _tag_name(self) -> str:
        match = _TAG_NAME_RE.match(self.source, self.i)
        if match is None:
            raise self._error("expected a JSX tag name")
        name = match.group(0)
        if not (name[0].isalpha() or name[0] == "_"):
            raise self._error("expected a JSX tag name")
        self._advance(len(name))
        return name

    def _attributes(self) -> bool:
        """Parse attributes; return True when the tag is self-closing."""
        while True:
            self._skip_space()
            ch = self._peek()

            if not ch:
                raise self._error("unterminated JSX tag")
            if ch == "/" and self._peek(1) == ">":
                self._advance(2)
                return True
            if ch == ">":
                self._advance()
                return False

            if ch == "{":
                self._advance()
                if self._startswith("**"):
                    self._advance(2)
                self._emit("**(")
                self._python(stop_at_brace=True)
                self._expect("}")
                self._emit("),")
                continue

            name = self._attribute_name()
            self._skip_space()

            if self._peek() != "=":
                self._emit(f"{name}=True,")
                continue

            self._advance()
            self._skip_space()
            value_start = self._peek()

            if value_start in "'\"":
                value = self._jsx_string()
                self._emit_property(name, repr(html.unescape(value)))
            elif value_start == "{":
                self._advance()
                self._emit(f"{name}=")
                self._brace()
            else:
                raise self._error(f"invalid value for attribute {name!r}")

    def _attribute_name(self) -> str:
        start = self.i
        if not (self._peek().isalpha() or self._peek() == "_"):
            raise self._error("expected an attribute name")
        self._advance()
        while self.i < len(self.source) and (
            self.source[self.i].isalnum() or self.source[self.i] in "_-"
        ):
            self._advance()
        return self.source[start : self.i]

    def _emit_property(self, name: str, code: str) -> None:
        if name.isidentifier():
            self._emit(f"{name}={code},")
        else:
            self._emit(f"**{{{name!r}: {code}}},")

    def _jsx_string(self) -> str:
        quote = self._peek()
        self._advance()
        start = self.i
        while self.i < len(self.source) and self.source[self.i] != quote:
            self._advance()
        if self.i >= len(self.source):
            raise self._error("unterminated JSX string")
        value = self.source[start : self.i]
        self._advance()
        return value

    def _children(self, *, closing: str | None) -> None:
        while True:
            if self.i >= len(self.source):
                raise self._error("unterminated JSX element")
            ch = self.source[self.i]

            if ch == "<" and self._peek(1) == "/":
                self._closing_tag(closing)
                return
            if ch == "<":
                self._element()
                self._emit(",")
                continue
            if ch == "{":
                self._advance()
                self._brace()
                continue

            start = self.i
            while self.i < len(self.source) and self.source[self.i] not in "<{":
                self._advance()
            raw = self.source[start : self.i]
            if raw.strip():
                cleaned = _cleanText(html.unescape(raw))
                if cleaned:
                    self._emit(f"{cleaned!r},")
                self._emit("\n" * raw.count("\n"))
            else:
                self._emit(raw)

    def _closing_tag(self, expected: str | None) -> None:
        self._expect("<")
        self._expect("/")
        if self._peek() == ">":
            self._advance()
            if expected is not None:
                raise self._error(f"expected </{expected}>")
            return
        name = self._tag_name()
        self._skip_space()
        self._expect(">")
        if expected is None:
            raise self._error("expected </> to close a fragment")
        if name != expected:
            raise self._error(f"expected </{expected}> but found </{name}>")
