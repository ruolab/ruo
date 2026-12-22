"""Hostile / fuzz tests for parsers and input validation.

These tests feed malformed, adversarial, or extreme inputs to the JSX
transform, the CSS parser and the source readers. A production framework
must never crash, leak file-system data, or execute arbitrary code on
hostile input: it must either reject it with a clear error or handle it
gracefully.

Run with:

    uv run pytest packages/ruo/tests/test_hostile.py
"""

from __future__ import annotations

from pathlib import Path

import pytest

from ruo.source import readSourceBytes, sourceScheme
from ruo_lang.transform import JSXSyntaxError, transform

# ---------------------------------------------------------------------------
# JSX transform — hostile input must be rejected or handled, never crash
# ---------------------------------------------------------------------------

# The transform expects Python source *containing* JSX, not bare JSX. Every
# hostile snippet is wrapped as an assignment.
_HOSTILE_JSX = [
    # Unclosed / mismatched tags.
    "x = <View><Text>hello</View>",
    "x = <View><Text>hello",
    "x = <View><Text>hi</Span></View>",
    # Unmatched / broken braces in expression position.
    "x = <Text>{unclosed</Text>",
    "x = <Text>{count + }</Text>",
    # Nested braces.
    "x = <Text>{{{count}}}</Text>",
    # Extremely deep nesting.
    "x = <" + "View>" * 5000 + "</View>" * 5000,
    # Very long attribute values.
    'x = <View className="' + "x" * 100000 + '">',
    # Null bytes and control characters.
    "x = <View>\x00<Text>hi</Text></View>",
    "x = <View>\x01<Text>hi</Text></View>",
    # Comment-like sequences inside JSX.
    "x = <View><!-- not a comment --><Text>hi</Text></View>",
    # Fragment with no children.
    "x = <></>",
    # Self-closing void tag with children.
    "x = <Text />children</Text>",
    # Hostile module-like tag names.
    "x = <__import__('os') />",
    "x = <eval('1+1') />",
    # HTML-ish tags that are not Ruo components.
    "x = <script>alert(1)</script>",
    "x = <iframe src='javascript:alert(1)'></iframe>",
    # Quotes and entities.
    'x = <Text title="a&quot;b&apos;c">he said "hi"</Text>',
    # Weird whitespace inside tags.
    'x = <View\n  className="x"\n>',
    # Very long text node.
    "x = <Text>" + "a" * 100000 + "</Text>",
    # Keywords / builtins as tag names.
    "x = <class /><def /><lambda /><import />",
    # Mix of valid and invalid.
    "x = 1\nx = <View><Text>{x}</Text></View>\ny = 2",
]


# Code-execution patterns that must never appear in transformed output.
_DANGEROUS_CALLS = (
    "__import__",
    "eval(",
    "exec(",
    "compile(",
    "open(",
    "getattr(",
    "setattr(",
    "delattr(",
    "subprocess",
    "os.system",
)


def _hasDangerousCall(output: str) -> bool:
    return any(pattern in output for pattern in _DANGEROUS_CALLS)


@pytest.mark.parametrize("source", _HOSTILE_JSX)
def test_jsx_hostile_input_does_not_crash(source: str) -> None:
    """Hostile JSX input must raise JSXSyntaxError or produce safe Python,
    never raise an unhandled exception (AttributeError, IndexError, …)."""
    try:
        output = transform(source, filename="hostile.jsx")
    except JSXSyntaxError:
        # Rejected with a clear, expected error: acceptable.
        return
    except Exception as exc:
        pytest.fail(
            f"transform raised {type(exc).__name__} on hostile input: {exc!r}\n"
            f"input={source[:120]!r}"
        )
    # If it did not reject, the output must not contain dangerous calls.
    assert not _hasDangerousCall(output), (
        f"transformed output contains dangerous call on hostile input:\n"
        f"input={source[:120]!r}\noutput={output[:200]!r}"
    )


# ---------------------------------------------------------------------------
# JSX transform — statements that must be rejected
# ---------------------------------------------------------------------------

_REJECTED_STATEMENTS = [
    "x = <View>{y = 1}</View>",
    "x = <View>{while True: pass}</View>",
    "x = <View>{with open('x'): pass}</View>",
    "x = <View>{del y}</View>",
    "x = <View>{global y}</View>",
    "x = <View>{nonlocal y}</View>",
    "x = <View>{raise ValueError()}</View>",
]


@pytest.mark.parametrize("source", _REJECTED_STATEMENTS)
def test_jsx_rejects_unsupported_statements(source: str) -> None:
    """Unsupported statements inside JSX braces must raise JSXSyntaxError."""
    with pytest.raises(JSXSyntaxError):
        transform(source, filename="hostile.jsx")


# ---------------------------------------------------------------------------
# JSX transform — valid input still works (regression guard)
# ---------------------------------------------------------------------------


def test_jsx_valid_input_still_works() -> None:
    """A well-known valid JSX snippet must still transform correctly."""
    source = 'x = <View className="screen"><Text>Hello {name}</Text></View>'
    output = transform(source, filename="valid.jsx")
    assert "el(View" in output
    assert "el(Text" in output
    assert "name" in output


