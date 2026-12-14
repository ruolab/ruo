"""Runtime core: element tree, instances, reconciler and root scheduling.

This package is a facade during the refactor: implementations still live in
``ruo.element`` and ``ruo.runtime``. Modules are split by intent as code moves.
"""

from ruo.element import Component, Element, HostComponent, component, el, normalizeChildren
from ruo.runtime import (
    ComponentInstance,
    Context,
    ErrorBoundary,
    HostInstance,
    Ref,
    Root,
    Signal,
    Store,
    Suspense,
    SuspenseList,
    TextInstance,
    createContext,
    createSignal,
    createStore,
    shallowEqual,
)

__all__ = [
    "Component",
    "ComponentInstance",
    "Context",
    "Element",
    "ErrorBoundary",
    "HostComponent",
    "HostInstance",
    "Ref",
    "Root",
    "Signal",
    "Store",
    "Suspense",
    "SuspenseList",
    "TextInstance",
    "component",
    "createContext",
    "createSignal",
    "createStore",
    "el",
    "normalizeChildren",
    "shallowEqual",
]
