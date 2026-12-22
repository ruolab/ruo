# Writing a Ruo plugin

A Ruo plugin is an ordinary Python package that extends the framework. There
are three extension points, from the most portable to the most native:

| Extension point | Works on | Use it for |
|---|---|---|
| Pure components | every backend | UI libraries, widgets built from `View` / `Text` |
| Host widget (`registerHostComponent`) | every backend that opts in | a native widget a backend does not have |
| Backend (`HostConfig` protocol) | one platform | a new renderer (Toga, Skia, Web...) |

## 1. Pure components: the common case

Most plugins only compose the core primitives. They work on every backend
with no registration at all.

```python
# ruo_plugin_stat/stat.py
from ruo import Text, View

def Stat(label: str, value: str):
    return (
        <View style={"gap": 2}>
            <Text style={"fontSize": 12, "color": "#71717B"}>{label}</Text>
            <Text style={"fontSize": 24, "fontWeight": "bold"}>{value}</Text>
        </View>
    )
```

Package it like any Python library:

```toml
# pyproject.toml
[project]
name = "ruo-plugin-stat"
version = "0.1.0"
requires-python = ">=3.12"
dependencies = ["ruo"]

[build-system]
requires = ["uv_build>=0.13,<0.14"]
build-backend = "uv_build"
```

## 2. Host widgets: a native node a backend lacks

`registerHostComponent(name, factory)` teaches every opted-in backend how to
create the node for a new host kind. `View`, `Text` and friends are host
components; a plugin can add `Chart`, `Map` or `Video` the same way.

```python
# ruo_plugin_chart/__init__.py
from ruo import registerHostComponent


def createChart(props):
    # Return whatever the active backend expects for a host node: a
    # HeadlessBackend Node, a web DOM node dict, a Toga widget...
    return props  # the backend adapter decides the concrete node


registerHostComponent("Chart", createChart)
```

The factory receives the resolved props and returns the backend's node. A
backend that does not implement the kind natively calls the factory; a
backend that does implement it keeps its own implementation. Registering the
same name again replaces the factory.

## 3. Backends: a new renderer

A backend implements the `HostConfig` protocol from `ruo.host`:

```python
from ruo.host import HostConfig


class MyBackend(HostConfig):
    def createInstance(self, kind, props): ...
    def updateInstance(self, node, props, previous): ...
    def appendChild(self, parent, child): ...
    def removeChild(self, parent, child): ...
    def createText(self, text): ...
    def updateText(self, node, text): ...
    def setFrame(self, node, frame): ...
    def measureText(self, text, style, maxWidth): ...
```

Mount an app with `Root(backend, container, size=...)` then `root.render(app())`.

## Testing with the conformance kit

Every plugin's test suite should prove it mounts, updates and unmounts. The
`ruo-test` package provides the headless backend and three helpers:

```python
from ruo import Text, View, registerHostComponent
from ruo.element import el
from ruo_test import assertHostWidget, collectText, renderTree


def test_stat_renders() -> None:
    container = renderTree(el(View, children=[el(Text, children=["hello"])]))
    assert collectText(container) == "hello"


def test_chart_host_widget() -> None:
    def chartFactory(props):
        from ruo_test import Node

        return Node("Chart", dict(props))

    registerHostComponent("Chart", chartFactory)
    assertHostWidget("Chart", chartFactory, {"value": 1})
```

`assertHostWidget` checks that the factory produces the node, that a
re-render updates the *same* node (no remount), and that unregistering
restores the registry - even when an assertion fails.

Run your suite with:

```bash
uv add --dev ruo-test
uv run pytest
```

## Publishing

Publish on PyPI like any Python package (`uv build` then upload, or Trusted
Publishing from GitHub Actions). Name the package `ruo-plugin-<name>` (or
`ruo-<name>` for a UI library) so it is discoverable, and declare
`dependencies = ["ruo"]` with the minimum Ruo version you support.

## Rules

- Keep the plugin backend-agnostic unless it is a backend: import `ruo`, never
  `ruo_toga`, `ruo_skia` or `ruo_web` from a component plugin.
- Add a test with the change: a plugin without a mount test is not a plugin.
- Document the minimum Ruo version in `pyproject.toml`.
- Do not monkey-patch Ruo internals: use the three extension points above.