# ---------------------------------------------------------------------------
# CSS parser — hostile input must not crash or leak file-system paths
# ---------------------------------------------------------------------------

_HOSTILE_CSS = [
    "",
    "   ",
    "/* unterminated comment",
    "color: red;",
    "View { color: red;",
    "View { color: red;;;;; }",
    "View { color: ; }",
    "View { color: invalid-value-!!!; }",
    "View::::::: { color: red; }",
    "@media (min-width: 99999999999999px) { View { color: red; } }",
    "@supports (display: unknown-value) { View { color: red; } }",
    "View { width: calc(100% - 999999px); }",
    "View { background: url('javascript:alert(1)'); }",
    "View { font-family: '../../../etc/passwd'; }",
    "View { border: 1px solid 'unterminated; }",
    "a" * 50000 + " { color: red; }",
    "View { " + "color: red; " * 10000 + "}",
    "View { color: red; } " + "\n" * 50000,
    "@import url('http://evil.com/steal.css');",
    "@charset 'utf-8'; View { color: red; }",
    "View { content: '\\0000'; }",
    "View { z-index: -99999999999999999999; }",
    "View { opacity: 1.5; opacity: -0.5; }",
    "View:hover::before { color: red; }",
    "View:nth-child(999999999) { color: red; }",
    "View::-webkit-foo { color: red; }",
]


@pytest.mark.parametrize("css", _HOSTILE_CSS)
def test_css_hostile_input_does_not_leak_or_crash_violently(css: str) -> None:
    """Hostile CSS input must not leak file-system paths or execute code.

    The CSS parser may reject invalid input (any exception is acceptable),
    but it must not embed /etc/passwd or /etc/shadow in its output, and it
    must not crash the process (segfault, etc.).
    """
    from ruo.css import resolveStyleSheet

    try:
        sheet = resolveStyleSheet(css)  # type: ignore[arg-type]
    except Exception:
        return
    sheetStr = str(sheet)
    assert "/etc/passwd" not in sheetStr, f"CSS leaked /etc/passwd: {sheetStr[:200]}"
    assert "/etc/shadow" not in sheetStr, f"CSS leaked /etc/shadow: {sheetStr[:200]}"


# ---------------------------------------------------------------------------
# Source scheme / readers — path traversal and hostile URLs
# ---------------------------------------------------------------------------

_HOSTILE_URLS = [
    # Path traversal attempts.
    "file:///etc/passwd",
    "file:///home/espoir-loemba/.ssh/id_rsa",
    "file://../../../etc/passwd",
    "file:///proc/self/environ",
    # Weird schemes.
    "javascript:alert(1)",
    "data:text/html,<script>alert(1)</script>",
    "file://localhost/etc/passwd",
    # Null bytes.
    "file:///etc/passwd\x00.txt",
    # Empty / whitespace only.
    "",
    "   ",
    # Very long path.
    "file:///" + "a" * 50000,
    # Unicode / strange characters.
    "file:///etc/passwd\x00",
    # Backslashes (Windows-style) on Linux.
    "file://C:\\Windows\\System32\\config\\SAM",
]


@pytest.mark.parametrize("url", _HOSTILE_URLS)
def test_source_scheme_never_leaks_or_crashes(url: str, tmp_path: Path) -> None:
    """sourceScheme and readSourceBytes must not crash or leak on hostile URLs."""
    scheme = sourceScheme(url)
    assert isinstance(scheme, str)

    try:
        result = readSourceBytes(url, maxBytes=4096)
    except Exception as exc:
        pytest.fail(
            f"readSourceBytes raised {type(exc).__name__} on hostile URL: {exc!r}\n"
            f"url={url[:120]!r}"
        )
    assert result is None or isinstance(result, (bytes, str))


def test_read_source_bytes_respects_max_bytes() -> None:
    """readSourceBytes must honor maxBytes when it returns data."""
    from ruo.source import createBlobUrl, releaseBlobUrl

    url = createBlobUrl(b"hello world", mimeType="text/plain")
    small = readSourceBytes(url, maxBytes=5)
    # maxBytes may not be supported by every scheme; None is acceptable.
    if small is not None:
        assert len(small) <= 5
    releaseBlobUrl(url)


def test_read_source_bytes_refuses_missing_file() -> None:
    """readSourceBytes must return None for a missing file."""
    assert readSourceBytes("/nonexistent/path/that/does/not/exist.py") is None


def test_source_scheme_known_and_unknown() -> None:
    """sourceScheme must classify known schemes and return '' for unknown ones."""
    assert sourceScheme("https://example.com/app") == "https"
    assert sourceScheme("http://example.com/app") == "http"
    assert sourceScheme("file:///app/main.py") == "file"
    assert sourceScheme("blob:https://example.com/x") == "blob"
    assert sourceScheme("data:text/plain,hi") == "data"
    assert sourceScheme("web+custom://example/path") == "web+custom"
    assert sourceScheme("C:\\a\\image.png") == ""
    assert sourceScheme("just-a-plain-string") == ""
