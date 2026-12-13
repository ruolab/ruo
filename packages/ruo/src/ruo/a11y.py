"""Semantics of the rendered tree, for assistive technologies.

Every host node can describe what it is (role), what it says (label, value)
and its state (disabled, checked, expanded...). The web backend maps this to
ARIA attributes, and the GTK backend exposes it to ATK.

Explicit props win over the defaults a component kind implies:

    Button(children=["Delete"], accessibilityLabel="Delete the file")
    Text(children=["Title"], role="heading")
"""

from __future__ import annotations

from collections.abc import Mapping
from dataclasses import dataclass
from typing import Any

__all__ = ["Semantics", "semanticsOf", "webAria"]

_DEFAULT_ROLES: dict[str, str] = {
    "Button": "button",
    "Image": "img",
    "Input": "textbox",
    "Link": "link",
    "Text": "text",
    "TextInput": "textbox",
    "Video": "video",
    "Audio": "audio",
}

_INPUT_ROLES: dict[str, str] = {
    "search": "searchbox",
    "password": "textbox",
    "multiline": "textbox",
    "textarea": "textbox",
    "email": "textbox",
    "number": "spinbutton",
    "tel": "textbox",
    "url": "textbox",
}


@dataclass(frozen=True)
class Semantics:
    """What a node means to a screen reader."""

    role: str
    label: str | None = None
    value: str | None = None
    disabled: bool = False
    checked: bool | None = None
    selected: bool | None = None
    expanded: bool | None = None
    hidden: bool = False


def _textContent(children: Any) -> str:
    """The raw text of an element's children, without importing the runtime."""
    parts: list[str] = []
    for child in children or ():
        if isinstance(child, str):
            parts.append(child)
            continue
        # Text host nodes carry their text, elements carry children.
        text = getattr(child, "text", None)
        if isinstance(text, str) and text:
            parts.append(text)
        parts.append(_textContent(getattr(child, "children", ())))
    return "".join(parts).strip()


def semanticsOf(kind: str, props: Mapping[str, Any], children: Any = ()) -> Semantics | None:
    """The semantics of a host node, or ``None`` when it is not exposed.

    A node is exposed when it has an explicit role or label, or a kind with a
    default role and something to say (text, a value, an image).
    """
    explicitRole = props.get("role") or props.get("ariaRole")
    label = (
        props.get("accessibilityLabel")
        or props.get("aria-label")
        or props.get("ariaLabel")
        or props.get("alt")
    )
    inputType = str(props.get("type") or "text").lower()
    role = str(explicitRole) if isinstance(explicitRole, str) else _DEFAULT_ROLES.get(kind)
    if role == "textbox" and kind in ("Input", "TextInput"):
        role = _INPUT_ROLES.get(inputType, role)

    text = _textContent(children)
    value = props.get("value")
    if label is None and kind in ("Text", "Button", "Link"):
        label = text or None
    if value is None and kind in ("Input", "TextInput"):
        value = str(props.get("value") or props.get("placeholder") or "")
    if label is None and role == "img":
        label = str(props.get("src") or "") or None

    visible = not (
        props.get("hidden")
        or props.get("aria-hidden")
        or props.get("ariaHidden")
        or props.get("display") == "none"
    )
    if role is None or (label is None and value is None and not explicitRole):
        return None
    return Semantics(
        role=role,
        label=label,
        value=str(value) if value is not None else None,
        disabled=bool(props.get("disabled") or props.get("aria-disabled")),
        checked=(
            bool(props["checked"]) if "checked" in props and props["checked"] is not None else None
        ),
        selected=(bool(props["selected"]) if props.get("selected") is not None else None),
        expanded=(bool(props["expanded"]) if props.get("expanded") is not None else None),
        hidden=not visible,
    )


def webAria(semantics: Semantics) -> dict[str, str]:
    """ARIA attributes for the browser (role, label, value, state)."""
    attributes: dict[str, str] = {"role": semantics.role}
    if semantics.label:
        attributes["aria-label"] = semantics.label
    if semantics.value is not None:
        attributes["aria-valuetext"] = semantics.value
    if semantics.disabled:
        attributes["aria-disabled"] = "true"
    if semantics.checked is not None:
        attributes["aria-checked"] = "true" if semantics.checked else "false"
    if semantics.selected is not None:
        attributes["aria-selected"] = "true" if semantics.selected else "false"
    if semantics.expanded is not None:
        attributes["aria-expanded"] = "true" if semantics.expanded else "false"
    if semantics.hidden:
        attributes["aria-hidden"] = "true"
    return attributes
