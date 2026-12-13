"""Tests for the JSX transform."""

from __future__ import annotations

import asyncio
from collections.abc import AsyncIterator, Callable

import pytest

from ruo_lang import JSXSyntaxError, transform

SINGLE_LINE_CASES = [
    ("x = <View />", "x = el(View)"),
    (
        'x = <View title="hi" count={n + 1} disabled />',
        "x = el(View, title='hi',count=(n + 1),disabled=True,)",
    ),
    ("x = <Text>Hello</Text>", "x = el(Text, children=['Hello',])"),
    (
        'x = <Text animate={{"opacity": 1}}>x</Text>',
        """x = el(Text, animate=({"opacity": 1}),children=['x',])""",
    ),
    ("x = <Text>Hello {name}</Text>", "x = el(Text, children=['Hello ',(name),])"),
    ("x = <><A /><B /></>", "x = [el(A),el(B),]"),
    ('s = "<View />"', 's = "<View />"'),
    ("# <View />", "# <View />"),
    ("x = a < b", "x = a < b"),
    ("x = a < B", "x = a < B"),
    ("x = (a) < B", "x = (a) < B"),
    ("x = <View {**props} />", "x = el(View, **(props),)"),
    (
        'x = <View aria-label="close" />',
        "x = el(View, **{'aria-label': 'close'},)",
    ),
    (
        "x = <View>{cond and <Text>hi</Text>}</View>",
        "x = el(View, children=[(cond and el(Text, children=['hi',])),])",
    ),
    ('d = {"a": <View />}', 'd = {"a": el(View)}'),
    ("x = <Text>it's fine</Text>", 'x = el(Text, children=["it\'s fine",])'),
    ("x = <Text>a &amp; b</Text>", "x = el(Text, children=['a & b',])"),
    ('x = <View title="a &amp; b" />', "x = el(View, title='a & b',)"),
    ("x = <Text>  spaced  </Text>", "x = el(Text, children=['  spaced  ',])"),
    ("x = <Text>\ta\t</Text>", "x = el(Text, children=[' a ',])"),
    ("x = <Text>{a}{b}</Text>", "x = el(Text, children=[(a),(b),])"),
    ("def f():\n    return <View />", "def f():\n    return el(View)"),
]


@pytest.mark.parametrize(("source", "expected"), SINGLE_LINE_CASES)
def test_transform(source: str, expected: str) -> None:
    result = transform(source)
    assert result == expected
    compile(result, "<test>", "exec")


MULTILINE_SOURCE = """\
def App():
    return <View>
        <Text>Hi</Text>
    </View>
"""

MULTILINE_EXPECTED = """\
def App():
    return el(View, children=[
        el(Text, children=['Hi',]),
    ])
"""


def test_multiline_keeps_line_numbers() -> None:
    result = transform(MULTILINE_SOURCE)
    assert result == MULTILINE_EXPECTED
    assert result.count("\n") == MULTILINE_SOURCE.count("\n")
    compile(result, "<test>", "exec")


def test_multiline_text_is_cleaned() -> None:
    source = "x = <Text>\n  Hello\n  World\n</Text>"
    result = transform(source)
    assert "Hello World" in result
    assert result.count("\n") == source.count("\n")
    compile(result, "<test>", "exec")


def test_lowercase_tag_is_transformed() -> None:
    assert transform("x = <view />") == "x = el(view)"


def test_lowercase_identifier_tag_is_transformed() -> None:
    assert transform("x = <icon size={16} />") == "x = el(icon, size=(16),)"


@pytest.mark.parametrize(
    "source",
    [
        "x = <View>",
        "x = <View></Text>",
        "x = <>",
        "x = <View title={unclosed />",
        "x = <View title=unquoted />",
    ],
)
def test_errors(source: str) -> None:
    with pytest.raises(JSXSyntaxError):
        transform(source, "example.py")


def test_error_reports_location() -> None:
    with pytest.raises(JSXSyntaxError, match=r"example\.py:1:\d+"):
        transform("x = <View>", "example.py")


class _Node:
    def __init__(self, **props: object) -> None:
        self.props = props


def _el(componentType: Callable[..., object], **props: object) -> object:
    return componentType(**props)


def _flatten(value: object) -> list[object]:
    if value is None or isinstance(value, bool):
        return []
    if isinstance(value, (list, tuple)):
        result: list[object] = []
        for item in value:
            result.extend(_flatten(item))
        return result
    return [value]


def _block_children(block: str, **namespace: object) -> list[object]:
    indented = "".join(f"    {line}\n" for line in block.splitlines())
    source = "result = <View>{\n" + indented + "}</View>"
    result = transform(source)
    compile(result, "<test>", "exec")
    scope: dict[str, object] = {"el": _el, "View": _Node, "Text": _Node, **namespace}
    exec(result, scope)
    view = scope["result"]
    assert isinstance(view, _Node)
    children = view.props["children"]
    return _flatten(children)


