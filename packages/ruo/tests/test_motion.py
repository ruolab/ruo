"""Tests for opt-in atomic motion props."""

from __future__ import annotations

from typing import Any

import pytest

from ruo import (
    Element,
    Root,
    Style,
    Text,
    View,
    component,
    m,
    motion,
    motionComponent,
    useReducedMotion,
)
from ruo.css import Environment, Keyframes
from ruo_test import HeadlessBackend, Node


def makeRoot(backend: HeadlessBackend | None = None) -> tuple[Root, Node]:
    backend = backend or HeadlessBackend()
    container = backend.createRoot()
    return Root(backend, container), container


class KeyframesBackend(HeadlessBackend):
    """Headless backend that records dynamic keyframes."""

    def __init__(self) -> None:
        super().__init__()
        self.keyframes: dict[str, Keyframes] = {}

    def defineKeyframes(self, name: str, keyframes: Keyframes) -> None:
        self.keyframes[name] = keyframes


def renderedStyle(container: Node) -> Style:
    node = container.children[0]
    assert isinstance(node, Node)
    style = node.props.get("style")
    assert isinstance(style, Style)
    return style


def test_animate_is_opt_in_and_preserves_existing_style() -> None:
    root, container = makeRoot()
    root.render(Text(children=["plain"], style=Style(opacity=0.5)))
    style = renderedStyle(container)
    assert style.opacity == 0.5
    assert style.animation is None

    root.render(Text(children=["plain"], style=Style(opacity=0.5)))
    assert renderedStyle(container).opacity == 0.5


def test_animate_empty_mapping_is_a_noop() -> None:
    root, container = makeRoot()
    root.render(Text(children=["plain"], style=Style(opacity=0.5), animate={}))
    style = renderedStyle(container)
    assert style.opacity == 0.5
    assert style.animation is None


def test_animate_merges_style_targets_without_requiring_keyframes() -> None:
    root, container = makeRoot()
    root.render(
        Text(
            children=["motion"],
            style=Style(opacity=0, color="black"),
            animate={"opacity": 1, "background-color": "#FFFFFF"},
        )
    )
    style = renderedStyle(container)
    assert style.opacity == 1
    assert style.backgroundColor == "#FFFFFF"
    assert style.color == "black"
    assert style.animation is None


def test_animate_generates_keyframes_for_backends_that_support_them() -> None:
    backend = KeyframesBackend()
    root, container = makeRoot(backend)
    root.render(
        Text(
            children=["motion"],
            style=Style(opacity=0),
            animate={"opacity": 1, "backgroundColor": "#FFFFFF"},
            initial={"opacity": 0, "backgroundColor": "#000000"},
        )
    )

    style = renderedStyle(container)
    assert style.opacity == 1
    assert style.backgroundColor == "#FFFFFF"
    assert style.animation is not None
    assert ".2s ease both" in style.animation

    name = style.animation.split(" ", 1)[0]
    keyframes = backend.keyframes[name]
    assert keyframes.name == name
    assert keyframes.frames[0].declarations == {
        "opacity": "0",
        "backgroundColor": "#000000",
    }
    assert keyframes.frames[1].declarations == {
        "opacity": "1",
        "backgroundColor": "#FFFFFF",
    }


def test_animate_names_change_only_when_targets_change() -> None:
    backend = KeyframesBackend()
    root, _ = makeRoot(backend)
    root.render(Text(children=["x"], animate={"opacity": 1}))
    root.render(Text(children=["x"], animate={"opacity": 1}))
    root.render(Text(children=["x"], animate={"opacity": 0}))
    assert len(backend.keyframes) == 2


