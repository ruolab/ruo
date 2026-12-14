"""Hot reload keeps component state and re-runs the edited effects."""

from __future__ import annotations

from collections.abc import Callable
from typing import Any

from ruo import Root, Text, View, useEffect, useState
from ruo.element import el
from ruo.layout import Size
from ruo_test import HeadlessBackend


def _component(source: str, runs: list[str]) -> Callable[..., Any]:
    """Compile *source* as module ``screen``: a reload makes a new object."""
    namespace: dict[str, Any] = {
        "__name__": "screen",
        "Text": Text,
        "View": View,
        "useEffect": useEffect,
        "useState": useState,
        "runs": runs,
    }
    exec(compile(source, "screen.py", "exec"), namespace)
    component: Callable[..., Any] = namespace["Screen"]
    return component


_SOURCE = """
def Screen():
    count, setCount = useState(0)
    useEffect(lambda: runs.append("{label}"), [])
    return View(children=[Text(children=["{label}"])])
"""


def test_edited_component_reruns_its_effects() -> None:
    runs: list[str] = []
    root = Root(HeadlessBackend(), HeadlessBackend().createRoot(), size=Size(100, 100))
    root.render(el(_component(_SOURCE.replace("{label}", "a"), runs)))
    root.render(el(_component(_SOURCE.replace("{label}", "b"), runs)))
    assert runs == ["a", "b"]


def test_unchanged_reload_and_inline_components_keep_effects() -> None:
    runs: list[str] = []
    root = Root(HeadlessBackend(), HeadlessBackend().createRoot(), size=Size(100, 100))
    root.render(el(_component(_SOURCE.replace("{label}", "a"), runs)))
    # Same source re-imported (another module was edited): no re-run.
    root.render(el(_component(_SOURCE.replace("{label}", "a"), runs)))

    def Parent() -> Any:
        def Inline() -> Any:
            useEffect(lambda: runs.append("inline"), [])
            return View()

        return el(Inline)

    root.render(el(Parent))
    root.render(el(Parent))
    assert runs == ["a", "inline"]