def test_if_block_renders_when_true() -> None:
    children = _block_children("if ok: <Text>a</Text>", ok=True)
    assert len(children) == 1
    assert isinstance(children[0], _Node)
    assert children[0].props["children"] == ["a"]


def test_if_block_renders_nothing_when_false() -> None:
    assert _block_children("if ok: <Text>a</Text>", ok=False) == []


def test_if_else_block() -> None:
    block = "if ok:\n    <Text>a</Text>\nelse:\n    <Text>b</Text>"
    children = _block_children(block, ok=False)
    assert len(children) == 1
    assert isinstance(children[0], _Node)
    assert children[0].props["children"] == ["b"]


def test_if_block_with_several_children() -> None:
    block = "if ok:\n    <Text>a</Text>\n    <Text>b</Text>"
    children = _block_children(block, ok=True)
    assert [child.props["children"] for child in children if isinstance(child, _Node)] == [
        ["a"],
        ["b"],
    ]


def test_elif_block() -> None:
    block = "if a:\n    <Text>a</Text>\nelif b:\n    <Text>b</Text>\nelse:\n    <Text>c</Text>"
    children = _block_children(block, a=False, b=True)
    assert len(children) == 1
    assert isinstance(children[0], _Node)
    assert children[0].props["children"] == ["b"]


def test_for_block_renders_every_item() -> None:
    children = _block_children("for i in range(3): <Text>{i}</Text>")
    assert [child.props["children"] for child in children if isinstance(child, _Node)] == [
        [0],
        [1],
        [2],
    ]


def test_nested_for_block_is_flattened() -> None:
    block = "for i in range(2):\n    for j in range(2):\n        <Text>{i}{j}</Text>"
    children = _block_children(block)
    assert len(children) == 4


def test_empty_block_bodies_render_nothing() -> None:
    assert _block_children("if True: ") == []
    assert _block_children("for i in range(3): ") == []


def test_unsupported_statement_is_rejected() -> None:
    with pytest.raises(JSXSyntaxError, match="Assign"):
        transform("x = <View>{n = 1}</View>")
    for statement in ("while True:\n    pass", "try:\n    pass\nexcept: pass", "with x:\n    pass"):
        with pytest.raises(JSXSyntaxError, match="unsupported statement"):
            transform("x = <View>{" + statement + "}</View>")


def test_for_else_block() -> None:
    block = "for x in items:\n    <Text>{x}</Text>\nelse:\n    <Text>empty</Text>"
    full = _block_children(block, items=[1, 2])
    assert len(full) == 2
    empty = _block_children(block, items=[])
    assert len(empty) == 1
    assert isinstance(empty[0], _Node)
    assert empty[0].props["children"] == ["empty"]


MATCH_BLOCK = (
    "match state:\n"
    '    case "loading":\n'
    "        <Text>loading</Text>\n"
    '    case "error" | "failed":\n'
    "        <Text>error</Text>\n"
    "    case other if len(other) > 3:\n"
    "        <Text>{other}</Text>\n"
    "    case _:\n"
    "        <Text>idle</Text>"
)


@pytest.mark.parametrize(
    ("state", "expected"),
    [("loading", "loading"), ("failed", "error"), ("longer", "longer"), ("idle", "idle")],
)
def test_match_block(state: str, expected: str) -> None:
    children = _block_children(MATCH_BLOCK, state=state)
    assert len(children) == 1
    assert isinstance(children[0], _Node)
    assert children[0].props["children"] == [expected]


def test_match_with_several_children() -> None:
    block = (
        "match state:\n"
        "    case 1:\n"
        "        <Text>a</Text>\n"
        "        <Text>b</Text>\n"
        "    case _:\n"
        "        <Text>c</Text>"
    )
    children = _block_children(block, state=1)
    assert [child.props["children"] for child in children if isinstance(child, _Node)] == [
        ["a"],
        ["b"],
    ]


def test_match_inside_for() -> None:
    block = (
        "for state in states:\n"
        "    match state:\n"
        '        case "a":\n'
        "            <Text>A</Text>\n"
        "        case _:\n"
        "            <Text>?</Text>"
    )
    children = _block_children(block, states=["a", "b"])
    assert [child.props["children"] for child in children if isinstance(child, _Node)] == [
        ["A"],
        ["?"],
    ]


def test_match_evaluates_subject_once() -> None:
    calls: list[int] = []

    def subject() -> str:
        calls.append(1)
        return "loading"

    children = _block_children(MATCH_BLOCK, state=subject())
    assert len(calls) == 1
    assert len(children) == 1


def test_match_tuple_subject() -> None:
    block = "match *items, tail:\n    case _:\n        <Text>{tail}</Text>"
    children = _block_children(block, items=[1, 2], tail=3)
    assert len(children) == 1
    assert isinstance(children[0], _Node)
    assert children[0].props["children"] == [3]


