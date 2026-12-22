"""Rendered structure and interactions of the rs-code window."""

from __future__ import annotations

from collections.abc import Iterator
from pathlib import Path

from ruo import Root
from ruo.element import el
from ruo.events import KeyboardEvent
from ruo.layout import Size
from ruo_lang.import_hook import install
from ruo_test import HeadlessBackend, Node, TextNode

ROOT = Path(__file__).resolve().parents[1]
install([ROOT])

from app.index import Index  # noqa: E402  (needs the JSX hook above)


def render(size: tuple[int, int] = (1280, 800)) -> tuple[HeadlessBackend, Node]:
    backend = HeadlessBackend()
    container = backend.createRoot()
    Root(backend, container, size=Size(*size)).render(el(Index, params={}))
    return backend, container


def texts(node: Node | TextNode) -> str:
    if isinstance(node, TextNode):
        return node.text
    return "".join(texts(child) for child in node.children)


def nodes(node: Node | TextNode) -> Iterator[Node]:
    if isinstance(node, Node):
        yield node
        for child in node.children:
            yield from nodes(child)


def byClass(container: Node, class_name: str) -> Node:
    return next(
        node
        for node in nodes(container)
        if class_name in str(node.props.get("className") or "").split()
    )


def test_renders_the_vs_code_shell():
    _backend, container = render()
    page = texts(container)
    for probe in ("EXPLORER", "ACME-APP", "index.py", "TERMINAL", "main*"):
        assert probe in page


def test_clicking_a_file_opens_its_tab_and_content():
    _backend, container = render()
    row = next(
        node
        for node in nodes(container)
        if callable(node.props.get("onPress")) and texts(node).strip() == "about.py"
    )
    row.props["onPress"]()
    page = texts(container)
    assert "About screen: version and credits." in page


def test_terminal_input_runs_a_command():
    _backend, container = render()
    field = byClass(container, "terminal-input")
    field.props["onChange"]("help")
    field.props["onKeyDown"](KeyboardEvent("keydown", key="Enter"))
    page = texts(container)
    assert "Available commands:" in page
    assert "clear" in page


def test_typing_in_the_editor_updates_the_code():
    backend, container = render()
    line = byClass(container, "code-line")
    backend.key(line, key="Z")
    assert "Z" in texts(container)
    backend.key(line, key="ArrowRight", modifiers={"shift"})
    backend.key(line, key="Y")
    assert "ZY" in texts(container)


def test_palette_opens_from_the_menu_and_toggles_the_terminal():
    _backend, container = render()
    view_menu = next(
        node
        for node in nodes(container)
        if callable(node.props.get("onPress")) and texts(node).strip() == "View"
    )
    view_menu.props["onPress"]()
    toggle = next(
        node
        for node in nodes(container)
        if callable(node.props.get("onPress")) and texts(node).strip().startswith("Toggle Terminal")
    )
    toggle.props["onPress"]()
    assert "Type 'help' to list the terminal commands." not in texts(container)


def test_reselecting_the_activity_collapses_the_sidebar():
    _backend, container = render()
    explorer = next(
        node
        for node in nodes(container)
        if node.props.get("ariaLabel") == "explorer" and callable(node.props.get("onPress"))
    )
    explorer.props["onPress"]()
    assert "EXPLORER" not in texts(container)
    assert "TERMINAL" in texts(container)


def test_dragging_the_sidebar_handle_resizes_it():
    backend, container = render()
    handle = byClass(container, "resize-x")
    assert byClass(container, "sidebar").frame.width == 260
    backend.pointer(handle, "pointerdown", x=260, page_x=260)
    backend.pointer(handle, "pointermove", x=320, page_x=320)
    assert byClass(container, "sidebar").frame.width == 320
    backend.pointer(handle, "pointerup", x=320, page_x=320)


def test_clicking_a_line_places_the_caret():
    backend, container = render()
    line = byClass(container, "code-line")
    x = 52 + 7.8 * 3
    backend.pointer(line, "pointerdown", x=x, page_x=x)
    assert "Ln 1, Col 4" in texts(container)


def test_dragging_in_the_editor_selects_lines():
    backend, container = render()
    line = byClass(container, "code-line")
    backend.pointer(line, "pointerdown", x=60, page_x=60, buttons=1)
    backend.pointer(line, "pointermove", x=60, y=40, page_x=60, page_y=40, buttons=1)
    assert "Ln 3" in texts(container)


def test_pasting_from_the_system_clipboard_inserts_it():
    backend, container = render()
    surface = next(node for node in nodes(container) if callable(node.props.get("onPaste")))
    backend.clipboard(surface, "paste", data="from the system")
    assert "from the system" in texts(container)


def test_double_clicking_a_line_selects_a_word():
    backend, container = render()
    line = byClass(container, "code-line")
    x = 52 + 7.8 * 10  # inside "dashboard" on the first line
    backend.pointer(line, "dblclick", x=x, page_x=x)
    assert "(9 selected)" in texts(container)


def test_dragging_after_a_double_click_selects_whole_words():
    backend, container = render()
    line = byClass(container, "code-line")
    x = 52 + 7.8 * 10  # inside "dashboard"
    backend.pointer(line, "dblclick", x=x, page_x=x)
    assert "(9 selected)" in texts(container)
    x = 52 + 7.8 * 20  # inside "screen"
    backend.pointer(line, "pointermove", x=x, y=5, page_x=x, page_y=5, buttons=1)
    assert "(16 selected)" in texts(container)


def tabNames(container):
    return [
        texts(node).strip()
        for node in nodes(container)
        if "tab" in str(node.props.get("className") or "").split()
    ]


def test_reopening_a_closed_editor_from_the_menu():
    backend, container = render()
    assert tabNames(container) == ["index.py", "Button.py"]
    byClass(byClass(container, "tab"), "tab-close").props["onPress"]()
    assert tabNames(container) == ["Button.py"]
    file_menu = next(
        node
        for node in nodes(container)
        if callable(node.props.get("onPress")) and texts(node).strip() == "File"
    )
    file_menu.props["onPress"]()
    reopen = next(
        node
        for node in nodes(container)
        if callable(node.props.get("onPress"))
        and texts(node).strip().startswith("Reopen Closed Editor")
    )
    reopen.props["onPress"]()
    assert tabNames(container) == ["Button.py", "index.py"]


def test_ime_composition_shows_then_commits():
    backend, container = render()
    surface = next(
        node for node in nodes(container) if callable(node.props.get("onCompositionEnd"))
    )
    backend.composition(surface, "compositionstart")
    backend.composition(surface, "compositionupdate", data="漢")
    # The composed text is displayed, the caret does not move yet.
    assert "漢" in texts(container)
    assert "Ln 1, Col 1" in texts(container)
    backend.composition(surface, "compositionend", data="漢")
    # Committed: one character, so the caret moved one column.
    assert "Ln 1, Col 2" in texts(container)
