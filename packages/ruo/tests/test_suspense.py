"""Tests for Suspense fallback routing."""

from __future__ import annotations

import asyncio
import time
from collections.abc import Callable

from ruo import Element, Root, Suspense, Text, View, component
from ruo_test import HeadlessBackend, Node, toDict


def makeRoot() -> tuple[Root, Node]:
    backend = HeadlessBackend()
    container = backend.createRoot()
    return Root(backend, container), container


def test_suspense_supplies_fallback_to_nested_async_components() -> None:
    @component
    async def Slow() -> Element:
        await asyncio.sleep(0)
        return Text(children=["ready"])

    root, container = makeRoot()
    posted: list[Callable[[], None]] = []
    root.post = posted.append

    root.render(
        View(
            children=[
                Suspense(
                    fallback=Text(children=["loading"]),
                    children=[Slow()],
                )
            ]
        )
    )
    assert toDict(container)["children"][0]["children"][0]["children"] == ["loading"]

    deadline = time.time() + 5
    while not posted and time.time() < deadline:
        time.sleep(0.005)
    assert posted, "async component never resolved"
    while posted:
        posted.pop(0)()
    assert toDict(container)["children"][0]["children"][0]["children"] == ["ready"]
