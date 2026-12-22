"""Element tree primitives.

This module defines the fundamental declarative building blocks of Ruo:

* :class:`Element` — an immutable description of a host component or a
  component function (the result of ``<View .../>`` or ``el(View, ...)``).
* :class:`Component` — a user component wrapped so the reconciler, not the
  caller, executes it (this is what makes hooks work).
* :class:`HostComponent` — a primitive provided by a backend (``View``,
  ``Text``, ...), identified by a string ``kind``.

Elements are never rendered directly: the reconciler in :mod:`ruo.runtime`
turns an element tree into mounted host instances, diffs it on every update
and reuses instances wherever the type and key are unchanged.
"""

from __future__ import annotations

import functools
from collections.abc import Callable, Iterable, Mapping
from dataclasses import dataclass, field
from typing import Any

__all__ = ["Component", "Element", "HostComponent", "component", "el", "normalizeChildren"]

Props = Mapping[str, Any]


@dataclass(frozen=True, eq=False)
class Element:
    """An immutable declaration of a host component or a component function.

    ``type`` is either a string host-kind (e.g. ``"View"``) for primitives,
    or a :class:`Component` / callable for user components. ``props`` are the
    attributes passed to the component. ``children`` is the flattened tuple of
    child elements and text strings. ``key``, when set, is used by the
    reconciler to preserve instance identity across re-renders (it is read
    automatically from ``props["key"]``).

    Elements are value objects: they describe *what* to render, never *how*.
    The reconciler owns the mutable tree of mounted instances.
    """

    type: str | Component
    props: Props
    children: tuple[Element | str, ...]
    key: str | int | None = field(init=False, default=None)

    def __post_init__(self) -> None:
        value = self.props.get("key")
        if isinstance(value, (str, int)):
            object.__setattr__(self, "key", value)


class Component:
    """A callable component whose body is executed by the reconciler.

    Wrap a component function with :func:`component` (or simply pass any
    callable as ``element.type``). Calling a ``Component`` does **not** run
    the function: it returns an :class:`Element`. The reconciler later calls
    the wrapped function inside a component instance so that hooks
    (:func:`useState`, :func:`useEffect`, …) can read and write per-instance
    state.

    ``id`` is a stable identity string ``module.qualname`` that survives
    module reloads, used by hot-reload to detect edited components.
    """

    def __init__(self, fn: Callable[..., Any]) -> None:
        self.fn = fn
        functools.update_wrapper(self, fn)

    @property
    def id(self) -> str:
        """Stable identity across module reloads (module and qualified name)."""
        return f"{self.fn.__module__}.{self.fn.__qualname__}"

    def __call__(self, **props: Any) -> Element:
        children = normalizeChildren(props.pop("children", ()))
        return Element(self, props, children)


class HostComponent:
    """A primitive component provided by a backend (``View``, ``Text``, …).

    ``kind`` is the string name the host backend uses to create the native
    node. Calling a ``HostComponent`` returns an :class:`Element` whose
    ``type`` is that kind string.
    """

    def __init__(self, kind: str) -> None:
        self.kind = kind

    def __call__(self, **props: Any) -> Element:
        children = normalizeChildren(props.pop("children", ()))
        return Element(self.kind, props, children)


def component(fn: Callable[..., Any]) -> Component:
    """Wrap *fn* as a :class:`Component`.

    Stateless components do not need this: any callable is accepted as
    ``element.type``. Use :func:`component` only when the function calls
    hooks, since hooks require a :class:`Component` instance to anchor state.
    """
    return Component(fn)


def el(componentType: Any, **props: Any) -> Element:
    """Build an :class:`Element` without calling *componentType*.

    This is the low-level equivalent of JSX: ``el(View, children=[...])``.
    A :class:`HostComponent` becomes its ``kind`` string; anything else is
    kept as the element ``type`` and is invoked later by the reconciler,
    which is what makes hooks work.
    """
    children = normalizeChildren(props.pop("children", ()))
    if isinstance(componentType, HostComponent):
        return Element(componentType.kind, props, children)
    return Element(componentType, props, children)


def normalizeChildren(value: Any) -> tuple[Element | str, ...]:
    """Flatten *value* into a tuple of child elements and text strings.

    Behaves like JSX children: ``None`` and booleans are dropped, strings and
    elements pass through, numbers are stringified, and nested iterables are
    flattened recursively. Anything else raises :exc:`TypeError`.
    """
    if value is None or isinstance(value, bool):
        return ()
    if isinstance(value, (str, Element)):
        return (value,)
    result: list[Element | str] = []

    def walk(item: Any) -> None:
        if item is None or isinstance(item, bool):
            return
        if isinstance(item, (int, float)):
            result.append(str(item))
        elif isinstance(item, (str, Element)):
            result.append(item)
        elif isinstance(item, Iterable):
            for sub in item:
                walk(sub)
        else:
            raise TypeError(f"invalid child: {item!r}")

    walk(value)
    return tuple(result)
