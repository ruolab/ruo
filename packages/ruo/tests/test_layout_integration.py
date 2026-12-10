"""Tests that the reconciler lays out the mounted tree."""

from __future__ import annotations

from collections.abc import Callable

from ruo import Element, Root, Text, View, component, useState
from ruo.layout import Frame, Size
from ruo.style import Style
from ruo_test import HeadlessBackend, Node


class CountingBackend(HeadlessBackend):
    """Headless backend that records every text measurement."""

    def __init__(self) -> None:
        self.calls: list[tuple[str, float, Style]] = []

    def measureText(self, text: str, style: Style, maxWidth: float) -> Size:
        self.calls.append((text, maxWidth, style))
        return super().measureText(text, style, maxWidth)


def makeRoot(width: float = 200, height: float = 100) -> tuple[Root, Node]:
    backend = HeadlessBackend()
    container = backend.createRoot()
    return Root(backend, container, size=Size(width, height)), container


def makeCountingRoot(width: float = 200, height: float = 100) -> tuple[Root, Node, CountingBackend]:
    backend = CountingBackend()
    container = backend.createRoot()
    return Root(backend, container, size=Size(width, height)), container, backend


def test_frames_are_applied() -> None:
    root, container = makeRoot()
    root.render(
        View(
            style=Style(width=200, height=100, padding=10),
            children=[Text(children=["Hi"])],
        )
    )
    view = container.children[0]
    assert isinstance(view, Node)
    assert view.frame == Frame(0, 0, 200, 100)
    text = view.children[0]
    assert isinstance(text, Node)
    assert text.frame is not None
    assert (text.frame.x, text.frame.y) == (10, 10)


def test_rerender_updates_frames() -> None:
    root, container = makeRoot()
    root.render(View(style=Style(width="50%", height=50)))
    view = container.children[0]
    assert isinstance(view, Node)
    assert view.frame == Frame(0, 0, 100, 50)

    root.render(View(style=Style(width="25%", height=50)))
    view = container.children[0]
    assert isinstance(view, Node)
    assert view.frame == Frame(0, 0, 50, 50)


def test_set_size_relayouts() -> None:
    root, container = makeRoot()
    root.render(View(style=Style(width="100%", height=20)))
    view = container.children[0]
    assert isinstance(view, Node)
    assert view.frame is not None
    assert view.frame.width == 200

    root.setSize(Size(100, 100))
    view = container.children[0]
    assert isinstance(view, Node)
    assert view.frame is not None
    assert view.frame.width == 100


def test_absolute_child_is_positioned() -> None:
    root, container = makeRoot()
    root.render(
        View(
            style=Style(width=200, height=100),
            children=[
                View(style=Style(position="absolute", right=10, bottom=10, width=30, height=20))
            ],
        )
    )
    view = container.children[0]
    assert isinstance(view, Node)
    child = view.children[0]
    assert isinstance(child, Node)
    assert child.frame == Frame(160, 70, 30, 20)


def test_style_mapping_from_jsx_is_applied() -> None:
    root, container = makeRoot()
    root.render(View(style={"padding": 10, "height": 40}))
    view = container.children[0]
    assert isinstance(view, Node)
    assert view.frame == Frame(0, 0, 200, 40)
    assert view.props["style"] == Style(padding=10, height=40)


def test_page_fills_the_viewport() -> None:
    root, container = makeRoot()
    root.render(View())
    view = container.children[0]
    assert isinstance(view, Node)
    assert view.frame == Frame(0, 0, 200, 100)


def test_page_keeps_an_explicit_height() -> None:
    root, container = makeRoot()
    root.render(View(style=Style(height=30)))
    view = container.children[0]
    assert isinstance(view, Node)
    assert view.frame == Frame(0, 0, 200, 30)


def test_content_size_reports_overflow() -> None:
    root, _ = makeRoot()
    root.render(View(children=[View(style=Style(height=300))]))

    assert root.contentSize.width <= 200
    assert root.contentSize.height == 300


def test_paint_only_update_skips_layout() -> None:
    root, container, backend = makeCountingRoot()
    setter: list[Callable[[bool], None]] = []

    @component
    def Card() -> Element:
        hovered, setHovered = useState(False)
        setter.append(setHovered)
        return View(
            style=Style(
                width=50,
                height=20,
                backgroundColor="#FF0000" if hovered else "#000000",
            )
        )

    root.render(Card())
    backend.calls.clear()

    setter[0](True)

    assert backend.calls == []
    view = container.children[0]
    assert isinstance(view, Node)
    assert view.frame == Frame(0, 0, 50, 20)


def test_layout_change_still_reflows() -> None:
    root, container, _backend = makeCountingRoot()
    setter: list[Callable[[int], None]] = []

    @component
    def Card() -> Element:
        width, setWidth = useState(50)
        setter.append(setWidth)
        return View(style=Style(width=width, height=20))

    root.render(Card())
    setter[0](80)

    view = container.children[0]
    assert isinstance(view, Node)
    assert view.frame == Frame(0, 0, 80, 20)


def test_text_is_measured_once_per_layout_pass() -> None:
    root, _container, backend = makeCountingRoot()
    root.render(
        View(
            children=[
                Text(children=["hello"]),
                Text(children=["hello"]),
                View(style=Style(width=120), children=[Text(children=["hello"])]),
            ]
        )
    )

    keys = [(text, maxWidth, style) for text, maxWidth, style in backend.calls]
    assert len(keys) == len(set(keys))


def test_unchanged_text_is_not_remeasured_after_a_change() -> None:
    root, _container, backend = makeCountingRoot()
    setter: list[Callable[[str], None]] = []

    @component
    def Labels() -> Element:
        value, setValue = useState("b")
        setter.append(setValue)
        return View(children=[Text(children=["a"]), Text(children=[value])])

    root.render(Labels())
    backend.calls.clear()

    setter[0]("c")

    measured = [text for text, _maxWidth, _style in backend.calls]
    assert "a" not in measured
    assert "c" in measured
