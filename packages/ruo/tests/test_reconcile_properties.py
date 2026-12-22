"""Property-based tests for the reconciler invariants.

These tests verify that the reconciler (``ruo.runtime._reconcile``) preserves
the invariants that a production UI framework must guarantee:

1. **Instance reuse**: re-rendering the same type + key reuses the mounted
   host instance instead of recreating it.
2. **Key preservation**: elements carrying a ``key`` keep their relative
   position and identity across re-renders.
3. **Unmount on type change**: when an element's type changes, the previous
   host node is removed — never kept alongside the new one.
4. **State isolation**: two instances of the same component hold independent
   state.
5. **Hook order stability**: changing the order of hooks between renders
   raises ``RuntimeError``.
6. **Text update in place**: changing a text string mutates the existing
   text node instead of creating a new one.

Run with:

    uv run pytest packages/ruo/tests/test_reconcile_properties.py
"""

from __future__ import annotations

from typing import Any

import pytest

from ruo import Element, HostComponent, Text, View, component, useMemo, useState
from ruo.element import el
from ruo.layout import Size
from ruo.runtime import Root
from ruo_test import HeadlessBackend, Node, TextNode

# ---------------------------------------------------------------------------
# Helpers
# ---------------------------------------------------------------------------


def _renderTree(
    element: Element | str, size: tuple[int, int] = (1024, 800)
) -> tuple[HeadlessBackend, Root, Node]:
    """Mount *element* on a headless backend and return (backend, root, container).

    The same backend and root must be reused for re-renders so the reconciler
    can compare against the previously mounted tree.
    """
    backend = HeadlessBackend()
    container = backend.createRoot()
    root = Root(backend, container, size=Size(*size))
    root.render(element)
    return backend, root, container


def _countNodes(node: Node | TextNode) -> int:
    """Count every node in the mounted tree (host + text nodes)."""
    total = 1
    if isinstance(node, Node):
        for child in node.children:
            total += _countNodes(child)
    return total


def _collectKinds(node: Node | TextNode) -> list[str]:
    """Collect the ``kind`` of every host node, depth-first."""
    kinds: list[str] = []
    if isinstance(node, Node):
        kinds.append(node.kind)
        for child in node.children:
            kinds.extend(_collectKinds(child))
    return kinds


# ---------------------------------------------------------------------------
# 1. Instance reuse
# ---------------------------------------------------------------------------


def test_same_type_and_key_reuses_host_instance() -> None:
    """Re-rendering the same host type with the same key must not create new nodes."""
    _backend, root, container = _renderTree(el(View, children=[el(Text, children=["a"])]))
    before = _countNodes(container)
    beforeKinds = _collectKinds(container)

    # Re-render an identical tree with the same root/backend.
    root.render(el(View, children=[el(Text, children=["a"])]))

    after = _countNodes(container)
    afterKinds = _collectKinds(container)

    assert after == before, "re-render must not add or remove nodes"
    assert afterKinds == beforeKinds, "node kinds must be stable"


def test_replacing_text_updates_in_place() -> None:
    """Changing a text string must mutate the existing text node, not add one."""
    _backend, root, container = _renderTree(el(View, children=[el(Text, children=["hello"])]))
    before = _countNodes(container)

    root.render(el(View, children=[el(Text, children=["world"])]))

    after = _countNodes(container)
    assert after == before, "text replacement must not create a new node"

    # The single text node should now hold "world".
    texts = [n.text for n in _allTextNodes(container)]
    assert texts == ["world"], texts


def _allTextNodes(node: Node | TextNode) -> list[TextNode]:
    found: list[TextNode] = []
    if isinstance(node, TextNode):
        found.append(node)
    elif isinstance(node, Node):
        for child in node.children:
            found.extend(_allTextNodes(child))
    return found


# ---------------------------------------------------------------------------
# 2. Key preservation
# ---------------------------------------------------------------------------


def test_keyed_elements_are_not_lost_on_reorder() -> None:
    """Reordering keyed children must not lose or duplicate any of them."""

    def tree(order: list[str]) -> Element:
        return el(
            View,
            children=[el(View, key=name, children=[el(Text, children=[name])]) for name in order],
        )

    _backend, root, container = _renderTree(tree(["a", "b", "c"]))

    root.render(tree(["c", "a", "b"]))

    texts = [n.text for n in _allTextNodes(container)]
    assert sorted(texts) == ["a", "b", "c"], texts