def test_match_captures_are_bound() -> None:
    block = (
        "match value:\n"
        "    case number if number > 10:\n"
        "        <Text>{number}</Text>\n"
        "    case _:\n"
        "        <Text>small</Text>"
    )
    children = _block_children(block, value=42)
    assert len(children) == 1
    assert isinstance(children[0], _Node)
    assert children[0].props["children"] == [42]


@pytest.mark.parametrize(
    "block",
    [
        "match value:\n    case Point(x, y):\n        <Text>{x}</Text>",
        "match value:\n    case [a, b]:\n        <Text>{a}</Text>",
        'match value:\n    case {"a": a}:\n        <Text>{a}</Text>',
    ],
)
def test_unsupported_patterns_are_rejected(block: str) -> None:
    with pytest.raises(JSXSyntaxError, match="unsupported pattern"):
        _block_children(block, value=None)


def test_async_for_block() -> None:
    source = (
        "async def App():\n"
        "    return <View>{async for x in source():\n"
        "        <Text>{x}</Text>}</View>\n"
    )
    result = transform(source)
    compile(result, "<test>", "exec")

    async def source_gen() -> AsyncIterator[str]:
        yield "a"
        yield "b"

    scope: dict[str, object] = {"el": _el, "View": _Node, "Text": _Node, "source": source_gen}
    exec(result, scope)
    app = scope["App"]
    assert callable(app)
    view = app()
    resolved = asyncio.run(view)
    children = _flatten(resolved.props["children"])
    assert [child.props["children"] for child in children if isinstance(child, _Node)] == [
        ["a"],
        ["b"],
    ]


def test_async_for_else_is_rejected() -> None:
    source = (
        "async def App():\n"
        "    return <View>{async for x in source():\n"
        "        <Text>{x}</Text>\n"
        "    else:\n"
        "        <Text>none</Text>}</View>\n"
    )
    with pytest.raises(JSXSyntaxError, match="async for"):
        transform(source)


def test_indented_else_aligns_with_if() -> None:
    source = (
        "def App(show):\n"
        "    return <View>\n"
        "        {if show:\n"
        "            <Text>a</Text>\n"
        "        else:\n"
        "            <Text>b</Text>}\n"
        "    </View>\n"
    )
    result = transform(source)
    compile(result, "<test>", "exec")
    scope: dict[str, object] = {"el": _el, "View": _Node, "Text": _Node}
    exec(result, scope)
    app = scope["App"]
    assert callable(app)
    view = app(False)
    assert isinstance(view, _Node)
    children = view.props["children"]
    assert isinstance(children, list)
    assert children[0].props["children"] == ["b"]


def test_block_on_its_own_line() -> None:
    source = (
        "def App(show):\n"
        "    return <View>{\n"
        "        if show:\n"
        "            <Text>a</Text>\n"
        "        else:\n"
        "            <Text>b</Text>\n"
        "    }</View>\n"
    )
    result = transform(source)
    compile(result, "<test>", "exec")
    scope: dict[str, object] = {"el": _el, "View": _Node, "Text": _Node}
    exec(result, scope)
    app = scope["App"]
    assert callable(app)
    view = app(True)
    assert isinstance(view, _Node)
    children = view.props["children"]
    assert isinstance(children, list)
    assert children[0].props["children"] == ["a"]


def test_inline_if_block() -> None:
    source = "x = <View>{if ok: <Text>a</Text>}</View>"
    result = transform(source)
    compile(result, "<test>", "exec")
    scope: dict[str, object] = {"el": _el, "View": _Node, "Text": _Node, "ok": True}
    exec(result, scope)
    view = scope["x"]
    assert isinstance(view, _Node)
    children = _flatten(view.props["children"])
    assert len(children) == 1
    assert isinstance(children[0], _Node)
    assert children[0].props["children"] == ["a"]


def test_block_preserves_line_count() -> None:
    source = (
        "def App():\n"
        "    return <View>{\n"
        "        if ok:\n"
        "            <Text>a</Text>\n"
        "    }</View>\n"
        "\n"
        "def Other():\n"
        "    return 1\n"
    )
    result = transform(source)
    assert result.count("\n") == source.count("\n")
    compile(result, "<test>", "exec")


def test_static_imports_are_rewritten_to_the_loader() -> None:
    assert transform('from "global.css" import styles') == (
        "styles = __ruo_static__('global.css', key='styles')"
    )
    assert (
        transform("from './icon.svg' import icon as logo") == "logo = __ruo_static__('./icon.svg')"
    )
    # Line numbers are preserved for tracebacks.
    source = 'x = 1\nfrom "a.css" import a\nraise SystemExit\n'
    result = transform(source)
    assert result.count("\n") == source.count("\n")
    compile(result, "<test>", "exec")
