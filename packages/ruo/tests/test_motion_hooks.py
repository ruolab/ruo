"""Tests for imperative motion values, transforms, springs and controls."""

from __future__ import annotations

from ruo import (
    AnimationControls,
    Element,
    LazyMotion,
    MotionValue,
    Root,
    Style,
    Text,
    View,
    component,
    useAnimation,
    useMotionValue,
    useSpring,
    useTransform,
)
from ruo.layout import Size
from ruo_test import HeadlessBackend, Node


def makeRoot() -> tuple[object, Node]:
    from ruo import Root

    backend = HeadlessBackend()
    container = backend.createRoot()
    return Root(backend, container), container


def test_motion_value_identity_survives_renders() -> None:
    seen: list[MotionValue[int]] = []

    @component
    def App() -> Element:
        value = useMotionValue(1)
        seen.append(value)
        return Text(children=[str(value.get())])

    root, _ = makeRoot()
    root.render(App())  # type: ignore[attr-defined]
    root.render(App())  # type: ignore[attr-defined]
    assert seen[0] is seen[1]
    seen[0].set(2)
    assert seen[0].get() == 2


def test_use_transform_derives_values() -> None:
    source: list[MotionValue[int]] = []
    derived: list[MotionValue[int]] = []

    @component
    def App() -> Element:
        value = useMotionValue(1)
        doubled = useTransform(value, lambda current: current * 2)
        source.append(value)
        derived.append(doubled)
        return Text(children=[str(doubled.get())])

    root, _ = makeRoot()
    root.render(App())  # type: ignore[attr-defined]
    assert derived[0].get() == 2
    source[0].set(3)
    assert derived[0].get() == 6


def test_use_spring_settles_on_the_source_value() -> None:
    source: list[MotionValue[float]] = []
    spring: list[MotionValue[float]] = []

    @component
    def App() -> Element:
        value = useMotionValue(0.0)
        followed = useSpring(value, {"stiffness": 120, "damping": 14})
        source.append(value)
        spring.append(followed)
        return Text(children=[str(followed.get())])

    root, _ = makeRoot()
    root.render(App())  # type: ignore[attr-defined]
    source[0].set(10.0)
    assert spring[0].get() == 10.0


def test_use_animation_controls_re_render_the_owner() -> None:
    controls: list[AnimationControls] = []

    @component
    def App() -> Element:
        animation = useAnimation()
        controls.append(animation)
        return View(animate=animation, children=[Text(children=["x"])])

    root, container = makeRoot()
    root.render(App())  # type: ignore[attr-defined]
    node = container.children[0]
    assert isinstance(node, Node)
    initialStyle = node.props.get("style")
    assert initialStyle is None or initialStyle.opacity is None

    controls[0].start({"opacity": 0.5})
    node = container.children[0]
    assert isinstance(node, Node)
    assert node.props["style"].opacity == 0.5


def test_use_scroll_tracks_root_scroll() -> None:
    from ruo import ScrollValues, useScroll

    values: list[ScrollValues] = []

    @component
    def App() -> Element:
        scroll = useScroll()
        values.append(scroll)
        return Text(children=[f"{scroll.scrollY.get():g}"])

    root, container = makeRoot()
    root.render(App())  # type: ignore[attr-defined]
    root.setScroll(10, 25)  # type: ignore[attr-defined]
    assert values[0].scrollX.get() == 10
    assert values[0].scrollY.get() == 25
    node = container.children[0]
    assert isinstance(node, Node)
    assert getattr(node.children[0], "text", None) == "25"


def test_lazy_motion_wrapper_returns_children() -> None:
    child = Text(children=["x"])
    assert LazyMotion(children=[child]) == [child]


class LayoutBackend(HeadlessBackend):
    """Headless backend recording FLIP layout animations."""

    def __init__(self) -> None:
        super().__init__()
        self.layoutCalls: list[tuple[object, object]] = []

    def animateLayout(self, node: object, previous: object, current: object) -> None:
        self.layoutCalls.append((previous, current))


def test_layout_prop_flip_animates_frame_changes() -> None:
    backend = LayoutBackend()
    container = backend.createRoot()
    root = Root(backend, container, size=Size(100, 100))
    root.render(View(style=Style(width=10, height=10), layout=True))
    root.render(View(style=Style(width=20, height=10), layout=True))
    assert backend.layoutCalls
    previous, current = backend.layoutCalls[-1]
    assert previous.width == 10  # type: ignore[attr-defined]
    assert current.width == 20  # type: ignore[attr-defined]
