# Ruo API reference

This document is the production-grade reference for Ruo's public API. Every
entry shows the signature, the semantics, and a minimal example. It is
generated from the docstrings in the source; keep it in sync when the API
changes.

## Element tree (`ruo.element`, `ruo`)

### `Element`

```python
@dataclass(frozen=True, eq=False)
class Element:
    type: str | Component
    props: Mapping[str, Any]
    children: tuple[Element | str, ...]
    key: str | int | None = None
```

An immutable declaration of a host component or a component function. It is
the result of JSX (`<View .../>`) or of `el(View, ...)`.

- **`type`** — a string host-kind (`"View"`, `"Text"`, …) for primitives, or a
  `Component` / callable for user components.
- **`props`** — the attributes passed to the component.
- **`children`** — the flattened tuple of child elements and text strings.
- **`key`** — optional stable identity used by the reconciler to preserve
  instance identity across re-renders. Read automatically from
  `props["key"]`.

### `Component`

```python
class Component:
    def __init__(self, fn: Callable[..., Any]) -> None: ...
    @property
    def id(self) -> str: ...
    def __call__(self, **props: Any) -> Element: ...
```

A callable component whose body is executed by the reconciler, not by the
caller. Calling a `Component` returns an `Element`; the reconciler later
invokes the wrapped function inside a component instance so that hooks
(`useState`, `useEffect`, …) can read and write per-instance state.

- **`id`** — stable identity string `module.qualname` that survives module
  reloads, used by hot-reload to detect edited components.

### `HostComponent`

```python
class HostComponent:
    def __init__(self, kind: str) -> None: ...
    def __call__(self, **props: Any) -> Element: ...
```

A primitive component provided by a backend (`View`, `Text`, …). `kind` is the
string name the host backend uses to create the native node.

### `component(fn) -> Component`

Wrap `fn` as a `Component`. Stateless components do not need this: any
callable is accepted as `element.type`. Use `component` only when the
function calls hooks, since hooks require a `Component` instance to anchor
state.

### `el(componentType, **props) -> Element`

Build an `Element` without calling `componentType`. The low-level equivalent
of JSX: `el(View, children=[...])`. A `HostComponent` becomes its `kind`
string; anything else is kept as the element `type` and is invoked later by
the reconciler.

### `normalizeChildren(value) -> tuple[Element | str, ...]`

Flatten `value` into a tuple of child elements and text strings, like JSX
children: `None` and booleans are dropped, strings and elements pass through,
numbers are stringified, nested iterables are flattened recursively. Anything
else raises `TypeError`.

---

## Runtime / reconciler (`ruo.runtime`, `ruo`)

### `Root`

```python
class Root:
    def __init__(
        self, host, container, *, theme=..., styles=None, size=None, environment=None
    ) -> None: ...
    def render(self, element: Element | str) -> None: ...
    def setSize(self, size: Size) -> None: ...
    def setEnvironment(self, environment: Environment) -> None: ...
    def startViewTransition(self, update, duration=None) -> bool: ...
    def after(self, delay, callback) -> None: ...
    def subscribeScroll(self, listener) -> Callable[[], None]: ...
```

Owns the mounted tree and drives re-renders.

- **`render(element)`** — mount or update the root element. Replacing the root
  element with a different type or key triggers a view transition when
  `@view-transition { navigation: auto }` is configured.
- **`setSize(size)`** — update the viewport size and re-layout.
- **`setEnvironment(environment)`** — update the media/platform environment
  and re-layout.
- **`startViewTransition(update, duration)`** — run `update` and crossfade
  from the previous frame to the new one. Returns whether a transition was
  started.

### `useState(initial) -> tuple[Any, Callable[[Any], None]]`

Return the current state and a setter that re-renders the tree. The setter
accepts either a new value or an updater function `(prev) -> next`.

### `useSignal(initial) -> Signal[T]`

Return a component-scoped signal, kept across renders. A signal is a mutable
box (`.get()` / `.set(value)`) whose value survives re-renders and can be
shared between components.

### `useEffect(effect, deps=None) -> None`

Run `effect` after commit; re-run it when `deps` change. When `deps` is
`None`, the effect runs after every commit. The effect may return a cleanup
function.

### `useMemo[T](factory, deps=None) -> T`

Compute `factory` once and cache it until `deps` change.

### `useCallback[T](callback, deps=None) -> T`

Return `callback` itself, kept stable until `deps` change.

### `useRef[T](initial) -> Ref[T]`

Return a mutable box whose identity survives renders. `Ref.current` holds the
value.

### `useStore(store, selector=None, equality=None) -> S`

Read a slice of a `Store` and re-render only when that slice changes.

