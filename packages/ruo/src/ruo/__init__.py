"""Ruo: a declarative, cross-platform UI framework for Python."""

import importlib
from typing import TYPE_CHECKING, Any

from ruo.accordion import Accordion
from ruo.canvas import Canvas, Scene
from ruo.disclosure import Disclosure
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
from ruo.pickers import DateField, DatePicker, TimeField, TimePicker
from ruo.popover import Menu, Popover, Tooltip
from ruo.portal import Portal, TopLayer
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
from ruo.select import Combobox, Select
from ruo.style import DEFAULT_THEME, Style, StyleSheet, Theme, defineStyles, mergeStyles
from ruo.tabs import Tabs

View = HostComponent("View")
Text = HostComponent("Text")
Input = HostComponent("Input")
Image = HostComponent("Image")
Button = HostComponent("Button")

__all__ = [
    "DEFAULT_THEME",
    "Accordion",
    "AnimatePresence",
    "AnimationControls",
    "Button",
    "Canvas",
    "Combobox",
    "Component",
    "Context",
    "DateField",
    "DatePicker",
    "Disclosure",
    "Element",
    "ErrorBoundary",
    "Form",
    "HostComponent",
    "HostConfig",
    "Image",
    "Input",
    "Label",
    "LayoutGroup",
    "LazyMotion",
    "Menu",
    "MotionConfig",
    "MotionValue",
    "Popover",
    "Portal",
    "Ref",
    "Reorder",
    "Root",
    "Scene",
    "ScrollValues",
    "Select",
    "Signal",
    "Store",
    "Style",
    "StyleSheet",
    "Suspense",
    "SuspenseList",
    "Tabs",
    "Text",
    "Theme",
    "TimeField",
    "TimePicker",
    "Tooltip",
    "TopLayer",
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
    "registerHostComponent",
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
