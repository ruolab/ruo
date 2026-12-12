"""Element tree primitives."""

from __future__ import annotations

import functools
from collections.abc import Callable, Iterable, Mapping
from dataclasses import dataclass, field
from typing import Any

__all__ = ["Component", "Element", "HostComponent", "component", "el", "normalizeChildren"]

Props = Mapping[str, Any]


@dataclass(frozen=True, eq=False)
class Element:
    """A declaration of a host component or of a component function."""

    type: str | Component
    props: Props
    children: tuple[Element | str, ...]
    key: str | int | None = field(init=False, default=None)

    def __post_init__(self) -> None:
        value = self.props.get("key")
        if isinstance(value, (str, int)):
            object.__setattr__(self, "key", value)


class Component:
    """A callable component.

    Calling it returns an :class:`Element` without executing the function:
    the reconciler runs it, which is what makes hooks work.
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
    """A primitive component provided by a backend (``View``, ``Text``...)."""

    def __init__(self, kind: str) -> None:
        self.kind = kind

    def __call__(self, **props: Any) -> Element:
        children = normalizeChildren(props.pop("children", ()))
        return Element(self.kind, props, children)


def component(fn: Callable[..., Any]) -> Component:
    """Wrap *fn* as a component.

    Deprecated for stateless components: any callable is accepted as a
    component. Keep it for components that use hooks, which still need a
    ``Component`` instance.
    """
    return Component(fn)


def el(componentType: Any, **props: Any) -> Element:
    """Build an element without calling *componentType*.

    This is what the JSX transform emits for ``<Tag .../>``: a host component
    instance becomes its kind, any other value is kept as the element type and
    is called later by the reconciler (which is what makes hooks work).
    """
    children = normalizeChildren(props.pop("children", ()))
    if isinstance(componentType, HostComponent):
        return Element(componentType.kind, props, children)
    return Element(componentType, props, children)


def normalizeChildren(value: Any) -> tuple[Element | str, ...]:
    """Flatten children, dropping ``None`` and booleans like JSX does."""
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
