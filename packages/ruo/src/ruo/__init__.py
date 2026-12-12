"""Ruo: a declarative, cross-platform UI framework for Python."""

from ruo.canvas import Canvas, Scene
from ruo.element import Component, Element, HostComponent, component, normalizeChildren
from ruo.forms import Form, Label
from ruo.host import HostConfig
from ruo.motion import m, motion, motionComponent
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
Link = HostComponent("Link")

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
    "Link",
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
