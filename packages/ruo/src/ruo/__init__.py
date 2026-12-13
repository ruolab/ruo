"""Ruo: a declarative, cross-platform UI framework for Python."""

import importlib
from typing import TYPE_CHECKING, Any

from ruo.canvas import Canvas, Scene
from ruo.element import Component, Element, HostComponent, component, normalizeChildren
from ruo.forms import Form, Label
from ruo.host import HostConfig, registerHostComponent
from ruo.motion import (
    AnimationControls,
    LazyMotion,
    MotionConfig,
    MotionValue,
    m,
    motion,
    motionComponent,
)
from ruo.runtime import (
    AnimatePresence,
    Context,
    ErrorBoundary,
    LayoutGroup,
    Ref,
    Reorder,
    Root,
    ScrollValues,
    Signal,
    Store,
    Suspense,
    SuspenseList,
    createContext,
    createSignal,
    createStore,
    shallowEqual,
    useAnimation,
    useCallback,
    useContext,
    useEffect,
    useMemo,
    useMotionValue,
    useReducedMotion,
    useRef,
    useScroll,
    useSignal,
    useSpring,
    useState,
    useStore,
    useTransform,
)
from ruo.style import DEFAULT_THEME, Style, StyleSheet, Theme, defineStyles, mergeStyles

View = HostComponent("View")
Text = HostComponent("Text")
Input = HostComponent("Input")
Image = HostComponent("Image")
Button = HostComponent("Button")

__all__ = [
    "DEFAULT_THEME",
    "AnimatePresence",
    "AnimationControls",
    "Button",
    "Canvas",
    "Component",
    "Context",
    "Element",
    "ErrorBoundary",
    "Form",
    "HostComponent",
    "HostConfig",
    "registerHostComponent",
    "Image",
    "Input",
    "Label",
    "LayoutGroup",
    "LazyMotion",
    "MotionConfig",
    "MotionValue",
    "Ref",
    "Reorder",
    "Root",
    "Scene",
    "ScrollValues",
    "Signal",
    "Store",
    "Style",
    "StyleSheet",
    "Suspense",
    "SuspenseList",
    "Text",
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
    "useAnimation",
    "useCallback",
    "useContext",
    "useEffect",
    "useMemo",
    "useMotionValue",
    "useReducedMotion",
    "useRef",
    "useScroll",
    "useSignal",
    "useSpring",
    "useState",
    "useStore",
    "useTransform",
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
_exportOptional("ruo.link", "useRouter")
_exportOptional("ruo_skia.gsk", "run")

if TYPE_CHECKING:
    from ruo.link import Link as Link
    from ruo.link import useRouter as useRouter

    run: Any
