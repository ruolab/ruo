"""Animation and transition events through the runtime and the headless backend."""

from __future__ import annotations

from ruo import Root, View
from ruo.events import AnimationEvent, TransitionEvent
from ruo_test import HeadlessBackend, Node


def makeRoot() -> tuple[Root, HeadlessBackend, Node]:
    backend = HeadlessBackend()
    container = backend.createRoot()
    return Root(backend, container), backend, container


def child(node: Node, index: int = 0) -> Node:
    found = node.children[index]
    assert isinstance(found, Node)
    return found


def test_animation_events_carry_name_elapsed_time_and_pseudo() -> None:
    root, backend, container = makeRoot()
    seen: list[tuple[str, str, float, str]] = []
    root.render(
        View(
            onAnimationStart=lambda event: seen.append(
                (event.type, event.animation_name, event.elapsed_time, event.pseudo_element)
            ),
            onAnimationIteration=lambda event: seen.append(
                (event.type, event.animation_name, event.elapsed_time, event.pseudo_element)
            ),
            onAnimationEnd=lambda event: seen.append(
                (event.type, event.animation_name, event.elapsed_time, event.pseudo_element)
            ),
            onAnimationCancel=lambda event: seen.append(
                (event.type, event.animation_name, event.elapsed_time, event.pseudo_element)
            ),
        )
    )
    node = child(container)

    backend.animation(node, "animationstart", name="spin", elapsed=0.0)
    backend.animation(node, "animationiteration", name="spin", elapsed=1.0)
    backend.animation(node, "animationend", name="spin", elapsed=2.0, pseudo="::before")
    backend.animation(node, "animationcancel", name="spin", elapsed=0.5)

    assert seen == [
        ("animationstart", "spin", 0.0, ""),
        ("animationiteration", "spin", 1.0, ""),
        ("animationend", "spin", 2.0, "::before"),
        ("animationcancel", "spin", 0.5, ""),
    ]


def test_transition_events_carry_property_name_elapsed_time_and_pseudo() -> None:
    root, backend, container = makeRoot()
    seen: list[tuple[str, str, float, str]] = []
    root.render(
        View(
            onTransitionRun=lambda event: seen.append(
                (event.type, event.property_name, event.elapsed_time, event.pseudo_element)
            ),
            onTransitionStart=lambda event: seen.append(
                (event.type, event.property_name, event.elapsed_time, event.pseudo_element)
            ),
            onTransitionEnd=lambda event: seen.append(
                (event.type, event.property_name, event.elapsed_time, event.pseudo_element)
            ),
            onTransitionCancel=lambda event: seen.append(
                (event.type, event.property_name, event.elapsed_time, event.pseudo_element)
            ),
        )
    )
    node = child(container)

    backend.transition(node, "transitionrun", name="opacity", elapsed=0.0)
    backend.transition(node, "transitionstart", name="opacity", elapsed=0.1)
    backend.transition(node, "transitionend", name="opacity", elapsed=0.4, pseudo="::after")
    backend.transition(node, "transitioncancel", name="opacity", elapsed=0.2)

    assert seen == [
        ("transitionrun", "opacity", 0.0, ""),
        ("transitionstart", "opacity", 0.1, ""),
        ("transitionend", "opacity", 0.4, "::after"),
        ("transitioncancel", "opacity", 0.2, ""),
    ]


def test_animation_and_transition_events_bubble_but_are_not_cancelable() -> None:
    animation = AnimationEvent("animationstart")
    transition = TransitionEvent("transitionrun")

    assert (animation.bubbles, animation.cancelable) == (True, False)
    assert (transition.bubbles, transition.cancelable) == (True, False)
