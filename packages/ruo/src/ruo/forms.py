"""Form state, field wiring and submission."""

from __future__ import annotations

import dataclasses
import json
from collections.abc import Callable, Mapping
from dataclasses import dataclass, field
from typing import Any

from ruo.element import Element, component, normalizeChildren
from ruo.runtime import useState

__all__ = ["Form", "FormState", "Label"]


@dataclass(frozen=True)
class FormState:
    """What a Form render prop receives."""

    pending: bool = False
    error: str | None = None
    result: Any = None
    data: Mapping[str, str] = field(default_factory=dict)


def _wire(
    element: Element,
    values: Mapping[str, str],
    setValues: Callable[[Mapping[str, str]], None],
    submit: Callable[[], None],
) -> Element:
    """Attach value/change/submit handlers to the fields of a subtree."""
    props = dict(element.props)
    name = props.get("name")
    if element.type == "TextInput" and isinstance(name, str):
        props["value"] = values.get(name, "")
        props["onChange"] = lambda value, name=name: setValues({**values, name: value})
        props["onSubmit"] = submit
    if str(props.get("type", "")).lower() == "submit":
        props["onPress"] = submit
    children = tuple(
        _wire(child, values, setValues, submit) if isinstance(child, Element) else child
        for child in element.children
    )
    return dataclasses.replace(element, props=props, children=children)


def _requestTarget(action: str, method: str, data: Mapping[str, str]) -> tuple[str, bytes | None]:
    """(url, body) for a form submitted to a URL."""
    import urllib.parse

    method = method.upper()
    encoded = urllib.parse.urlencode(dict(data))
    if method in ("GET", "HEAD"):
        separator = "&" if urllib.parse.urlparse(action).query else "?"
        return (f"{action}{separator}{encoded}" if encoded else action), None
    return action, encoded.encode()


def _request(action: str, method: str, data: Mapping[str, str]) -> Any:
    import urllib.request

    url, body = _requestTarget(action, method, data)
    request = urllib.request.Request(url, data=body, method=method.upper())
    if body is not None:
        request.add_header("Content-Type", "application/x-www-form-urlencoded")
    with urllib.request.urlopen(request, timeout=15) as response:  # user-provided action
        payload = response.read().decode("utf-8", "replace")
    try:
        return json.loads(payload)
    except ValueError:
        return payload


@component
def Form(
    action: Callable[[Mapping[str, str]], Any] | str | None = None,
    method: str = "POST",
    children: Any = (),
    render: Callable[[FormState], Any] | None = None,
    onSubmit: Callable[[Mapping[str, str]], None] | None = None,
    className: str | None = None,
    style: Any = None,
    **props: Any,
) -> Element:
    """Collect named fields and submit them to *action*.

    ``action`` is a callable receiving the form data or a URL. The rendered
    children can be static, or a ``render`` function receiving the current
    :class:`FormState` (pending, error, result, data).
    """
    values, setValues = useState({})
    pending, setPending = useState(False)
    error, setError = useState(None)
    result, setResult = useState(None)

    def submit() -> None:
        data = dict(values)
        setPending(True)
        setError(None)
        try:
            if callable(action):
                outcome = action(data)
            elif isinstance(action, str) and action:
                outcome = _request(action, method, data)
            else:
                outcome = None
            if onSubmit is not None:
                onSubmit(data)
            setResult(outcome)
        except Exception as exc:  # surfaced to children instead of crashing
            setError(str(exc))
        finally:
            setPending(False)

    status = FormState(pending, error, result, dict(values))
    content = render(status) if render is not None else children
    wired = tuple(
        _wire(child, values, setValues, submit) if isinstance(child, Element) else child
        for child in normalizeChildren(content)
    )
    renderedProps = {**props, "_submit": submit}
    if className is not None:
        renderedProps["className"] = className
    if style is not None:
        renderedProps["style"] = style
    return Element("View", renderedProps, wired)


def _labelChildren(children: Any) -> Any:
    if children is None or isinstance(children, bool):
        return []
    if isinstance(children, str):
        from ruo import Text

        return Text(children=children)
    if isinstance(children, (int, float)):
        from ruo import Text

        return Text(children=str(children))
    if isinstance(children, (list, tuple)):
        return [_labelChildren(child) for child in children]
    return children


@component
def Label(
    children: Any,
    className: str | None = None,
    style: Any = None,
    **props: Any,
) -> Element:
    """Label for form fields; raw text children are rendered as `Text`."""
    from ruo import View

    return View(
        children=_labelChildren(children),
        className=className or "",
        style=style,
        **props,
    )