### `useContext[T](context) -> T`

Return the nearest provider value, or the context default.

### `useMotionValue[T](initial) -> MotionValue[T]`

Return a persistent motion value for animations.

### `useTransform[T, S](value, transformer) -> MotionValue[S]`

Derive a motion value from one or several motion values.

### `useSpring(value, config=None) -> MotionValue[Any]`

Follow `value` with a sampled spring, re-rendering the component.

### `useScroll() -> ScrollValues`

Document scroll offsets and progress, kept up to date by the backend.

### `useAnimation() -> AnimationControls`

Return controls whose `.start()` re-renders the component.

### `useReducedMotion() -> bool`

Return whether reduced motion is preferred for this root.

---

## State containers

### `Signal[T]`

```python
class Signal[T]:
    def __init__(self, value: T) -> None: ...
    def get(self) -> T: ...
    def set(self, value: T) -> None: ...
    def subscribe(self, listener: Callable[[T], None]) -> Callable[[], None]: ...
```

A mutable value with change notifications. `get()` reads, `set(value)` writes
and notifies listeners.

### `createSignal(value) -> Signal[T]`

Create a signal with `value`.

### `Store[T]`

```python
class Store[T]:
    def __init__(self, state: T) -> None: ...
    def get(self) -> T: ...
    def set(self, state: T) -> None: ...
    def update(self, updater: Callable[[T], T]) -> None: ...
    def patch(self, **fields: Any) -> None: ...
    def subscribe(self, listener: Callable[[T, T], None]) -> Callable[[], None]: ...
```

A Zustand-like state container. Components subscribe through `useStore`; only
those whose selected slice changed are re-rendered. Assigning a state equal
(`==`) to the current one is ignored — pass a new object instead of mutating
in place.

### `createStore(state) -> Store[T]`

Create a store with `state`.

### `shallowEqual(first, second) -> bool`

Return whether `first` and `second` are shallowly equal (used as the default
equality for `useStore` selectors).

---

## Context

### `createContext[T](default) -> Context[T]`

Create a context with `default` used outside any provider.

```python
ctx = createContext("light")
# In a tree:
ctx.provider(value="dark", children=[MyComponent()])
# Inside MyComponent:
value = useContext(ctx)  # "dark"
```

### `Context[T]`

```python
class Context[T]:
    def __init__(self, default: T) -> None: ...
    @property
    def provider(self) -> _ContextProvider: ...
```

A value provided to a subtree. Wrap children in `context.provider(value=...,
children=[...])` and read the nearest value with `useContext`.

---

## Layout (`ruo.layout`)

### `Size`

```python
@dataclass(frozen=True)
class Size:
    width: float
    height: float
```

An immutable viewport/content size.

### `Box`

```python
@dataclass
class Box:
    style: Style
    children: tuple[Box, ...]
    frame: Frame | None = None
```

A layout box produced by the CSS-style layout engine.

### `Frame`

```python
@dataclass(frozen=True)
class Frame:
    x: float
    y: float
    width: float
    height: float
```

The resolved geometry of a mounted node.

### `layout(root, size, measure) -> None`

Run the layout algorithm on `root` within `size`, using `measure(text, style,
maxWidth)` to estimate text dimensions.

---

## Styling (`ruo.style`)

### `Style`

```python
@dataclass(frozen=True)
class Style: ...
```

A typed, immutable collection of CSS-like style properties (camelCase,
e.g. `display`, `flexDirection`, `color`, `fontSize`). Built with keyword
arguments: `Style(display="flex", color="red")`.

### `StyleSheet`

A collection of named styles resolved against a theme.

### `Theme`

Design tokens (colors, spacing, radii, fonts) shared by an app.

### `mergeStyles(*styles) -> StyleSheet`

Merge several style sheets into one.

### `replaceStyle(sheet, name, style) -> StyleSheet`

Return a copy of `sheet` with `name` replaced by `style`.

---

## Host components (`ruo`)

| Component | Kind | Purpose |
|---|---|---|
| `View` | `"View"` | Container, flex/grid/block layout |
| `Text` | `"Text"` | Text block; text children must live inside `Text`/`Button`/`Link` |
| `TextInput` | `"TextInput"` | Editable text field |
| `Image` | `"Image"` | Image asset |

All three are `HostComponent` singletons created at import time:

```python
View = HostComponent("View")
Text = HostComponent("Text")
```

---

## JSX

Ruo files use JSX syntax through the `ruo-lang` import hook. `<Tag
prop={value}>` compiles to `el(Tag, prop=value)`. Children inside a tag become
the `children` prop. Expressions in `{}` are evaluated as Python.
