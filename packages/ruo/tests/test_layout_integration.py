"""Tests that the reconciler lays out the mounted tree."""

from __future__ import annotations

import os
from collections.abc import Callable
from typing import Any

import pytest

from ruo import Button, Element, Image, Input, Link, Root, Text, View, useState
from ruo.element import el
from ruo.layout import Box, Frame, Size, layout, layoutSubtree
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
    # flexShrink 0: overflow content keeps its size, as on the web.
    root.render(View(children=[View(style=Style(height=300, flexShrink=0))]))

    assert root.contentSize.width <= 200
    assert root.contentSize.height == 300


def test_paint_only_update_skips_layout() -> None:
    root, container, backend = makeCountingRoot()
    setter: list[Callable[[bool], None]] = []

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

    root.render(el(Card))
    backend.calls.clear()

    setter[0](True)

    assert backend.calls == []
    view = container.children[0]
    assert isinstance(view, Node)
    assert view.frame == Frame(0, 0, 50, 20)


def test_layout_change_still_reflows() -> None:
    root, container, _backend = makeCountingRoot()
    setter: list[Callable[[int], None]] = []

    def Card() -> Element:
        width, setWidth = useState(50)
        setter.append(setWidth)
        return View(style=Style(width=width, height=20))

    root.render(el(Card))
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

    def Labels() -> Element:
        value, setValue = useState("b")
        setter.append(setValue)
        return View(children=[Text(children=["a"]), Text(children=[value])])

    root.render(el(Labels))
    backend.calls.clear()

    setter[0]("c")

    measured = [text for text, _maxWidth, _style in backend.calls]
    assert "a" not in measured
    assert "c" in measured


def treeFrames(node: Any) -> dict[tuple[int, ...], Frame]:
    frames: dict[tuple[int, ...], Frame] = {}

    def walk(item: Any, path: tuple[int, ...]) -> None:
        frame = getattr(item, "frame", None)
        if frame is not None:
            frames[path] = frame
        for index, child in enumerate(getattr(item, "children", [])):
            walk(child, (*path, index))

    walk(node, ())
    return frames


