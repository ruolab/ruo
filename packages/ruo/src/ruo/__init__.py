"""Ruo: a declarative, cross-platform UI framework for Python."""

from ruo.element import Component, Element, HostComponent, component, normalizeChildren
from ruo.host import HostConfig
from ruo.runtime import Root, useEffect, useState
from ruo.style import DEFAULT_THEME, Style, StyleSheet, Theme, defineStyles, mergeStyles

View = HostComponent("View")
Text = HostComponent("Text")
TextInput = HostComponent("TextInput")
Image = HostComponent("Image")
Button = HostComponent("Button")

__all__ = [
    "DEFAULT_THEME",
    "Button",
    "Component",
    "Element",
    "HostComponent",
    "HostConfig",
    "Image",
    "Root",
    "Style",
    "StyleSheet",
    "Text",
    "TextInput",
    "Theme",
    "View",
    "component",
    "defineStyles",
    "mergeStyles",
    "normalizeChildren",
    "useEffect",
    "useState",
]