def test_transform_shorthands_are_atomic_motion_props() -> None:
    root, container = makeRoot()
    root.render(
        Text(
            children=["motion"],
            style=Style(transform="rotate(5deg)"),
            animate={
                "x": 10,
                "y": "50%",
                "scale": 1.1,
                "scaleX": 0.9,
                "scaleY": 0.8,
                "rotate": 45,
                "skewX": 5,
                "skewY": -5,
            },
            initial={
                "x": 0,
                "y": 0,
                "scale": 1,
                "scaleX": 1,
                "scaleY": 1,
                "rotate": 0,
                "skewX": 0,
                "skewY": 0,
            },
        )
    )
    transform = renderedStyle(container).transform
    assert isinstance(transform, str)
    assert transform.startswith("rotate(5deg) translateX(10px)")
    assert "translateY(50%)" in transform
    assert "scale(1.1)" in transform
    assert "scaleX(0.9)" in transform
    assert "scaleY(0.8)" in transform
    assert "rotate(45deg)" in transform
    assert "skewX(5deg)" in transform
    assert "skewY(-5deg)" in transform


def test_keyframes_arrays_per_property() -> None:
    backend = KeyframesBackend()
    root, container = makeRoot(backend)
    root.render(
        Text(children=["x"], animate={"opacity": [0, 1, 0.5], "color": ["#000000", "#FFFFFF"]})
    )
    style = renderedStyle(container)
    assert style.opacity == 0.5
    assert style.color == "#FFFFFF"

    generated = [
        keyframes
        for keyframes in backend.keyframes.values()
        if keyframes.frames[0].declarations.keys() == {"opacity"}
    ]
    assert generated
    opacityFrames = generated[0].frames
    assert [frame.declarations["opacity"] for frame in opacityFrames] == ["0", "1", "0.5"]
    assert [frame.offset for frame in opacityFrames] == [0.0, 0.5, 1.0]


def test_motion_transition_and_motion_transition_alias() -> None:
    backend = KeyframesBackend()
    root, container = makeRoot(backend)
    root.render(
        Text(
            children=["x"],
            animate={"opacity": 1},
            transition={
                "duration": 0.4,
                "ease": "easeOut",
                "delay": 0.1,
                "repeat": 2,
                "repeatType": "mirror",
            },
        )
    )
    style = renderedStyle(container)
    assert style.animation is not None
    assert "0.4s ease-out 0.1s 3 alternate both" in style.animation

    root.render(
        Text(
            children=["x"],
            animate={"opacity": 0},
            motionTransition={"duration": "300ms"},
        )
    )
    style = renderedStyle(container)
    assert style.animation is not None
    assert "0.3s ease both" in style.animation


def test_spring_transition_generates_sampled_keyframes() -> None:
    backend = KeyframesBackend()
    root, container = makeRoot(backend)
    root.render(
        Text(
            children=["x"],
            style=Style(opacity=1),
            animate={"opacity": 1},
            initial={"opacity": 0},
            transition={"type": "spring", "duration": 0.5, "stiffness": 120, "damping": 12},
        )
    )
    style = renderedStyle(container)
    assert style.animation is not None
    assert "0.5s linear both" in style.animation
    name = style.animation.split(" ", 1)[0]
    keyframes = backend.keyframes[name]
    assert len(keyframes.frames) == 61
    assert keyframes.frames[0].declarations == {"opacity": "0.0"}
    assert keyframes.frames[-1].declarations == {"opacity": "1.0"}


def test_variants_select_animate_initial_and_transition() -> None:
    root, container = makeRoot()
    root.render(
        Text(
            children=["x"],
            variants={
                "hidden": {"opacity": 0, "x": -10},
                "visible": {
                    "opacity": 1,
                    "x": 0,
                    "transition": {"duration": 0.4},
                },
            },
            initial="hidden",
            animate="visible",
        )
    )
    style = renderedStyle(container)
    assert style.opacity == 1
    assert style.transform == "translateX(0px)"


def test_reduced_motion_skips_generated_animation_but_applies_final_style() -> None:
    backend = KeyframesBackend()
    root, container = makeRoot(backend)
    root.environment = Environment(reducedMotion=True)
    root.render(Text(children=["x"], animate={"opacity": 1, "x": 10}, initial={"opacity": 0}))
    style = renderedStyle(container)
    assert style.opacity == 1
    assert style.transform == "translateX(10px)"
    assert style.animation is None
    assert backend.keyframes == {}


