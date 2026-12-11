"""Ruo: a declarative, cross-platform UI framework for Python."""

from ruo.canvas import Canvas, Scene
from ruo.element import Component, Element, HostComponent, component, normalizeChildren
from ruo.forms import Form, Label
from ruo.host import HostConfig
from ruo.runtime import Root, Signal, createSignal, useEffect, useSignal, useState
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
    "Element",
    "Form",
    "HostComponent",
    "HostConfig",
    "Image",
    "Input",
    "Label",
    "Link",
    "Root",
    "Scene",
    "Signal",
    "Style",
    "StyleSheet",
    "Text",
    "TextInput",
    "Theme",
    "View",
    "component",
    "createSignal",
    "defineStyles",
    "mergeStyles",
    "normalizeChildren",
    "useEffect",
    "useSignal",
    "useState",
]