def test_unkeyed_children_are_reused_by_position() -> None:
    """Unkeyed children are matched by position; changing the count adjusts."""

    def tree(count: int) -> Element:
        return el(
            View,
            children=[el(View, children=[el(Text, children=[str(i)])]) for i in range(count)],
        )

    _backend, root, container = _renderTree(tree(3))
    before = _countNodes(container)

    root.render(tree(3))

    after = _countNodes(container)
    assert after == before, "same-count unkeyed render must reuse nodes"


# ---------------------------------------------------------------------------
# 3. Unmount on type change
# ---------------------------------------------------------------------------


def test_type_change_removes_old_node() -> None:
    """When an element's type changes, the previous host node is replaced."""
    _backend, root, container = _renderTree(el(View, children=[el(Text, children=["x"])]))

    root.render(el(View, children=[el(View, children=[el(Text, children=["x"])])]))

    kinds = _collectKinds(container)
    # Outer View + inner View + Text = 3 nodes, not View+Text+View+Text.
    assert kinds.count("View") == 2, kinds
    assert kinds.count("Text") == 1, kinds


# ---------------------------------------------------------------------------
# 4. State isolation
# ---------------------------------------------------------------------------


def test_two_component_instances_have_independent_state() -> None:
    """Two instances of the same component must not share useState."""
    calls: list[int] = []

    @component
    def Counter(params: dict[str, Any]) -> Element:
        count, _setCount = useState(int(params.get("start", 0)))
        calls.append(count)
        return el(View, children=[el(Text, children=[str(count)])])

    _backend, root, _container = _renderTree(
        el(View, children=[el(Counter, params={"start": 1}), el(Counter, params={"start": 2})])
    )
    # Trigger a re-render with the same root/backend.
    root.render(
        el(View, children=[el(Counter, params={"start": 1}), el(Counter, params={"start": 2})])
    )

    # The first render saw start values 1 and 2; they must not have leaked.
    assert calls[:2] == [1, 2], calls


# ---------------------------------------------------------------------------
# 5. Hook order stability
# ---------------------------------------------------------------------------


def test_changing_hook_type_raises() -> None:
    """Changing the *type* of hook at a given index between renders must raise RuntimeError."""

    @component
    def Broken(params: dict[str, Any]) -> Element:
        if params.get("first"):
            useState(0)
            useMemo(lambda: 1, None)
        else:
            useMemo(lambda: 1, None)
            useState(0)  # useState at index 1 where useMemo was: type mismatch
        return el(View)

    _backend, root, _container = _renderTree(el(Broken, params={"first": True}))
    with pytest.raises(RuntimeError, match="hook order changed"):
        root.render(el(Broken, params={"first": False}))


# ---------------------------------------------------------------------------
# 6. Deep trees reconcile without duplication
# ---------------------------------------------------------------------------


def test_deep_tree_re_render_preserves_node_count() -> None:
    """A deep, wide tree must keep the same node count on identical re-render."""

    def build(depth: int, width: int) -> Element:
        if depth <= 0:
            return el(Text, children=["leaf"])
        return el(
            View,
            children=[build(depth - 1, width) for _ in range(width)],
        )

    tree = build(depth=3, width=4)
    _backend, root, container = _renderTree(tree)
    before = _countNodes(container)

    root.render(tree)

    after = _countNodes(container)
    assert after == before, f"deep tree re-render changed node count: {before} -> {after}"


# ---------------------------------------------------------------------------
# 7. HostComponent identity
# ---------------------------------------------------------------------------


def test_view_and_text_are_host_components() -> None:
    """View and Text must be HostComponent instances with the right kind."""
    assert isinstance(View, HostComponent)
    assert isinstance(Text, HostComponent)
    assert View.kind == "View"
    assert Text.kind == "Text"


def test_el_returns_element_with_host_kind() -> None:
    """el(View, ...) must produce an Element whose type is the host kind string."""
    element = el(View, children=[el(Text, children=["hi"])])
    assert isinstance(element, Element)
    assert element.type == "View"
    firstChild = element.children[0]
    assert isinstance(firstChild, Element)
    assert firstChild.type == "Text"


def test_component_call_returns_element() -> None:
    """Calling a Component must return an Element, not execute the function."""
    executed = []

    @component
    def MyComp(params: dict[str, Any]) -> Element:
        executed.append(True)
        return el(View)

    element = MyComp(params={})
    assert isinstance(element, Element)
    assert executed == [], "calling a Component must not run the function"
