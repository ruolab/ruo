"""Ruo: a declarative, cross-platform UI framework for Python."""

import importlib
from typing import TYPE_CHECKING, Any

from ruo.canvas import Canvas, Scene
from ruo.element import Component, Element, HostComponent, component, normalizeChildren
from ruo.forms import Form, Label
from ruo.host import HostConfig
from ruo.motion import MotionConfig, m, motion, motionComponent
from ruo.runtime import (
    Context,
    ErrorBoundary,
    Ref,
    Root,
    Signal,
    Store,
    Suspense,
    SuspenseList,
    createContext,
    createSignal,
    createStore,
    shallowEqual,
    useCallback,
    useContext,
    useEffect,
    useMemo,
    useReducedMotion,
    useRef,
    useSignal,
    useState,
    useStore,
)
from ruo.style import DEFAULT_THEME, Style, StyleSheet, Theme, defineStyles, mergeStyles

View = HostComponent("View")
Text = HostComponent("Text")
TextInput = HostComponent("TextInput")
Input = TextInput
Image = HostComponent("Image")
Button = HostComponent("Button")

__all__ = [
    "DEFAULT_THEME",
    "Button",
    "Canvas",
    "Component",
    "Context",
    "Element",
    "ErrorBoundary",
    "Form",
    "HostComponent",
    "HostConfig",
    "Image",
    "Input",
    "Label",
    "MotionConfig",
    "Ref",
    "Root",
    "Scene",
    "Signal",
    "Store",
    "Style",
    "StyleSheet",
    "Suspense",
    "SuspenseList",
    "Text",
    "TextInput",
    "Theme",
    "View",
    "component",
    "createContext",
    "createSignal",
    "createStore",
    "defineStyles",
    "m",
    "mergeStyles",
    "motion",
    "motionComponent",
    "normalizeChildren",
    "shallowEqual",
    "useCallback",
    "useContext",
    "useEffect",
    "useMemo",
    "useReducedMotion",
    "useRef",
    "useSignal",
    "useState",
    "useStore",
]


def _exportOptional(module: str, name: str) -> Any:
    """Re-export *name* from *module* when available, and record it in __all__."""
    try:
        value = getattr(importlib.import_module(module), name)
    except (ImportError, AttributeError):
        return None
    globals()[name] = value
    __all__.append(name)
    return value


_exportOptional("ruo.link", "Link")
_exportOptional("ruo_skia.gsk", "run")

if TYPE_CHECKING:
    from ruo.link import Link as Link

    run: Any