def test_animate_rejects_unknown_keys_and_bad_values() -> None:
    root, _ = makeRoot()
    with pytest.raises(ValueError, match="unsupported animate key 'definitely-not-a-style'"):
        root.render(Text(children=["x"], animate={"definitely-not-a-style": 1}))
    with pytest.raises(ValueError, match="must be a string or number"):
        root.render(Text(children=["x"], animate={"opacity": None}))
    with pytest.raises(ValueError, match="animate must be a mapping"):
        root.render(Text(children=["x"], animate=True))


def test_animate_works_on_any_host_component_not_only_text() -> None:
    root, container = makeRoot()
    root.render(View(animate={"opacity": 0.5}, children=[Text(children=["x"])]))
    assert renderedStyle(container).opacity == 0.5


def test_developer_component_accepts_and_forwards_animate() -> None:
    @component
    def Card(
        animate: dict[str, object] | None = None,
        initial: dict[str, object] | None = None,
        children: list[object] | None = None,
    ) -> Element:
        return View(
            animate=animate,
            initial=initial,
            children=children or [],
        )

    root, container = makeRoot()
    root.render(
        Card(
            animate={"opacity": 1},
            initial={"opacity": 0},
            children=[Text(children=["x"])],
        )
    )
    assert renderedStyle(container).opacity == 1


def test_motion_props_apply_to_custom_component_output_by_default() -> None:
    @component
    def Card(children: list[object] | None = None) -> Element:
        return View(children=children or [])

    root, container = makeRoot()
    root.render(
        View(
            children=[
                Card(
                    animate={"opacity": 0.5},
                    whileHover={"opacity": 1},
                    children=[Text(children=["x"])],
                )
            ]
        )
    )
    cardView = container.children[0].children[0]  # type: ignore[union-attr]
    assert isinstance(cardView, Node)
    assert cardView.props["style"].opacity == 0.5
    assert cardView.props["_whileHoverStyle"].opacity == 1
    assert cardView.kind == "View"


def test_motion_props_apply_to_every_fragment_root() -> None:
    @component
    def Pair() -> list[Element]:
        return [Text(children=["a"]), Text(children=["b"])]

    root, container = makeRoot()
    root.render(View(children=[Pair(animate={"opacity": 0.25})]))
    pair = container.children[0]
    assert isinstance(pair, Node)
    for child in pair.children:
        assert isinstance(child, Node)
        assert child.props["style"].opacity == 0.25


def test_motion_aliases_for_host_components_and_custom_components() -> None:
    @component
    def Card() -> Element:
        return Text(children=["x"])

    assert motionComponent(Card) is Card
    assert motion(Card) is Card
    root, container = makeRoot()
    root.render(m.View(animate={"opacity": 1}))
    assert renderedStyle(container).opacity == 1


def test_use_reduced_motion_reads_root_environment() -> None:
    root, container = makeRoot()
    root.environment = Environment(reducedMotion=True)

    @component
    def Reduced() -> Element:
        return Text(children=[str(useReducedMotion())])

    root.render(Reduced())
    node = container.children[0]
    assert isinstance(node, Node)
    assert getattr(node.children[0], "text", None) == "True"


def test_3d_motion_shorthands_merge_into_transform() -> None:
    root, container = makeRoot()
    root.render(
        Text(
            children=["x"],
            animate={
                "z": 10,
                "rotateX": 20,
                "rotateY": 30,
                "rotateZ": 40,
                "scaleZ": 1.5,
            },
            initial={"z": 0, "rotateX": 0, "rotateY": 0, "rotateZ": 0, "scaleZ": 1},
        )
    )
    transform = renderedStyle(container).transform
    assert isinstance(transform, str)
    assert "translateZ(10px)" in transform
    assert "rotateX(20deg)" in transform
    assert "rotateY(30deg)" in transform
    assert "rotateZ(40deg)" in transform
    assert "scaleZ(1.5)" in transform


def test_motion_origin_and_perspective_props() -> None:
    root, container = makeRoot()
    root.render(
        Text(
            children=["x"],
            animate={"opacity": 1, "originX": 0, "originY": 100, "transformPerspective": 800},
        )
    )
    style = renderedStyle(container)
    assert style.transformOrigin == "0% 100%"
    assert style.perspective == 800


