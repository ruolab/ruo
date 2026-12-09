"""Ruo: a declarative, cross-platform UI framework for Python."""

from ruo.element import Component, Element, HostComponent, component, normalizeChildren
from ruo.host import HostConfig
from ruo.runtime import Root, useEffect, useState

View = HostComponent("View")
Text = HostComponent("Text")
TextInput = HostComponent("TextInput")
Image = HostComponent("Image")

__all__ = [
    "Component",
    "Element",
    "HostComponent",
    "HostConfig",
    "Image",
    "Root",
    "Text",
    "TextInput",
    "View",
    "component",
    "normalizeChildren",
    "useEffect",
    "useState",
]
