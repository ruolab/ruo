"""Provided components: host primitives, media, forms, dialogs, controls, SVG.

This package is a facade during the refactor: implementations still live in
the top-level modules and ``ruo`` itself. It is never imported by
``ruo/__init__.py`` until the migration makes it the source of truth.
"""

from ruo import Button, Image, Input, Text, TextInput, View
from ruo.dialog import Dialog, Sheet
from ruo.forms import Form, FormState, Label
from ruo.media import Audio, Embed, Media, Video

__all__ = [
    "Audio",
    "Button",
    "Dialog",
    "Embed",
    "Form",
    "FormState",
    "Image",
    "Input",
    "Label",
    "Media",
    "Sheet",
    "Text",
    "TextInput",
    "Video",
    "View",
]