def test_incremental_layout_matches_a_fresh_layout(
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    import ruo.runtime as runtimeModule

    calls: list[Any] = []
    original = layoutSubtree

    def counting(box: Any, measure: Any, theme: Any, **kwargs: Any) -> Any:
        calls.append(box)
        return original(box, measure, theme, **kwargs)

    monkeypatch.setattr(runtimeModule, "layoutSubtree", counting)
    # Incremental relayout belongs to the Python path; the native path lays
    # the whole tree out in one call.
    monkeypatch.setattr(runtimeModule, "nativeInstanceLayout", lambda: None)

    def Card(label: str) -> Element:
        return View(style=Style(width=100, height=40), children=[Text(children=[label])])

    setter: list[Callable[[str], None]] = []

    def App() -> Element:
        value, setValue = useState("a")
        setter.append(setValue)
        return View(
            style=Style(width=200, height=100, gap=10),
            children=[el(Card, label=value), el(Card, label="stable")],
        )

    root, container = makeRoot()
    root.render(el(App))
    calls.clear()

    setter[0]("longer")

    assert len(calls) == 1, "only the changed card should be laid out again"
    freshRoot, freshContainer = makeRoot()
    freshRoot.render(
        View(
            style=Style(width=200, height=100, gap=10),
            children=[el(Card, label="longer"), el(Card, label="stable")],
        )
    )
    assert treeFrames(container) == treeFrames(freshContainer)


def test_layout_subtree_restores_a_box() -> None:
    backend = HeadlessBackend()
    page = Box(
        style=Style(width=200, height=100),
        children=[
            Box(style=Style(width=80, height=20)),
            Box(style=Style(width=60, height=30)),
        ],
    )
    layout(page, Size(200, 100), backend.measureText)

    card = page.children[1]
    assert card.frame == Frame(0, 20, 60, 30)

    card.frame = Frame(0, 0, 0, 0)
    layoutSubtree(card, backend.measureText)

    assert card.frame == Frame(0, 20, 60, 30)
    assert card.lastSize == Size(60, 30)


def test_incremental_layout_matches_fresh_on_auto_sizes() -> None:
    shadow: dict[str, Any] = {"label": "a", "wide": False}
    setters: dict[str, Callable[[Any], None]] = {}

    def page(label: str, wide: bool) -> Element:
        return View(
            style=Style(width=200, padding=5, gap=4),
            children=[
                View(
                    style=Style(width=300 if wide else 120),
                    children=[
                        Text(children=[label]),
                        View(
                            style=Style(position="absolute", right=2, bottom=2, width=10, height=10)
                        ),
                    ],
                ),
                View(style=Style(flex=1, height=30), children=[Text(children=["footer"])]),
                View(
                    style=Style(flexDirection="row", flexWrap="wrap", gap=2),
                    children=[Text(children=["wrap me please"])],
                ),
            ],
        )

    def App() -> Element:
        label, setLabel = useState("a")
        wide, setWide = useState(False)
        setters["label"] = setLabel
        setters["wide"] = setWide
        return page(label, wide)

    root, container = makeRoot()
    root.render(el(App))

    updates: list[tuple[str, Any]] = [
        ("label", "un texte bien plus long"),
        ("wide", True),
        ("label", "court"),
    ]
    for name, value in updates:
        shadow[name] = value
        setters[name](value)
        freshRoot, freshContainer = makeRoot()
        freshRoot.render(page(shadow["label"], shadow["wide"]))
        assert treeFrames(container) == treeFrames(freshContainer)

    with root.batch():
        shadow["label"] = "deux changements"
        shadow["wide"] = False
        setters["label"]("deux changements")
        setters["wide"](False)
    freshRoot, freshContainer = makeRoot()
    freshRoot.render(page(shadow["label"], shadow["wide"]))
    assert treeFrames(container) == treeFrames(freshContainer)


def test_text_shrinks_to_fit_by_default() -> None:
    root, container = makeRoot()
    root.render(View(children=[Text(children=["hi"])]))

    page = container.children[0]
    assert isinstance(page, Node)
    text = page.children[0]
    assert isinstance(text, Node)
    # Headless text measurement: one character is 16px wide by default,
    # like the browser's initial font size.
    assert text.frame is not None
    assert text.frame.width == 32


def test_long_text_still_wraps_at_the_container_width() -> None:
    root, container = makeRoot()
    root.render(View(children=[Text(children=["aaaa bbbb cccc dddd eeee ffff"])]))

    page = container.children[0]
    assert isinstance(page, Node)
    text = page.children[0]
    assert isinstance(text, Node)
    assert text.frame is not None
    assert text.frame.width == 200
    assert text.frame.height > 16


def test_button_shrinks_to_fit_by_default() -> None:
    root, container = makeRoot()
    root.render(View(children=[Button(children=[Text(children=["ok"])])]))

    page = container.children[0]
    assert isinstance(page, Node)
    button = page.children[0]
    assert isinstance(button, Node)
    assert button.frame is not None
    assert button.frame.width == 32


def test_link_shrinks_to_fit_by_default() -> None:
    root, container = makeRoot()
    root.render(View(children=[Link(children=["docs"])]))

    page = container.children[0]
    assert isinstance(page, Node)
    link = page.children[0]
    assert isinstance(link, Node)
    assert link.frame is not None
    assert link.frame.width == 64


def test_raw_text_inherits_the_parent_font_size() -> None:
    root, container = makeRoot()
    root.render(View(children=[Button(style=Style(fontSize=20), children=["Save"])]))

    page = container.children[0]
    assert isinstance(page, Node)
    button = page.children[0]
    assert isinstance(button, Node)
    assert button.frame is not None
    # Headless text measurement: one character is fontSize px wide.
    assert button.frame.width == 80


def test_raw_text_frame_is_inset_by_the_parent_padding() -> None:
    root, container = makeRoot()
    root.render(
        View(
            children=[
                Button(style=Style(fontSize=16, padding=10, borderWidth=2), children=["Save"])
            ]
        )
    )

    page = container.children[0]
    assert isinstance(page, Node)
    button = page.children[0]
    assert isinstance(button, Node)
    text = button.children[0]
    assert not isinstance(text, Node)
    assert text.frame is not None
    # The text frame already sits inside the padding and border of the button,
    # so painting must not subtract them a second time.
    assert (text.frame.x, text.frame.y) == (12, 12)
    assert text.frame.width == 64


def test_aspect_ratio_ratio_string_sizes_the_other_axis() -> None:
    from ruo.css import styleFromMapping

    style = styleFromMapping({"style": {"width": "160px", "aspect-ratio": "16 / 9"}})
    assert style is not None
    root, container = makeRoot()
    root.render(View(style=Style(alignItems="flex-start"), children=[View(style=style)]))

    page = container.children[0]
    assert isinstance(page, Node)
    box = page.children[0]
    assert isinstance(box, Node)
    assert box.frame == Frame(0, 0, 160, 90)


def test_text_input_has_an_intrinsic_height() -> None:
    root, container = makeRoot()
    root.render(View(children=[Input()]))

    page = container.children[0]
    assert isinstance(page, Node)
    field = page.children[0]
    assert isinstance(field, Node)
    assert field.frame is not None
    assert field.frame.height > 0


class ImageBackend(HeadlessBackend):
    def measureImage(self, src: str) -> Size | None:
        return Size(30, 20) if src == "logo" else None


def test_image_gets_its_intrinsic_size() -> None:
    backend = ImageBackend()
    container = backend.createRoot()
    root = Root(backend, container, size=Size(200, 100))
    root.render(View(children=[Image(src="logo")]))

    page = container.children[0]
    assert isinstance(page, Node)
    image = page.children[0]
    assert isinstance(image, Node)
    assert image.frame == Frame(0, 0, 30, 20)


def test_explicit_image_size_wins_over_the_intrinsic_one() -> None:
    backend = ImageBackend()
    container = backend.createRoot()
    root = Root(backend, container, size=Size(200, 100))
    root.render(View(children=[Image(src="logo", style=Style(width=10, height=10))]))

    page = container.children[0]
    assert isinstance(page, Node)
    image = page.children[0]
    assert isinstance(image, Node)
    assert image.frame == Frame(0, 0, 10, 10)


def test_incremental_layout_moves_unchanged_siblings() -> None:
    from ruo.element import el
    from ruo.runtime import Root

    backend = HeadlessBackend()
    container = backend.createRoot()
    root = Root(backend, container, size=Size(200, 400))

    def tree(height: int) -> Any:
        return el(
            "View",
            style=Style(flexDirection="column"),
            children=[
                el("View", style=Style(height=height)),
                el("View", style=Style(width=10, height=10)),
            ],
        )

    root.render(tree(20))
    column = container.children[0]
    assert isinstance(column, Node)
    square = column.children[1]
    assert isinstance(square, Node)
    assert square.frame is not None and square.frame.y == 20
    root.render(tree(50))
    assert square.frame is not None and (square.frame.y, square.frame.height) == (50, 10)


def test_native_style_cache_never_reuses_a_dead_style() -> None:
    import gc

    backend = HeadlessBackend()
    widths = []
    for width in range(1, 40):
        # Each style dies before the next one is built, so CPython often hands
        # the next Style the same address: the cache must notice.
        page = Box(style=Style(width=200), children=[Box(style=Style(width=width, height=5))])
        layout(page, Size(200, 100), backend.measureText)
        frame = page.children[0].frame
        assert frame is not None
        widths.append(frame.width)
        del page
        gc.collect()
    assert widths == [float(width) for width in range(1, 40)]


def test_native_core_exports_every_entry_point() -> None:
    native = pytest.importorskip("ruo_native")
    from ruo import layout as layoutModule

    for name in ("layout", "layout_subtree", "layout_instances", "stats", "fallback_reasons"):
        assert callable(getattr(native, name)), name
    if os.environ.get("RUO_LAYOUT", "").strip().lower() != "python":
        assert layoutModule.nativeInstanceLayout() is not None


def test_native_fallback_is_counted_by_reason() -> None:
    native = pytest.importorskip("ruo_native")
    if os.environ.get("RUO_LAYOUT", "").strip().lower() == "python":
        pytest.skip("native core disabled")
    backend = HeadlessBackend()
    # repeat() is not ported: the native core falls back safely to Python.
    before = native.fallback_reasons().get("gridTemplate", 0)
    page = Box(
        style=Style(width=100, height=100, display="grid", gridTemplateColumns="repeat(2, 1fr)"),
        children=[Box(style=Style(width=10, height=10))],
    )
    layout(page, Size(100, 100), backend.measureText)
    assert native.fallback_reasons().get("gridTemplate", 0) == before + 1