def test_motion_rejects_keyframe_arrays_for_transform_shorthands() -> None:
    root, _ = makeRoot()
    with pytest.raises(ValueError, match="keyframes arrays for transform shorthand"):
        root.render(Text(children=["x"], animate={"x": [0, 10]}))


def test_keyframe_objects_times_and_per_property_transition() -> None:
    backend = KeyframesBackend()
    root, container = makeRoot(backend)
    root.render(
        Text(
            children=["x"],
            animate={
                "opacity": [
                    {"value": 0, "offset": 0},
                    {"value": 1, "offset": 0.2},
                    {"value": 0.5, "offset": 1},
                ],
                "width": [0, 10],
            },
            initial={"width": 0},
            transition={"duration": 1, "width": {"duration": 0.25}},
        )
    )
    animation = renderedStyle(container).animation
    assert isinstance(animation, str)
    assert "1.0s" in animation
    assert "0.25s" in animation
    opacityKeyframes = next(
        keyframes
        for keyframes in backend.keyframes.values()
        if set(keyframes.frames[0].declarations) == {"opacity"}
    )
    assert [frame.offset for frame in opacityKeyframes.frames] == [0.0, 0.2, 1.0]


def test_times_define_keyframe_offsets() -> None:
    backend = KeyframesBackend()
    root, _ = makeRoot(backend)
    root.render(
        Text(
            children=["x"],
            animate={"opacity": [0, 1, 0.5]},
            transition={"times": [0, 0.25, 1]},
        )
    )
    opacityKeyframes = next(iter(backend.keyframes.values()))
    assert [frame.offset for frame in opacityKeyframes.frames] == [0.0, 0.25, 1.0]


def test_repeat_delay_expands_into_a_longer_timeline() -> None:
    backend = KeyframesBackend()
    root, container = makeRoot(backend)
    root.render(
        Text(
            children=["x"],
            animate={"opacity": 1},
            initial={"opacity": 0},
            transition={"duration": 1, "repeat": 1, "repeatDelay": 0.5},
        )
    )
    animation = renderedStyle(container).animation
    assert isinstance(animation, str)
    assert "3.0s" in animation
    keyframes = next(iter(backend.keyframes.values()))
    assert len(keyframes.frames) == 5


def test_while_gesture_styles_are_expanded() -> None:
    root, container = makeRoot()
    root.render(
        Text(
            children=["x"],
            animate={"opacity": 1},
            style=Style(transform="rotate(5deg)"),
            whileHover={"opacity": 0.5, "x": 5},
            whileTap={"scale": 0.9},
            whileFocus={"color": "#FF0000"},
        )
    )
    props = container.children[0].props  # type: ignore[union-attr]
    hover = props["_whileHoverStyle"]
    assert hover.opacity == 0.5
    assert hover.transform == "rotate(5deg) translateX(5px)"
    tap = props["_whileTapStyle"]
    assert tap.transform == "rotate(5deg) scale(0.9)"
    focus = props["_whileFocusStyle"]
    assert focus.color == "#FF0000"


def test_while_hover_accepts_variant_names() -> None:
    root, container = makeRoot()
    root.render(
        Text(
            children=["x"],
            animate={"opacity": 1},
            variants={"hovered": {"opacity": 0.2}},
            whileHover="hovered",
        )
    )
    props = container.children[0].props  # type: ignore[union-attr]
    assert props["_whileHoverStyle"].opacity == 0.2


def test_motion_config_provides_default_transition() -> None:
    from ruo import MotionConfig
    from ruo.element import el

    backend = KeyframesBackend()
    root, container = makeRoot(backend)
    root.render(
        el(
            MotionConfig,
            transition={"duration": 1},
            children=[Text(children=["x"], animate={"opacity": 1})],
        )
    )
    style = renderedStyle(container)
    assert style.animation is not None
    assert "1.0s" in style.animation


def test_animate_prop_is_not_forwarded_to_the_backend() -> None:
    root, container = makeRoot()
    root.render(Text(children=["x"], animate={"opacity": 1}))
    node = container.children[0]
    assert isinstance(node, Node)
    forwarded: dict[str, Any] = dict(node.props)
    assert "animate" not in forwarded
