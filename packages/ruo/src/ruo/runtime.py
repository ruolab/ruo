"""Reconciler, instances, hooks and the root scheduler."""

from __future__ import annotations

import copy
import dataclasses
import functools
import inspect
import operator
import re
import weakref
from collections.abc import Callable, Iterable, Iterator, Mapping, Sequence
from contextlib import AbstractContextManager, contextmanager, suppress
from dataclasses import dataclass, field
from typing import Any, cast

from ruo.css import (
    Environment,
    MatchNode,
    _matchNodeKey,
    combinedStylesheet,
    dynamicPseudoClasses,
    emptyStyle,
    hasContainerQueries,
    pseudoContent,
    resolveStyleAndVariables,
    resolveStyleSheet,
    selectorTraits,
    styleFromMapping,
)
from ruo.element import Component, Element, normalizeChildren
from ruo.events import DispatchResult, Event, Listeners, dispatch, listenersFromProps
from ruo.host import HostConfig
from ruo.layout import (
    Box,
    Frame,
    MeasureText,
    Size,
    _nativeContext,
    layout,
    layoutSubtree,
    nativeInstanceLayout,
)
from ruo.motion import (
    AnimationControls,
    MotionValue,
    expandAnimate,
    springSeries,
)
from ruo.style import (
    DEFAULT_THEME,
    FIT_CONTENT,
    Style,
    StyleSheet,
    Theme,
    mergeStyles,
    replaceStyle,
)

__all__ = [
    "AnimatePresence",
    "Context",
    "LayoutGroup",
    "Ref",
    "Reorder",
    "Root",
    "ScrollValues",
    "Signal",
    "Store",
    "createContext",
    "createSignal",
    "createStore",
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

_MAX_PASSES = 50


# -- hook storage -----------------------------------------------------------


@dataclass
class _StateHook:
    value: Any


@dataclass
class _EffectHook:
    deps: tuple[Any, ...] | None
    effect: Callable[[], Callable[[], None] | None]
    cleanup: Callable[[], None] | None = None


@dataclass
class _SignalHook:
    signal: Signal[Any]


@dataclass
class _MemoHook:
    deps: tuple[Any, ...] | None
    value: Any


class Ref[T]:
    """A mutable value whose identity survives renders."""

    __slots__ = ("current",)

    def __init__(self, current: T) -> None:
        self.current = current


@dataclass
class _RefHook:
    ref: Ref[Any]


# -- context ----------------------------------------------------------------


_contextStack: dict[Context[Any], Any] = {}


class Context[T]:
    """A value provided to a subtree, with a default outside providers.

    Wrap children in ``context.provider(value=..., children=[...])`` and read
    the nearest value with :func:`useContext`.
    """

    def __init__(self, default: T) -> None:
        self.default = default
        self.provider = _ContextProvider(self)

    def __repr__(self) -> str:
        return f"<Context {self.default!r}>"


def _renderProvider(*, children: Any = (), **_props: Any) -> Any:
    return children


class _ContextProvider(Component):
    """Provider component; the reconciler exposes its ``value`` to children."""

    def __init__(self, context: Context[Any]) -> None:
        super().__init__(_renderProvider)
        self.context = context

    @property
    def id(self) -> str:
        return f"{super().id}#{id(self.context)}"


def createContext[T](default: T) -> Context[T]:
    """Create a context with *default* used outside any provider."""
    return Context(default)


def useContext[T](context: Context[T]) -> T:
    """Return the nearest provider value, or the context default."""
    _requireComponent()
    return cast(T, _contextStack.get(context, context.default))


# -- instances --------------------------------------------------------------


@dataclass
class ComponentInstance:
    """State of a mounted component function."""

    component: Any
    props: Mapping[str, Any]
    children: tuple[Element | str, ...]
    root: Root
    hostParent: Any
    hostParentKind: str | None
    key: str | int | None
    hooks: list[_Hook] = field(default_factory=list)
    hookIndex: int = 0
    mounted: list[Instance] = field(default_factory=list)
    contexts: dict[Context[Any], Any] = field(default_factory=dict)
    # Weak: instances are owned top-down through ``mounted``, so the upward
    # link must not create a cycle.
    _parent: weakref.ReferenceType[ComponentInstance] | None = None
    matchNode: MatchNode | None = None
    motionProps: dict[str, Any] = field(default_factory=dict)
    suspensePendingIds: set[int] = field(default_factory=set)
    suspenseBoundaries: list[ComponentInstance] = field(default_factory=list)
    suspenseFallbackMounted: list[Instance] = field(default_factory=list)
    suspenseShowingFallback: bool = False
    suspenseWasPending: bool = False
    suspenseSyncOnly: bool = False
    boundaryError: Exception | None = None
    boundaryPath: tuple[str, ...] = ()
    boundaryResetKeys: tuple[Any, ...] = ()
    alive: bool = True
    generation: int = 0
    # True while rendering edited code after a hot reload: effects re-run.
    refreshing: bool = False

    @property
    def parent(self) -> ComponentInstance | None:
        return self._parent() if self._parent is not None else None

    @parent.setter
    def parent(self, value: ComponentInstance | None) -> None:
        self._parent = weakref.ref(value) if value is not None else None


@dataclass
class HostInstance:
    """State of a mounted host component."""

    kind: str
    node: Any
    props: Mapping[str, Any]
    parent: Any
    key: str | int | None
    mounted: list[Instance] = field(default_factory=list)
    exiting: bool = False
    lastFrame: Frame | None = None
    #: What ``_hostProps`` read last time, to skip it when nothing changed.
    hostInputs: tuple[Any, ...] | None = None


@dataclass
class TextInstance:
    """State of a mounted text node."""

    node: Any
    text: str
    parent: Any


Instance = HostInstance | ComponentInstance | TextInstance


# -- stores -----------------------------------------------------------------


@dataclass
class _StoreSubscription:
    instance: ComponentInstance
    store: Store[Any]
    selector: Callable[[Any], Any]
    equal: Callable[[Any, Any], bool]
    selected: Any


class Store[T]:
    """A Zustand-like state container.

    Components subscribe through :func:`useStore`; only those whose selected
    slice changed are re-rendered. Non-component code can use
    :meth:`subscribe`. Assigning a state equal (``==``) to the current one is
    ignored, so pass a new object instead of mutating in place.
    """

    def __init__(self, state: T) -> None:
        self._state = state
        self._subscriptions: list[_StoreSubscription] = []
        self._listeners: list[Callable[[T, T], None]] = []

    def get(self) -> T:
        """Return the current state."""
        return self._state

    def set(self, state: T) -> None:
        """Replace the whole state."""
        self._replace(state)

    def update(self, updater: Callable[[T], T]) -> None:
        """Compute the next state from the current one."""
        self._replace(updater(self._state))

    def patch(self, **fields: Any) -> None:
        """Merge *fields* into a mapping state."""
        state = self._state
        if not isinstance(state, Mapping):
            raise TypeError("patch() requires a mapping state")
        self._replace(cast(T, {**state, **fields}))

    def subscribe(self, listener: Callable[[T, T], None]) -> Callable[[], None]:
        """Call *listener* with ``(state, previous)`` on every change."""
        self._listeners.append(listener)

        def unsubscribe() -> None:
            if listener in self._listeners:
                self._listeners.remove(listener)

        return unsubscribe

    def _unsubscribe(self, subscription: _StoreSubscription) -> None:
        with suppress(ValueError):
            self._subscriptions.remove(subscription)

    def _replace(self, state: T) -> None:
        previous = self._state
        if state is previous or state == previous:
            return
        self._state = state
        for subscription in list(self._subscriptions):
            instance = subscription.instance
            if not instance.alive:
                self._unsubscribe(subscription)
                continue
            selected = subscription.selector(state)
            if not subscription.equal(selected, subscription.selected):
                subscription.selected = selected
                instance.root.scheduleUpdate(instance)
        for listener in list(self._listeners):
            listener(state, previous)


@dataclass
class _StoreHook:
    store: Store[Any]
    subscription: _StoreSubscription


@dataclass
class _MotionValueHook:
    value: MotionValue[Any]


@dataclass
class _DerivedMotionHook:
    inputs: tuple[MotionValue[Any], ...]
    transformer: Callable[..., Any]
    output: MotionValue[Any]
    unsubscribe: Callable[[], None]


@dataclass
class _AnimationHook:
    controls: AnimationControls
    unsubscribe: Callable[[], None]


@dataclass(frozen=True)
class ScrollValues:
    """Document scroll offsets and their 0..1 progress, as motion values."""

    scrollX: MotionValue[float]
    scrollY: MotionValue[float]
    scrollXProgress: MotionValue[float]
    scrollYProgress: MotionValue[float]


@dataclass
class _ScrollHook:
    values: ScrollValues
    unsubscribe: Callable[[], None]


_Hook = (
    _StateHook
    | _EffectHook
    | _SignalHook
    | _MemoHook
    | _RefHook
    | _StoreHook
    | _MotionValueHook
    | _DerivedMotionHook
    | _AnimationHook
    | _ScrollHook
)


def createStore[T](state: T) -> Store[T]:
    """Create a store holding *state*."""
    return Store(state)


def shallowEqual(first: Any, second: Any) -> bool:
    """Compare mappings, dataclasses, sequences or scalars one level deep."""
    if first is second:
        return True
    if isinstance(first, Mapping) and isinstance(second, Mapping):
        if first.keys() != second.keys():
            return False
        return all(first[key] == second[key] for key in first)
    if dataclasses.is_dataclass(first) and dataclasses.is_dataclass(second):
        if type(first) is not type(second):
            return False
        return all(
            getattr(first, item.name) == getattr(second, item.name)
            for item in dataclasses.fields(first)
        )
    if isinstance(first, (list, tuple)) and type(first) is type(second):
        return len(first) == len(second) and all(
            left == right for left, right in zip(first, second, strict=True)
        )
    return bool(first == second)


# -- hooks ------------------------------------------------------------------

_currentComponent: ComponentInstance | None = None
_currentOwner: ComponentInstance | None = None
_pseudoStates: dict[int, set[str]] = {}


class Signal[T]:
    """A fine-grained value: components that read it re-render when it changes."""

    def __init__(self, value: T) -> None:
        self._value = value
        self._subscribers: dict[int, ComponentInstance] = {}

    @property
    def value(self) -> T:
        instance = _currentComponent
        if instance is not None:
            self._subscribers[id(instance)] = instance
        return self._value

    def set(self, value: T) -> None:
        if value == self._value:
            return
        self._value = value
        for key, instance in list(self._subscribers.items()):
            if instance.alive:
                instance.root.scheduleUpdate(instance)
            else:
                self._subscribers.pop(key, None)


def createSignal[T](value: T) -> Signal[T]:
    """Create a signal that any component can read and update."""
    return Signal(value)


def _requireComponent() -> ComponentInstance:
    if _currentComponent is None:
        raise RuntimeError("hooks can only be called inside a component")
    return _currentComponent


def useState(initial: Any) -> tuple[Any, Callable[[Any], None]]:
    """Return the current state and a setter that re-renders the tree."""
    instance = _requireComponent()
    index = instance.hookIndex
    instance.hookIndex += 1
    if index == len(instance.hooks):
        instance.hooks.append(_StateHook(initial))
    hook = instance.hooks[index]
    if not isinstance(hook, _StateHook):
        raise RuntimeError("hook order changed between renders")
    return hook.value, functools.partial(_setState, instance, index)


def _setState(instance: ComponentInstance, index: int, value: Any) -> None:
    if not instance.alive or index >= len(instance.hooks):
        # The component was unmounted: its state no longer exists.
        return
    hook = instance.hooks[index]
    if not isinstance(hook, _StateHook):
        raise RuntimeError("hook order changed between renders")
    hook.value = value
    instance.root.scheduleUpdate(instance)


def useSignal(initial: Any) -> Signal[Any]:
    """Return a component-scoped signal, kept across renders."""
    instance = _requireComponent()
    index = instance.hookIndex
    instance.hookIndex += 1
    if index == len(instance.hooks):
        instance.hooks.append(_SignalHook(Signal(initial)))
    hook = instance.hooks[index]
    if not isinstance(hook, _SignalHook):
        raise RuntimeError("hook order changed between renders")
    return hook.signal


def useEffect(
    effect: Callable[[], Callable[[], None] | None],
    deps: Sequence[Any] | None = None,
) -> None:
    """Run *effect* after commit; re-run it when *deps* change."""
    instance = _requireComponent()
    index = instance.hookIndex
    instance.hookIndex += 1
    newDeps = None if deps is None else tuple(deps)

    if index == len(instance.hooks):
        newHook = _EffectHook(newDeps, effect)
        instance.hooks.append(newHook)
        instance.root.pendingEffects.append((instance, newHook))
        return

    hook: _Hook = instance.hooks[index]
    if not isinstance(hook, _EffectHook):
        raise RuntimeError("hook order changed between renders")
    hook.effect = effect
    # Like Fast Refresh, an edited component re-runs its effects.
    changed = newDeps is None or hook.deps != newDeps or instance.refreshing
    hook.deps = newDeps
    if changed:
        instance.root.pendingEffects.append((instance, hook))


def useMemo[T](factory: Callable[[], T], deps: Sequence[Any] | None = None) -> T:
    """Compute *factory* once and cache it until *deps* change."""
    instance = _requireComponent()
    index = instance.hookIndex
    instance.hookIndex += 1
    newDeps = None if deps is None else tuple(deps)

    if index == len(instance.hooks):
        value = factory()
        instance.hooks.append(_MemoHook(newDeps, value))
        return value

    hook = instance.hooks[index]
    if not isinstance(hook, _MemoHook):
        raise RuntimeError("hook order changed between renders")
    if newDeps is None or hook.deps != newDeps:
        hook.value = factory()
        hook.deps = newDeps
    return cast(T, hook.value)


def useCallback[T: Callable[..., Any]](callback: T, deps: Sequence[Any] | None = None) -> T:
    """Return *callback* itself, kept stable until *deps* change."""
    return useMemo(lambda: callback, deps)


def useReducedMotion() -> bool:
    """Return whether reduced motion is preferred for this root."""
    return _requireComponent().root.environment.reducedMotion


def useRef[T](initial: T) -> Ref[T]:
    """Return a mutable box whose identity survives renders."""
    instance = _requireComponent()
    index = instance.hookIndex
    instance.hookIndex += 1
    if index == len(instance.hooks):
        instance.hooks.append(_RefHook(Ref(initial)))
    hook = instance.hooks[index]
    if not isinstance(hook, _RefHook):
        raise RuntimeError("hook order changed between renders")
    return cast(Ref[T], hook.ref)


def useStore[T, S](
    store: Store[T],
    selector: Callable[[T], S] | None = None,
    equality: Callable[[S, S], bool] | None = None,
) -> S:
    """Read a slice of *store* and re-render only when that slice changes."""
    instance = _requireComponent()
    index = instance.hookIndex
    instance.hookIndex += 1

    def select(state: T) -> S:
        return selector(state) if selector is not None else cast(S, state)

    equals: Callable[[S, S], bool] = equality if equality is not None else operator.eq
    selected = select(store.get())

    if index == len(instance.hooks):
        subscription = _StoreSubscription(
            instance,
            cast(Store[Any], store),
            cast(Callable[[Any], Any], select),
            cast(Callable[[Any, Any], bool], equals),
            selected,
        )
        instance.hooks.append(_StoreHook(cast(Store[Any], store), subscription))
        store._subscriptions.append(subscription)
        return selected

    hook = instance.hooks[index]
    if not isinstance(hook, _StoreHook) or hook.store is not store:
        raise RuntimeError("hook order changed between renders")
    subscription = hook.subscription
    subscription.selector = cast(Callable[[Any], Any], select)
    subscription.equal = cast(Callable[[Any, Any], bool], equals)
    subscription.selected = selected
    return selected


def _motionInputs(value: Any) -> tuple[MotionValue[Any], ...]:
    if isinstance(value, MotionValue):
        return (value,)
    if isinstance(value, (list, tuple)) and all(isinstance(item, MotionValue) for item in value):
        return tuple(value)
    raise TypeError("expected a MotionValue or a list of MotionValues")


def _subscribeInputs(
    inputs: tuple[MotionValue[Any], ...],
    transformer: Callable[..., Any],
    output: MotionValue[Any],
) -> Callable[[], None]:
    def apply(*_args: Any) -> None:
        output.set(transformer(*[item.get() for item in inputs]))

    unsubscribes = [item.subscribe(apply) for item in inputs]

    def unsubscribe() -> None:
        for item in unsubscribes:
            item()

    return unsubscribe


def useMotionValue[T](initial: T) -> MotionValue[T]:
    """Return a persistent motion value."""
    instance = _requireComponent()
    index = instance.hookIndex
    instance.hookIndex += 1
    if index == len(instance.hooks):
        instance.hooks.append(_MotionValueHook(MotionValue(initial)))
    hook = instance.hooks[index]
    if not isinstance(hook, _MotionValueHook):
        raise RuntimeError("hook order changed between renders")
    return cast(MotionValue[T], hook.value)


def useTransform[T, S](
    value: MotionValue[T] | tuple[MotionValue[Any], ...] | list[MotionValue[Any]],
    transformer: Callable[..., S],
) -> MotionValue[S]:
    """Derive a motion value from one or several motion values."""
    inputs = _motionInputs(value)
    instance = _requireComponent()
    index = instance.hookIndex
    instance.hookIndex += 1
    if index == len(instance.hooks):
        output = MotionValue(transformer(*[item.get() for item in inputs]))
        newHook = _DerivedMotionHook(
            inputs, transformer, output, _subscribeInputs(inputs, transformer, output)
        )
        instance.hooks.append(newHook)
        return output
    hook = instance.hooks[index]
    if not isinstance(hook, _DerivedMotionHook):
        raise RuntimeError("hook order changed between renders")
    if hook.inputs != inputs or hook.transformer is not transformer:
        hook.unsubscribe()
        hook.inputs = inputs
        hook.transformer = transformer
        hook.unsubscribe = _subscribeInputs(inputs, transformer, hook.output)
        hook.output.set(transformer(*[item.get() for item in inputs]))
    return cast(MotionValue[S], hook.output)


def useSpring(value: MotionValue[Any], config: Mapping[str, Any] | None = None) -> MotionValue[Any]:
    """Follow *value* with a sampled spring, re-rendering the component."""
    source = _motionInputs(value)[0]
    instance = _requireComponent()
    index = instance.hookIndex
    instance.hookIndex += 1
    if index == len(instance.hooks):
        output: MotionValue[Any] = MotionValue(source.get())

        def onSourceChange(_newValue: Any) -> None:
            start = float(output.get())
            series = springSeries(start, float(source.get()), config or {})
            steps = iter(series[1:])

            def tick() -> None:
                if not instance.alive:
                    return
                try:
                    nextValue = next(steps)
                except StopIteration:
                    return
                output.set(nextValue)
                if instance.root.post is not None:
                    instance.root.post(tick)

            if instance.root.post is not None:
                instance.root.post(tick)
            else:
                with instance.root.batch():
                    for nextValue in steps:
                        output.set(nextValue)

        output.subscribe(
            lambda _value: instance.root.scheduleUpdate(instance) if instance.alive else None
        )
        instance.hooks.append(
            _DerivedMotionHook((source,), onSourceChange, output, source.subscribe(onSourceChange))
        )
        return output
    hook = instance.hooks[index]
    if not isinstance(hook, _DerivedMotionHook):
        raise RuntimeError("hook order changed between renders")
    if hook.inputs != (source,):
        hook.unsubscribe()
        hook.inputs = (source,)
        hook.unsubscribe = source.subscribe(hook.transformer)
    return hook.output


def useScroll() -> ScrollValues:
    """Document scroll offsets and progress, kept up to date by the backend."""
    instance = _requireComponent()
    index = instance.hookIndex
    instance.hookIndex += 1

    def progress(value: float, maximum: float) -> float:
        return min(max(value / maximum, 0.0), 1.0) if maximum > 0 else 0.0

    def maximumX() -> float:
        return max(instance.root.contentSize.width - instance.root.size.width, 0.0)

    def maximumY() -> float:
        return max(instance.root.contentSize.height - instance.root.size.height, 0.0)

    if index == len(instance.hooks):
        scrollX = MotionValue(instance.root.scrollX)
        scrollY = MotionValue(instance.root.scrollY)
        progressX = MotionValue(progress(instance.root.scrollX, maximumX()))
        progressY = MotionValue(progress(instance.root.scrollY, maximumY()))

        def onScroll(x: float, y: float) -> None:
            scrollX.set(x)
            scrollY.set(y)
            progressX.set(progress(x, maximumX()))
            progressY.set(progress(y, maximumY()))

        def rerender(_value: float) -> None:
            if instance.alive:
                instance.root.scheduleUpdate(instance)

        unsubscribeScroll = instance.root.subscribeScroll(onScroll)
        unsubscribeX = scrollX.subscribe(rerender)
        unsubscribeY = scrollY.subscribe(rerender)

        def unsubscribe() -> None:
            unsubscribeScroll()
            unsubscribeX()
            unsubscribeY()

        values = ScrollValues(scrollX, scrollY, progressX, progressY)
        instance.hooks.append(_ScrollHook(values, unsubscribe))
    hook = instance.hooks[index]
    if not isinstance(hook, _ScrollHook):
        raise RuntimeError("hook order changed between renders")
    return hook.values


def useAnimation() -> AnimationControls:
    """Return controls whose ``start`` re-renders the component."""
    instance = _requireComponent()
    index = instance.hookIndex
    instance.hookIndex += 1
    if index == len(instance.hooks):
        controls = AnimationControls()
        unsubscribe = controls.subscribe(
            lambda: instance.root.scheduleUpdate(instance) if instance.alive else None
        )
        instance.hooks.append(_AnimationHook(controls, unsubscribe))
    hook = instance.hooks[index]
    if not isinstance(hook, _AnimationHook):
        raise RuntimeError("hook order changed between renders")
    return hook.controls


# -- error boundary ---------------------------------------------------------


def _componentName(componentType: Any) -> str:
    fn = componentType.fn if isinstance(componentType, Component) else componentType
    if isinstance(componentType, Component):
        name = getattr(componentType.fn, "__qualname__", None)
    else:
        name = getattr(componentType, "__qualname__", None)
    return name or getattr(fn, "__name__", None) or repr(componentType)


def _componentPath(instance: ComponentInstance) -> tuple[str, ...]:
    path: list[str] = []
    current: ComponentInstance | None = instance
    while current is not None:
        path.append(_componentName(current.component))
        current = current.parent
    path.reverse()
    return tuple(path)


def _isErrorBoundaryComponent(componentType: Any) -> bool:
    return componentType is ErrorBoundary or _sameComponent(componentType, ErrorBoundary)


def _findErrorBoundary(instance: ComponentInstance) -> ComponentInstance | None:
    current = instance.parent
    while current is not None:
        if _isErrorBoundaryComponent(current.component):
            return current
        current = current.parent
    return None


def _normalizeResetKeys(value: Any) -> tuple[Any, ...]:
    if value is None:
        return ()
    if isinstance(value, str):
        return (value,)
    if isinstance(value, Iterable):
        return tuple(value)
    return (value,)


def _resetErrorBoundary(instance: ComponentInstance) -> None:
    if instance.boundaryError is None:
        return
    instance.boundaryError = None
    instance.boundaryPath = ()
    callback = instance.props.get("onReset")
    if callable(callback):
        callback()
    instance.root.scheduleUpdate(instance)


def _callErrorFallback(fallback: Any, error: Exception, reset: Callable[[], None]) -> Any:
    if isinstance(fallback, Component):
        target = fallback.fn
        kwargs: dict[str, Any] = {}
        params: Mapping[str, inspect.Parameter] = {}
        with suppress(TypeError, ValueError):
            params = inspect.signature(target).parameters
        acceptsKwargs = any(
            param.kind == inspect.Parameter.VAR_KEYWORD for param in params.values()
        )
        if acceptsKwargs or "error" in params:
            kwargs["error"] = error
        if acceptsKwargs or "reset" in params:
            kwargs["reset"] = reset
        if acceptsKwargs or "resetErrorBoundary" in params:
            kwargs["resetErrorBoundary"] = reset
        return fallback(**kwargs)
    if callable(fallback):
        callableParams: Mapping[str, inspect.Parameter] = {}
        with suppress(TypeError, ValueError):
            callableParams = inspect.signature(fallback).parameters
        positional = [
            param
            for param in callableParams.values()
            if param.kind
            in (inspect.Parameter.POSITIONAL_ONLY, inspect.Parameter.POSITIONAL_OR_KEYWORD)
        ]
        acceptsKwargs = any(
            param.kind == inspect.Parameter.VAR_KEYWORD for param in callableParams.values()
        )
        if not callableParams or not positional:
            if acceptsKwargs:
                return fallback(error=error, reset=reset)
            return fallback()
        if len(positional) == 1:
            return fallback(error)
        return fallback(error, reset)
    return fallback


def _renderErrorBoundary(
    fallback: Any = None,
    children: Any = (),
    resetKeys: Any = None,
    onError: Any = None,
    onReset: Any = None,
    **_props: Any,
) -> Any:
    del onError, onReset
    instance = _requireComponent()
    keys = _normalizeResetKeys(resetKeys)
    if instance.boundaryError and instance.boundaryResetKeys != keys:
        instance.boundaryError = None
        instance.boundaryPath = ()
        callback = instance.props.get("onReset")
        if callable(callback):
            callback()
    instance.boundaryResetKeys = keys
    if instance.boundaryError is None:
        return children
    reset = functools.partial(_resetErrorBoundary, instance)
    return _callErrorFallback(fallback, instance.boundaryError, reset)


ErrorBoundary = Component(_renderErrorBoundary)


def _handleRenderError(instance: ComponentInstance, error: Exception) -> bool:
    boundary = _findErrorBoundary(instance)
    if boundary is None:
        return False
    if boundary.boundaryError is error:
        return False
    path = _componentPath(instance)
    boundary.boundaryError = error
    boundary.boundaryPath = path
    callback = boundary.props.get("onError")
    if callable(callback):
        try:
            callback(
                error,
                {"componentStack": "\n".join(f"    in {name}" for name in path), "path": path},
            )
        except Exception as handlerError:
            import traceback

            traceback.print_exception(type(handlerError), handlerError, handlerError.__traceback__)
    boundary.root.scheduleUpdate(boundary)
    return True


# -- suspense ---------------------------------------------------------------


def _renderSuspense(children: Any = (), **_props: Any) -> Any:
    return children


Suspense = Component(_renderSuspense)
SuspenseList = Suspense


def _renderPassThrough(children: Any = (), **_props: Any) -> Any:
    return children


@dataclass
class _ExitTracker:
    """Pending exit animations shared by an AnimatePresence subtree."""

    pending: int = 0
    callback: Callable[[], None] | None = None


def _withExitTracker(value: Any, tracker: _ExitTracker) -> Any:
    if isinstance(value, Element):
        props = dict(value.props)
        props.setdefault("_exitTracker", tracker)
        cloned = Element(value.type, props, value.children)
        object.__setattr__(cloned, "key", value.key)
        return cloned
    if isinstance(value, Iterable) and not isinstance(value, (str, bytes)):
        return [_withExitTracker(item, tracker) for item in value]
    return value


def _instanceHasExit(instance: Instance) -> bool:
    """Whether a mounted subtree carries an exit animation."""
    if isinstance(instance, ComponentInstance):
        if "exit" in instance.motionProps:
            return True
        return any(_instanceHasExit(child) for child in instance.mounted)
    if isinstance(instance, HostInstance):
        if "_exitStyle" in instance.props:
            return True
        return any(_instanceHasExit(child) for child in instance.mounted)
    return False


def _renderAnimatePresence(
    children: Any = (),
    onExitComplete: Callable[[], None] | None = None,
    mode: str = "sync",
    **_props: Any,
) -> Any:
    instance = _requireComponent()
    tracker = useRef(_ExitTracker())
    requested = list(normalizeChildren(children))
    nextChildren = useRef(requested)
    displayed = useRef(requested)
    waiting = useRef(False)

    def complete() -> None:
        if callable(onExitComplete):
            onExitComplete()
        instance.root.scheduleUpdate(instance)

    tracker.current.callback = complete
    waitMode = str(mode or "sync").strip().lower() == "wait"
    justStartedWait = False

    if requested != nextChildren.current:
        nextChildren.current = requested
        if not waitMode:
            displayed.current = requested
        elif displayed.current:
            if any(_instanceHasExit(item) for item in instance.mounted):
                waiting.current = True
                displayed.current = []
                justStartedWait = True
            else:
                displayed.current = requested
                waiting.current = False
    if waitMode and waiting.current and not justStartedWait and tracker.current.pending == 0:
        displayed.current = nextChildren.current
        waiting.current = False
    if not waitMode:
        displayed.current = requested
    return _withExitTracker(displayed.current, tracker.current)


AnimatePresence = Component(_renderAnimatePresence)
LayoutGroup = Component(_renderPassThrough)


@dataclass
class _ReorderState:
    """Shared reorder state of a ``Reorder.Group``."""

    values: list[Any]
    move: Callable[[Any, int], None]
    axis: str
    extent: float = 40.0


_ReorderContext = createContext(None)


def _renderReorderGroup(
    values: Any = (),
    onReorder: Any = None,
    axis: str = "y",
    itemSize: Any = 40,
    children: Any = (),
    **_props: Any,
) -> Any:
    current, setCurrent = useState(list(values))

    def move(value: Any, step: int) -> None:
        order = list(current)
        if value not in order or step == 0:
            return
        index = order.index(value)
        target = max(0, min(index + step, len(order) - 1))
        if target == index:
            return
        order.pop(index)
        order.insert(target, value)
        setCurrent(order)
        if callable(onReorder):
            onReorder(order)

    extent = float(itemSize) if isinstance(itemSize, (int, float)) and itemSize > 0 else 40.0
    state = _ReorderState(list(current), move, axis, extent)
    items = [child for child in normalizeChildren(children) if isinstance(child, Element)]

    def keyed(child: Element) -> Element:
        raw = child.props.get("value")
        if raw is None or child.key is not None:
            return child
        # Reorder.Item elements must be keyed for the reconciler to move the
        # instances instead of remounting them in place.
        cloned = Element(child.type, {**child.props, "key": raw}, child.children)
        return cloned

    def sortKey(child: Element) -> int:
        raw = child.props.get("value")
        return current.index(raw) if raw in current else len(current)

    return Element(
        _ReorderContext.provider,
        {"value": state},
        tuple(keyed(child) for child in sorted(items, key=sortKey)),
    )


def _renderReorderItem(
    value: Any = None,
    children: Any = (),
    **_props: Any,
) -> Element:
    state = useContext(_ReorderContext)
    progress = {"steps": 0}

    def onDragStart(_x: float, _y: float) -> None:
        progress["steps"] = 0

    def onDrag(_dx: float, dy: float) -> None:
        if state is None or not isinstance(state, _ReorderState):
            return
        extent = state.extent if state.extent > 0 else 40.0
        steps = int(dy / extent)
        delta = steps - progress["steps"]
        if delta:
            progress["steps"] = steps
            state.move(value, delta)

    def onDragEnd() -> None:
        progress["steps"] = 0

    return Element(
        "View",
        {
            "key": value,
            "layout": True,
            "onDragStart": onDragStart,
            "onDrag": onDrag,
            "onDragEnd": onDragEnd,
        },
        normalizeChildren(children),
    )


class _ReorderNamespace:
    """Reorder containers; items move when their drag delta crosses a slot."""

    Group = Component(_renderReorderGroup)
    Item = Component(_renderReorderItem)


Reorder = _ReorderNamespace()


def _isSuspenseComponent(componentType: Any) -> bool:
    return componentType is Suspense or _sameComponent(componentType, Suspense)


def _removeChildSafe(root: Root, parentNode: Any, node: Any) -> None:
    # Hidden retained output need not currently be attached.
    with suppress(ValueError):
        root.host.removeChild(parentNode, node)


def _removeInstanceNodes(children: Sequence[Instance], parentNode: Any, root: Root) -> None:
    for child in children:
        for node in _nodes(child):
            _removeChildSafe(root, parentNode, node)


def _attachInstanceNodes(children: Sequence[Instance], parentNode: Any, root: Root) -> None:
    for child in children:
        for node in _nodes(child):
            root.host.appendChild(parentNode, node)


def _scheduleSuspenseSync(instance: ComponentInstance) -> None:
    instance.suspenseSyncOnly = True
    instance.root.scheduleUpdate(instance)


def _findSuspenseBoundaries(instance: ComponentInstance) -> list[ComponentInstance]:
    found: list[ComponentInstance] = []
    current = instance.parent
    while current is not None:
        if _isSuspenseComponent(current.component):
            found.append(current)
            break
        current = current.parent
    if found and found[0].props.get("propagate"):
        found.extend(_findSuspenseBoundaries(found[0]))
    return found


def _registerSuspensePending(instance: ComponentInstance) -> None:
    key = id(instance)
    boundaries = _findSuspenseBoundaries(instance)
    if (
        instance.suspenseBoundaries == boundaries
        and boundaries
        and all(key in boundary.suspensePendingIds for boundary in boundaries)
    ):
        return
    instance.suspenseBoundaries = boundaries
    for boundary in boundaries:
        if key in boundary.suspensePendingIds:
            continue
        boundary.suspensePendingIds.add(key)
        _scheduleSuspenseSync(boundary)


def _settleSuspensePending(instance: ComponentInstance) -> None:
    key = id(instance)
    boundaries = instance.suspenseBoundaries or _findSuspenseBoundaries(instance)
    instance.suspenseBoundaries = []
    for boundary in boundaries:
        if key not in boundary.suspensePendingIds:
            continue
        boundary.suspensePendingIds.discard(key)
        _scheduleSuspenseSync(boundary)


def _callSuspenseCallback(instance: ComponentInstance, name: str, *args: Any) -> None:
    callback = instance.props.get(name)
    if callable(callback):
        callback(*args)


def _suspenseMode(instance: ComponentInstance) -> str:
    raw = instance.props.get("mode", instance.props.get("revealOrder", "fallback"))
    if raw == "together":
        return "fallback"
    if raw == "retained":
        return "retained"
    if raw == "hidden":
        return "hidden"
    return "fallback"


def _fallbackElements(instance: ComponentInstance) -> tuple[Element | str, ...]:
    if _suspenseMode(instance) == "hidden":
        return ()
    fallback = instance.props.get("fallback")
    if callable(fallback):
        fallback = fallback()
    return normalizeChildren(fallback)


def _showSuspenseFallback(instance: ComponentInstance, root: Root) -> None:
    if instance.suspenseShowingFallback:
        return
    _removeInstanceNodes(instance.mounted, instance.hostParent, root)
    instance.suspenseFallbackMounted = _reconcileChildren(
        instance.hostParent,
        instance.hostParentKind,
        instance.suspenseFallbackMounted,
        _fallbackElements(instance),
        root,
    )
    instance.suspenseShowingFallback = True


def _unmountSuspenseFallback(instance: ComponentInstance, root: Root) -> None:
    if not instance.suspenseFallbackMounted:
        instance.suspenseShowingFallback = False
        return
    for child in instance.suspenseFallbackMounted:
        _unmount(child, root)
    instance.suspenseFallbackMounted = []
    instance.suspenseShowingFallback = False


def _showSuspenseChildren(instance: ComponentInstance, root: Root) -> None:
    wasShowingFallback = instance.suspenseShowingFallback
    _unmountSuspenseFallback(instance, root)
    if wasShowingFallback:
        _attachInstanceNodes(instance.mounted, instance.hostParent, root)
        _callSuspenseCallback(instance, "onExitComplete")
    if not instance.suspenseShowingFallback:
        instance.suspenseShowingFallback = False


def _syncSuspenseDisplay(instance: ComponentInstance, root: Root) -> None:
    pending = bool(instance.suspensePendingIds)
    if pending != instance.suspenseWasPending:
        if instance.suspenseWasPending and not pending:
            _callSuspenseCallback(instance, "onResolve")
        instance.suspenseWasPending = pending
    if pending and _suspenseMode(instance) != "retained":
        _showSuspenseFallback(instance, root)
    else:
        _showSuspenseChildren(instance, root)


def _renderSuspenseChildren(instance: ComponentInstance, output: Any, root: Root) -> None:
    elements = normalizeChildren(output)
    if instance.suspenseShowingFallback:
        _unmountSuspenseFallback(instance, root)
    instance.mounted = _reconcileChildren(
        instance.hostParent,
        instance.hostParentKind,
        instance.mounted,
        elements,
        root,
        matchParent=_componentMatchParent(instance),
    )
    _syncSuspenseDisplay(instance, root)


def _applySuspenseOutput(instance: ComponentInstance, output: Any) -> None:
    savedContexts = _contextStack.copy()
    try:
        _contextStack.clear()
        _contextStack.update(instance.contexts)
        provider = getattr(instance.component, "context", None)
        if provider is not None:
            _contextStack[provider] = instance.props.get("value", provider.default)
        _renderSuspenseChildren(instance, output, instance.root)
    finally:
        _contextStack.clear()
        _contextStack.update(savedContexts)


# -- root scheduler ---------------------------------------------------------


class Root:
    """Owns the mounted tree and drives re-renders."""

    def __init__(
        self,
        host: HostConfig,
        container: Any,
        *,
        theme: Theme = DEFAULT_THEME,
        styles: StyleSheet | None = None,
        size: Size | None = None,
        environment: Environment | None = None,
    ) -> None:
        self.host = host
        self.container = container
        self.theme = theme
        # CSS imported for its side effect (import "x.css") applies to
        # every root, like Vite injecting imported CSS.
        self.styles = combinedStylesheet(styles)
        self.environment = environment or Environment()
        for name, keyframes in getattr(self.styles, "keyframes", {}).items():
            define = getattr(host, "defineKeyframes", None)
            if callable(define):
                define(name, keyframes)
        defineFont = getattr(host, "defineFontFace", None)
        if callable(defineFont):
            for fontFace in getattr(self.styles, "fontFaces", ()):
                descriptors = fontFace.descriptors
                family = descriptors.get("font-family")
                src = descriptors.get("src")
                if isinstance(family, str) and isinstance(src, str):
                    defineFont(family, src, descriptors)
        self.size = size or Size(0, 0)
        self.contentSize = Size(0, 0)
        self.pendingEffects: list[tuple[ComponentInstance, _EffectHook]] = []
        self._element: Element | str | None = None
        self._instance: Instance | None = None
        self._rendering = False
        self._dirty = False
        self._rootDirty = True
        self._dirtyComponents: dict[int, ComponentInstance] = {}
        self._batchDepth = 0
        self._layoutSignature: tuple[Any, ...] | None = None
        #: id(host node) -> (node, frame) last sent with ``setFrame``.
        self._sentFrames: dict[int, tuple[Any, Frame]] = {}
        #: Entries hold a whole Style (~6 KB): the cap bounds the cache.
        self._measureCache: dict[tuple[Any, ...], Size] = {}
        self._measureCacheLimit = 512
        self._boxByInstance: dict[int, Box] = {}
        self._rootBox: Box | None = None
        self.onUpdate: Callable[[], None] | None = None
        # Thread-safe way to run a callback on the UI thread, set by the
        # backend's event loop (e.g. GLib.idle_add). Used by async components.
        self.post: Callable[[Callable[[], None]], None] | None = None
        self._updateScheduled = False
        self.scrollX = 0.0
        self.scrollY = 0.0
        self._scrollListeners: list[Callable[[float, float], None]] = []
        self._timers: list[Any] = []
        self._listeners: Listeners = {}

    def setSize(self, size: Size) -> None:
        """Update the viewport size and re-layout."""
        self.size = size
        if self._element is not None:
            self.scheduleUpdate()

    def setEnvironment(self, environment: Environment) -> None:
        """Update the media / platform environment and re-layout."""
        self.environment = environment
        if self._element is not None:
            self.scheduleUpdate()

    def startViewTransition(
        self,
        update: Callable[[], None],
        duration: float | None = None,
    ) -> bool:
        """Run *update* and crossfade from the previous frame to the new one.

        Returns whether a transition was started; without a backend that can
        capture frames, *update* simply runs.
        """
        capture = getattr(self.host, "captureViewTransition", None)
        start = getattr(self.host, "startViewTransition", None)
        if not callable(capture) or not callable(start):
            update()
            return False
        outgoing = capture(self.container, int(self.size.width), int(self.size.height))
        update()
        incoming = capture(self.container, int(self.size.width), int(self.size.height))
        if outgoing is None:
            return False
        timing = self._viewTransitionTiming()
        if duration is not None:
            timing["duration"] = max(float(duration), 0.01)
        start(outgoing, incoming, timing)
        self.scheduleUpdate()
        return True

    def _viewTransitionTiming(self) -> dict[str, Any]:
        """Duration and layer opacities of the four view-transition pseudos."""
        timing: dict[str, Any] = {
            "duration": 0.25,
            "oldOpacity": 1.0,
            "newOpacity": 1.0,
        }
        if not self.styles:
            return timing
        matchNode = MatchNode(kind="Root", root=True, scope=True)
        pseudoStyles = {
            name: _pseudoStyle(name, matchNode, self.styles, self.size, self.environment)
            for name in (
                "view-transition-group",
                "view-transition-image-pair",
                "view-transition-old",
                "view-transition-new",
            )
        }
        durations = [
            seconds
            for style in pseudoStyles.values()
            if (seconds := _cssSeconds(style.animationDuration or style.transitionDuration))
            is not None
        ]
        if durations:
            timing["duration"] = max(durations)
        oldStyle = pseudoStyles["view-transition-old"]
        newStyle = pseudoStyles["view-transition-new"]
        if isinstance(oldStyle.opacity, (int, float)) and not isinstance(oldStyle.opacity, bool):
            timing["oldOpacity"] = max(0.0, min(float(oldStyle.opacity), 1.0))
        if isinstance(newStyle.opacity, (int, float)) and not isinstance(newStyle.opacity, bool):
            timing["newOpacity"] = max(0.0, min(float(newStyle.opacity), 1.0))
        return timing

    def after(self, delay: float, callback: Callable[[], None]) -> None:
        """Run *callback* after *delay* seconds on the UI thread when possible."""
        if delay <= 0:
            callback()
            return
        import threading

        def run() -> None:
            if self.post is not None:
                self.post(callback)
            else:
                callback()

        timer = threading.Timer(delay, run)
        timer.daemon = True
        self._timers = [item for item in self._timers if item.is_alive()]
        self._timers.append(timer)
        timer.start()

    def setScroll(self, x: float, y: float) -> None:
        """Record the document scroll offset reported by a backend."""
        if x == self.scrollX and y == self.scrollY:
            return
        self.scrollX = x
        self.scrollY = y
        for listener in list(self._scrollListeners):
            listener(x, y)

    def subscribeScroll(self, listener: Callable[[float, float], None]) -> Callable[[], None]:
        """Call *listener* with ``(x, y)`` whenever the document scrolls."""
        self._scrollListeners.append(listener)

        def unsubscribe() -> None:
            if listener in self._scrollListeners:
                self._scrollListeners.remove(listener)

        return unsubscribe

    def dispatch(self, event: Event, path: list[str]) -> DispatchResult:
        """Dispatch *event* along *path* (target first) to host listeners."""
        return dispatch(event, path, self._listeners)

    def syncListeners(self, node: Any, props: Mapping[str, Any]) -> None:
        """Record the event listeners declared by *props* for host *node*."""
        key = str(id(node))
        found = listenersFromProps(props)
        if found:
            self._listeners[key] = found
        else:
            self._listeners.pop(key, None)

    def render(self, element: Element | str) -> None:
        """Mount or update the root element.

        With ``@view-transition { navigation: auto }``, replacing the root
        element (different type or key) crossfades from the previous view.
        """
        previous = self._element
        if (
            previous is not None
            and _autoViewTransition(self.styles)
            and _rootIdentity(element) != _rootIdentity(previous)
        ):
            capture = getattr(self.host, "captureViewTransition", None)
            start = getattr(self.host, "startViewTransition", None)
            if callable(capture) and callable(start):
                outgoing = capture(self.container, int(self.size.width), int(self.size.height))
                self._element = element
                self._rootDirty = True
                self._flush()
                if outgoing is not None:
                    start(outgoing, None, self._viewTransitionTiming())
                    self.scheduleUpdate()
                return
        self._element = element
        self._rootDirty = True
        self._flush()

    def batch(self) -> AbstractContextManager[Root]:
        """Coalesce state updates made inside the block into one render pass."""

        @contextmanager
        def scope() -> Iterator[Root]:
            self._batchDepth += 1
            try:
                yield self
            finally:
                self._batchDepth -= 1
                if self._batchDepth == 0:
                    self._requestFlush()

        return scope()

    def _requestFlush(self) -> None:
        """Flush now, or ask the host scheduler for a frame when one is set."""
        if self.onUpdate is None:
            self._flush()
            return
        if not self._updateScheduled:
            self._updateScheduled = True
            self.onUpdate()

    def flush(self) -> None:
        """Apply pending updates now (called by a frame-based scheduler)."""
        self._updateScheduled = False
        self._flush()

    def scheduleUpdate(self, instance: ComponentInstance | None = None) -> None:
        """Request a render pass for *instance*, or for the whole tree."""
        if instance is None:
            self._rootDirty = True
        elif instance.alive:
            self._dirtyComponents[id(instance)] = instance
        else:
            return
        if self._rendering or self._batchDepth:
            self._dirty = True
            return
        self._requestFlush()

    def _flush(self) -> None:
        if self._rendering or self._element is None:
            self._dirty = True
            return
        self._rendering = True
        try:
            for _ in range(_MAX_PASSES):
                self._dirty = False
                if self._rootDirty:
                    self._instance = _reconcile(
                        self.container, None, self._instance, self._element, self
                    )
                    self._rootDirty = False
                elif self._dirtyComponents:
                    pending = list(self._dirtyComponents.values())
                    for component in pending:
                        if not component.alive or component.root is not self:
                            continue
                        _renderComponent(component)
                else:
                    return
                self._applyLayout()
                self._runEffects()
                if not self._dirty:
                    return
            raise RuntimeError("too many re-renders: a component keeps updating state")
        finally:
            self._rendering = False

    def _runEffects(self) -> None:
        while self.pendingEffects:
            _, hook = self.pendingEffects.pop(0)
            if hook.cleanup is not None:
                hook.cleanup()
                hook.cleanup = None
            result = hook.effect()
            hook.cleanup = result if callable(result) else None

    def _applyLayout(self) -> None:
        if self._instance is None:
            return
        if self._applyNativeLayout():
            return
        boxes, nodes, boxCache = _collect(self._instance, self._boxByInstance, self.host)
        self._boxByInstance = boxCache
        # Like an HTML body, the root element has at least viewport dimensions
        # and scrolls on either axis when its content is larger. Explicit
        # width, height, min-width, min-height and overflow settings are preserved.
        if len(boxes) == 1:
            top = boxes[0]
            base = top.sourceStyle if top.sourceStyle is not None else top.style
            top.sourceStyle = base
            top.style = replaceStyle(
                base,
                minWidth=base.minWidth or (None if base.width is not None else "100dvw"),
                minHeight=base.minHeight or (None if base.height is not None else "100dvh"),
                overflowX=(
                    base.overflowX if base.overflowX is not None else (base.overflow or "auto")
                ),
                overflowY=(
                    base.overflowY if base.overflowY is not None else (base.overflow or "auto")
                ),
            )
            top.layoutKey = None
            rootOverflowX = top.style.overflowX
            rootOverflowY = top.style.overflowY
        else:
            rootOverflowX = "auto"
            rootOverflowY = "auto"
        # The root scrolls only when the app's root element allows it:
        # overflow: hidden keeps the body strictly contained.
        # A definite viewport height, like the web shell's html/body
        # { height: 100% }: the root element's height: 100% fills the screen.
        rootStyle = Style(
            width=self.size.width,
            height=self.size.height or None,
            minWidth="100dvw",
            minHeight="100dvh",
            overflowX=rootOverflowX,
            overflowY=rootOverflowY,
        )
        rootBox = self._rootBox
        if not (
            rootBox is not None
            and rootBox.style == rootStyle
            and _sameBoxes(rootBox.children, boxes)
        ):
            rootBox = Box(style=rootStyle, children=boxes)
            self._rootBox = rootBox
        for child in boxes:
            child.parent = rootBox
        # The platform env values change lengths without changing any style.
        signature = (_boxLayoutKey(rootBox), self.size, self.environment.platformEnv)
        if signature == self._layoutSignature:
            # Only paint properties changed: frames are already correct.
            return
        measure = self._memoizedMeasure()
        previous = self._layoutSignature
        done = False
        if previous is not None and previous[1] == self.size:
            start = self._dirtyLayoutRoot(rootBox)
            if start is not None:
                done = self._relayoutFrom(start, measure)
        if not done:
            layout(
                rootBox,
                self.size,
                measure,
                self.theme,
                baseline=getattr(self.host, "measureBaseline", None),
                env=dict(self.environment.platformEnv),
            )
        self._layoutSignature = signature
        contentWidth = 0.0
        contentHeight = 0.0
        previousFrames = self._sentFrames
        sentFrames: dict[int, tuple[Any, Frame]] = {}
        setFrame = self.host.setFrame
        stack = [rootBox]
        while stack:
            box = stack.pop()
            stack.extend(reversed(box.children))
            frame = box.frame
            if frame is None:
                continue
            node = nodes.get(id(box))
            if node is not None:
                # Only nodes that moved or resized reach the backend.
                sent = previousFrames.get(id(node))
                if sent is None or sent[0] is not node or sent[1] != frame:
                    setFrame(node, frame)
                sentFrames[id(node)] = (node, frame)
            right = frame.x + frame.width
            bottom = frame.y + frame.height
            if right > contentWidth:
                contentWidth = right
            if bottom > contentHeight:
                contentHeight = bottom
        self._sentFrames = sentFrames
        self.contentSize = Size(contentWidth, contentHeight)
        self._animateLayoutChanges()

    def _applyNativeLayout(self) -> bool:
        """Walk, lay out and diff frames in one native call.

        A tree the native core does not cover keeps the Python path: the core
        reports a miss and nothing has been touched.
        """
        native = nativeInstanceLayout()
        if native is None:
            return False
        width, height = self.size.width, self.size.height
        chosen: list[Style] = []
        tops: list[Style] = []

        def rootStyle(top: Style | None) -> Style:
            if top is not None:
                tops.append(top)
            style = Style(
                width=width,
                minWidth="100dvw",
                minHeight="100dvh",
                overflowX=top.overflowX if top is not None else "auto",
                overflowY=top.overflowY if top is not None else "auto",
            )
            chosen.append(style)
            return style

        result = native(
            self._instance,
            rootStyle,
            _rootElementStyle,
            width,
            height,
            self._memoizedMeasure(),
            _nativeContext(),
            _nativeHelpers(),
            self._sentFrames,
        )
        if result is None:
            return False
        changed, sent, contentWidth, contentHeight = result
        setFrame = self.host.setFrame
        for node, frame in changed:
            setFrame(node, frame)
        self._sentFrames = sent
        self.contentSize = Size(contentWidth, contentHeight)
        animate = getattr(self.host, "animateLayout", None)
        if callable(animate):
            self._animateFrames(animate, sent)
        # The Python path rebuilds its boxes from scratch after a native run.
        self._boxByInstance = {}
        self._layoutSignature = None
        # Frames live on the host nodes; this box only records the root
        # styles, which backends and tests read (overflow, viewport minimums).
        self._rootBox = (
            Box(style=chosen[-1], children=[Box(style=tops[-1])] if tops else [])
            if chosen
            else None
        )
        return True

    def _animateFrames(self, animate: Any, sent: dict[int, tuple[Any, Frame]]) -> None:
        """``_animateLayoutChanges`` from the frames the native core sent."""
        assert self._instance is not None
        for instance in _iterInstances(self._instance):
            if not isinstance(instance, HostInstance):
                continue
            entry = sent.get(id(instance.node))
            if entry is None or entry[0] is not instance.node:
                continue
            frame = entry[1]
            previous = instance.lastFrame
            instance.lastFrame = frame
            if previous is None or previous == frame:
                continue
            if instance.props.get("layout") or instance.props.get("layoutId"):
                animate(instance.node, previous, frame)

    def _animateLayoutChanges(self) -> None:
        """FLIP-animate hosts whose frame changed with ``layout`` / ``layoutId``."""
        animate = getattr(self.host, "animateLayout", None)
        if not callable(animate) or self._instance is None:
            return
        for instance in _iterInstances(self._instance):
            if not isinstance(instance, HostInstance):
                continue
            box = self._boxByInstance.get(id(instance))
            if box is None or box.frame is None:
                continue
            previous = instance.lastFrame
            instance.lastFrame = box.frame
            if previous is None or previous == box.frame:
                continue
            if not (instance.props.get("layout") or instance.props.get("layoutId")):
                continue
            animate(instance.node, previous, box.frame)

    def _dirtyLayoutRoot(self, rootBox: Box) -> Box | None:
        """The box to re-layout for the pending changes, or ``None``."""
        dirty: list[Box] = []

        def walk(box: Box) -> None:
            if not box.fresh:
                return
            if box.ownChange:
                dirty.append(box)
            for child in box.children:
                if child.fresh:
                    walk(child)

        for child in rootBox.children:
            walk(child)
        if not dirty:
            return None
        # A changed box's own constraints were computed by its parent from its
        # style, so the common ancestor of the parents is the first candidate.
        chains: list[list[Box]] = []
        for item in dirty:
            chain: list[Box] = []
            node = item.parent
            while node is not None:
                chain.append(node)
                node = node.parent
            chain.reverse()
            chains.append(chain)
        common = chains[0]
        for chain in chains[1:]:
            limit = min(len(common), len(chain))
            index = 0
            while index < limit and common[index] is chain[index]:
                index += 1
            common = common[:index]
        if not common:
            return None
        start: Box | None = common[-1]
        while start is not None and start.constraints is None:
            start = start.parent
        return start

    def _relayoutFrom(self, start: Box, measure: MeasureText) -> bool:
        """Re-layout *start* naturally, then its ancestors while its size changes."""
        node: Box | None = start
        while node is not None:
            if node.constraints is None:
                return False
            previous = node.lastSize
            size = layoutSubtree(
                node,
                measure,
                self.theme,
                natural=True,
                viewport=self.size,
                reuseClean=True,
                env=dict(self.environment.platformEnv),
            )
            if previous == size:
                return True
            node = node.parent
        return True

    def _memoizedMeasure(self) -> MeasureText:
        def measure(text: str, style: Style, maxWidth: float) -> Size:
            key = (text, maxWidth, style)
            try:
                cached = self._measureCache.get(key)
            except TypeError:  # unhashable style value
                return self.host.measureText(text, style, maxWidth)
            if cached is None:
                cached = self.host.measureText(text, style, maxWidth)
                # A Style is a ~6 KB object: the cap bounds the cache to a
                # few MB while keeping exact value-based hits.
                if len(self._measureCache) > self._measureCacheLimit:
                    self._measureCache.clear()
                self._measureCache[key] = cached
            return cached

        return measure


# -- reconciliation ---------------------------------------------------------


_MOTION_PROP_NAMES = (
    "animate",
    "initial",
    "transition",
    "motionTransition",
    "variants",
    "whileHover",
    "whileTap",
    "whileFocus",
    "whileDrag",
    "exit",
    "layout",
    "layoutId",
    "_exitTracker",
)


def _acceptedMotionProps(function: Callable[..., Any]) -> set[str]:
    """Motion props the component explicitly declares (or all with ``**kwargs``)."""
    try:
        params = inspect.signature(function).parameters
    except (TypeError, ValueError):
        return set(_MOTION_PROP_NAMES)
    if any(param.kind == inspect.Parameter.VAR_KEYWORD for param in params.values()):
        return set(_MOTION_PROP_NAMES)
    return {name for name in _MOTION_PROP_NAMES if name in params}


def _withDefaultMotion(value: Any, motionProps: Mapping[str, Any]) -> Any:
    """Apply motion props to a component's output unless it already set them."""
    if isinstance(value, Element):
        merged = dict(value.props)
        for name, propValue in motionProps.items():
            merged.setdefault(name, propValue)
        if merged == dict(value.props):
            return value
        cloned = Element(value.type, merged, value.children)
        object.__setattr__(cloned, "key", value.key)
        return cloned
    if isinstance(value, Iterable) and not isinstance(value, (str, bytes)):
        return [_withDefaultMotion(item, motionProps) for item in value]
    return value


def _applyAnimate(
    element: Element,
    root: Root,
    instance: HostInstance | None,
    *,
    mounted: bool,
) -> Element:
    """Expand the opt-in ``animate`` prop and register generated keyframes."""
    if (
        element.props.get("animate") is None
        and "initial" not in element.props
        and "exit" not in element.props
    ):
        return element
    defineKeyframes = getattr(root.host, "defineKeyframes", None)
    currentStyle: Style | None = None
    if instance is not None and element.props.get("animate") is not None:
        rawStyle = instance.props.get("style")
        currentStyle = rawStyle if isinstance(rawStyle, Style) else None
    props, generated = expandAnimate(
        element.props,
        currentStyle=currentStyle,
        mounted=mounted,
        keyframesSupported=callable(defineKeyframes),
        reducedMotion=root.environment.reducedMotion,
    )
    if callable(defineKeyframes):
        for name, keyframes in generated:
            defineKeyframes(name, keyframes)
    cloned = Element(type=element.type, props=props, children=element.children)
    object.__setattr__(cloned, "key", element.key)
    return cloned


_PAINT_ONLY_STYLE_FIELDS = frozenset(
    {
        "animation",
        "backdropBlur",
        "backdropFilter",
        "backgroundColor",
        "borderBottomColor",
        "borderColor",
        "borderLeftColor",
        "borderRadius",
        "borderRightColor",
        "borderStyle",
        "borderTopColor",
        "boxShadow",
        "color",
        "cornerShape",
        "cursor",
        "filter",
        "opacity",
        "outline",
        "outlineColor",
        "outlineWidth",
        "pointerEvents",
        "scrollbarColor",
        "scrollbarRadius",
        "scrollbarThumbColor",
        "scrollbarTrackColor",
        "scrollbarWidth",
        "transform",
        "transformOrigin",
        "transition",
        "transitionDelay",
        "transitionDuration",
        "transitionProperty",
        "transitionTimingFunction",
        "userSelect",
        "visibility",
        "zIndex",
    }
)


_LAYOUT_STYLE_FIELDS = tuple(
    item.name for item in dataclasses.fields(Style) if item.name not in _PAINT_ONLY_STYLE_FIELDS
)
_layoutStyleValues = operator.attrgetter(*_LAYOUT_STYLE_FIELDS)


#: Style caches hold weak references: a cache entry never keeps a style (a
#: ~200-field object) alive, so their size bounds memory by small tuples only.
_StyleRef = weakref.ref[Style]

#: Bound of the per-style caches: large enough for a whole tree of distinct
#: styles, so one render pass never evicts what the next lookup needs.
_CACHE_LIMIT = 1 << 15

_styleLayoutKeys: dict[int, tuple[weakref.ref[Style], tuple[Any, ...]]] = {}


def _styleLayoutKey(style: Style) -> tuple[Any, ...]:
    """The style fields layout depends on, ignoring paint-only ones."""
    cached = _styleLayoutKeys.get(id(style))
    if cached is not None and cached[0]() is style:
        return cached[1]
    key: tuple[Any, ...] = _layoutStyleValues(style)
    if len(_styleLayoutKeys) >= _CACHE_LIMIT:
        _styleLayoutKeys.clear()
    _styleLayoutKeys[id(style)] = (weakref.ref(style), key)
    return key


def _boxLayoutKey(box: Box) -> tuple[Any, ...]:
    cached = box.layoutKey
    if cached is not None:
        return cached
    key = (
        _styleLayoutKey(box.style),
        box.text,
        tuple(_boxLayoutKey(child) for child in box.children),
    )
    box.layoutKey = key
    return key


_INHERITED_STYLE_FIELDS = frozenset(
    {
        "color",
        "cursor",
        "direction",
        "writingMode",
        "fontFamily",
        "fontFeatureSettings",
        "fontKerning",
        "fontSize",
        "fontStretch",
        "fontStyle",
        "fontVariant",
        "fontVariationSettings",
        "fontWeight",
        "wordSpacing",
        "letterSpacing",
        "lineHeight",
        "pointerEvents",
        "textAlign",
        "textIndent",
        "textShadow",
        "hyphens",
        "textTransform",
        "visibility",
        "whiteSpace",
        "wordBreak",
        "overflowWrap",
    }
)


_INHERITED_FIELD_NAMES = tuple(sorted(_INHERITED_STYLE_FIELDS))

_inheritCache: dict[tuple[int, int], tuple[_StyleRef, _StyleRef, _StyleRef]] = {}


def _inheritStyle(style: Style, parent: Style | None) -> Style:
    """Apply CSS inheritance for inherited properties the child does not set."""
    if parent is None:
        return style
    key = (id(style), id(parent))
    hit = _inheritCache.get(key)
    if hit is not None and hit[0]() is style and hit[1]() is parent:
        cachedResult = hit[2]()
        if cachedResult is not None:
            return cachedResult
    own = style.__dict__
    above = parent.__dict__
    updates = {
        name: above[name]
        for name in _INHERITED_FIELD_NAMES
        if own[name] is None and above[name] is not None
    }
    result = style
    if updates:
        result = copy.copy(style)
        # Fields of a frozen dataclass live in the instance dict.
        result.__dict__.update(updates)
    if (
        isinstance(result.color, str)
        and result.color.strip().lower() == "currentcolor"
        and isinstance(parent.color, str)
        and parent.color.strip().lower() != "currentcolor"
    ):
        result = replaceStyle(result, color=parent.color)
    # Styles are immutable, so the result only depends on these two objects.
    # Weak references: a dead entry never matches, even if its id is reused.
    if len(_inheritCache) >= _CACHE_LIMIT:
        _inheritCache.clear()
    _inheritCache[key] = (weakref.ref(style), weakref.ref(parent), weakref.ref(result))
    return result


_textStyleCache: dict[
    int, tuple[weakref.ReferenceType[Style] | None, weakref.ReferenceType[Style]]
] = {}


def _textStyle(parent: Style | None) -> Style:
    """The style of raw text: inherited typography, shrunk to its content."""
    key = id(parent)
    hit = _textStyleCache.get(key)
    if hit is not None:
        # Weak entries: the cache must not keep a Style alive. A dead or
        # id-reused entry never matches.
        matched = hit[0] is None if parent is None else (hit[0] is not None and hit[0]() is parent)
        cachedStyle = hit[1]()
        if matched and cachedStyle is not None:
            return cachedStyle
    style = replaceStyle(_inheritStyle(emptyStyle(), parent), width=FIT_CONTENT)
    if len(_textStyleCache) >= 512:
        _textStyleCache.clear()
    _textStyleCache[key] = (
        weakref.ref(parent) if parent is not None else None,
        weakref.ref(style),
    )
    return style


_fitContentCache: dict[int, tuple[weakref.ReferenceType[Style], weakref.ReferenceType[Style]]] = {}


_rootElementCache: dict[int, tuple[weakref.ref[Style], Style]] = {}


def _rootElementStyle(base: Style) -> Style:
    """The app's root element style: like an HTML body, at least the viewport
    and scrolling on either axis unless the element says otherwise."""
    hit = _rootElementCache.get(id(base))
    if hit is not None and hit[0]() is base:
        return hit[1]
    result = replaceStyle(
        base,
        minWidth=base.minWidth or (None if base.width is not None else "100dvw"),
        minHeight=base.minHeight or (None if base.height is not None else "100dvh"),
        overflowX=base.overflowX if base.overflowX is not None else (base.overflow or "auto"),
        overflowY=base.overflowY if base.overflowY is not None else (base.overflow or "auto"),
    )
    if len(_rootElementCache) >= 64:
        _rootElementCache.clear()
    _rootElementCache[id(base)] = (weakref.ref(base), result)
    return result


def _nativeHelpers() -> tuple[Any, ...]:
    return (
        ComponentInstance,
        TextInstance,
        HostInstance,
        Style,
        emptyStyle(),
        _textStyle,
        _fitContentStyle,
    )


def _fitContentStyle(style: Style) -> Style:
    """*style* with ``width: fit-content``, cached per source style."""
    key = id(style)
    hit = _fitContentCache.get(key)
    if hit is not None and hit[0]() is style:
        cached = hit[1]()
        if cached is not None:
            return cached
    result = replaceStyle(style, width=FIT_CONTENT)
    if len(_fitContentCache) >= 2048:
        _fitContentCache.clear()
    _fitContentCache[key] = (weakref.ref(style), weakref.ref(result))
    return result


def _pseudoStyle(
    pseudoElement: str,
    matchNode: MatchNode,
    styles: StyleSheet,
    viewport: Size | None,
    environment: Environment | None,
) -> Style:
    matchNodeClasses = " ".join(matchNode.classes)
    return resolveStyleSheet(
        styles,
        matchNodeClasses,
        matchNode.kind,
        matchNode.elementId,
        viewport,
        environment,
        matchNode=matchNode,
        pseudoElement=pseudoElement,
    )


def _autoViewTransition(styles: StyleSheet | None) -> bool:
    """Whether ``@view-transition { navigation: auto }`` opted into transitions."""
    if styles is None:
        return False
    return any(
        str(rule.descriptors.get("navigation", "")).strip().lower() == "auto"
        for rule in getattr(styles, "viewTransitions", ())
    )


def _rootIdentity(element: Element | str) -> Any:
    """Identity used to detect a root replacement (type + key)."""
    if isinstance(element, Element):
        return (element.type, element.key)
    return element


def _cssSeconds(value: Any) -> float | None:
    """A CSS time value in seconds ("300ms", "0.3s", 0.3)."""
    if value is None:
        return None
    if isinstance(value, (int, float)) and not isinstance(value, bool):
        return max(float(value), 0.01)
    match = re.search(r"([\d.]+)\s*(ms|s)", str(value))
    if match is None:
        return None
    seconds = float(match.group(1))
    return max(seconds / 1000 if match.group(2) == "ms" else seconds, 0.01)


_PSEUDO_PROPS = frozenset(
    (
        "hover",
        "active",
        "focus",
        "focus-visible",
        "focus-within",
        "checked",
        "disabled",
        "required",
        "read-only",
        "valid",
        "invalid",
        "placeholder-shown",
    )
)
_MATCH_NODE_DEFAULTS = {
    item.name: item.default
    for item in dataclasses.fields(MatchNode)
    if item.default is not dataclasses.MISSING
}
_MATCH_NODE_FACTORIES = {
    item.name: item.default_factory
    for item in dataclasses.fields(MatchNode)
    if item.default_factory is not dataclasses.MISSING
}


def _newMatchNode(**values: Any) -> MatchNode:
    """``MatchNode(**values)`` without the frozen dataclass's per-field
    ``object.__setattr__``: match nodes are built for every host on every
    render."""
    node = object.__new__(MatchNode)
    state = node.__dict__
    state.update(_MATCH_NODE_DEFAULTS)
    for name, factory in _MATCH_NODE_FACTORIES.items():
        if name not in values:
            state[name] = factory()
    state.update(values)
    return node


def _matchNodeForElement(
    element: Element,
    parent: MatchNode | None = None,
    previousSiblings: tuple[MatchNode, ...] = (),
    siblingCount: int = 1,
    typeCount: int = 1,
    withAttributes: bool = True,
) -> MatchNode:
    props = element.props
    kind = element.type if isinstance(element.type, str) else None
    className = props.get("className")
    classes = frozenset(str(className or "").split())
    rawId = props.get("id")
    elementId = rawId if isinstance(rawId, str) else None
    inputValid: bool | None = None
    if kind == "Input":
        from ruo.validation import validateValue

        value = props.get("value")
        if isinstance(value, str) or props.get("required"):
            inputValid = validateValue(
                str(props.get("type") or "text"),
                str(value or ""),
                required=bool(props.get("required")),
                pattern=props.get("pattern") if isinstance(props.get("pattern"), str) else None,
                minimum=props.get("min"),
                maximum=props.get("max"),
                step=props.get("step"),
                minLength=props.get("minLength"),
                maxLength=props.get("maxLength"),
            )
    attributes = (
        {name: value for name, value in props.items() if name != "key"} if withAttributes else {}
    )
    rawPseudo = props.get("pseudo", props.get("_pseudo", ()))
    pseudo = set(rawPseudo) if isinstance(rawPseudo, (list, tuple, set, frozenset)) else set()
    if isinstance(rawPseudo, str):
        pseudo = set(rawPseudo.split())
    for name in _PSEUDO_PROPS.intersection(props):
        if props[name]:
            pseudo.add(name)
    empty = not any(isinstance(child, (Element, str)) and child != "" for child in element.children)
    return _newMatchNode(
        kind=kind,
        elementId=elementId,
        classes=classes,
        attributes=attributes,
        pseudo=frozenset(str(item) for item in pseudo),
        root=parent is None or kind == "Root" or bool(props.get("root")),
        scope=parent is None or bool(props.get("scope")) or kind == "Root",
        parent=parent,
        previousSiblings=previousSiblings,
        siblingCount=siblingCount,
        typeCount=typeCount,
        empty=empty,
        checked=bool(props.get("checked")) or "checked" in pseudo,
        disabled=bool(props.get("disabled")) or "disabled" in pseudo,
        required=bool(props.get("required")) or "required" in pseudo,
        readOnly=bool(props.get("readOnly") or props.get("read-only")) or "read-only" in pseudo,
        valid=(
            inputValid
            if inputValid is not None
            else False
            if props.get("invalid")
            else True
            if props.get("valid")
            else None
        ),
        placeholderShown=bool(props.get("placeholderShown") or props.get("placeholder-shown")),
        lang=str(props["lang"]) if props.get("lang") is not None else None,
        direction=str(props["dir"]) if props.get("dir") is not None else None,
    )


def _matchScalar(value: Any) -> Any:
    if isinstance(value, (str, int, float, bool)) or value is None:
        return value
    return type(value).__name__


def _matchContentKey(element: Element, withAttributes: bool) -> tuple[Any, ...]:
    """Cheap scalar fingerprint of everything a MatchNode derives from."""
    props = element.props
    className = props.get("className")
    rawId = props.get("id")
    rawPseudo = props.get("pseudo", props.get("_pseudo", ()))
    if isinstance(rawPseudo, str):
        pseudo: Any = rawPseudo
    elif isinstance(rawPseudo, (list, tuple, set, frozenset)):
        pseudo = tuple(sorted(str(item) for item in rawPseudo))
    else:
        pseudo = ()
    flags = tuple(
        bool(props.get(name))
        for name in (
            "hover",
            "active",
            "focus",
            "focus-visible",
            "focus-within",
            "checked",
            "disabled",
            "required",
            "read-only",
            "valid",
            "invalid",
            "placeholder-shown",
            "root",
            "scope",
        )
    )
    attributes: Any = ()
    if withAttributes:
        attributes = tuple(
            sorted(
                ((str(name), _matchScalar(value)) for name, value in props.items()),
                key=lambda pair: pair[0],
            )
        )
    empty = not any(isinstance(child, (Element, str)) and child != "" for child in element.children)
    return (
        element.type if isinstance(element.type, str) else None,
        str(className or ""),
        rawId if isinstance(rawId, str) else None,
        pseudo,
        flags,
        attributes,
        empty,
        str(props.get("lang") or ""),
        str(props.get("dir") or ""),
        str(props.get("readOnly") or props.get("read-only") or ""),
    )


def _cachedMatchNode(
    element: Element,
    matchParent: MatchNode | None,
    hostNode: Any,
    withAttributes: bool,
) -> MatchNode:
    """Build a MatchNode once per unchanged element on a given parent."""
    key = _matchContentKey(element, withAttributes)
    cached: MatchNode | None = hostNode.props.get("_matchNode")
    if (
        cached is not None
        and cached.parent is matchParent
        and hostNode.props.get("_matchKey") == key
    ):
        return cached
    node = _matchNodeForElement(element, matchParent, withAttributes=withAttributes)
    hostNode.props["_matchKey"] = key
    hostNode.props["_matchNode"] = node
    return node


def _withBackendPseudo(matchNode: MatchNode, node: Any) -> MatchNode:
    extra = _pseudoStates.get(id(node), set())
    if not extra:
        return matchNode
    return dataclasses.replace(matchNode, pseudo=matchNode.pseudo | frozenset(extra))


def _injectPseudoEvents(
    props: dict[str, Any],
    node: Any,
    root: Root,
    dynamic: frozenset[str],
) -> dict[str, Any]:
    """Track runtime pseudo-classes only for states the stylesheet uses."""
    if not dynamic:
        return props
    key = id(node)

    if dynamic & {"hover"}:
        originalOnHover = props.get("onHover")

        def onHover(hovered: bool) -> None:
            state = _pseudoStates.setdefault(key, set())
            if hovered:
                state.add("hover")
            else:
                state.discard("hover")
            root.scheduleUpdate(None)
            if callable(originalOnHover):
                originalOnHover(hovered)

        props["onHover"] = onHover

    if dynamic & {"focus", "focus-visible", "focus-within"}:
        originalOnFocus = props.get("onFocus")

        def onFocus(focused: bool | Event) -> None:
            # Backends call this with a bool for the lightweight focus state;
            # the DOM focus family dispatches a FocusEvent through the same
            # prop (see EVENT_PROPS).
            if isinstance(focused, Event):
                active = focused.type in {"focus", "focusin"}
            else:
                active = bool(focused)
            state = _pseudoStates.setdefault(key, set())
            if active:
                state.update({"focus", "focus-visible", "focus-within"})
            else:
                state.difference_update({"focus", "focus-visible", "focus-within"})
            root.scheduleUpdate(None)
            if callable(originalOnFocus):
                originalOnFocus(focused)

        props["onFocus"] = onFocus

    if dynamic & {"active"}:
        originalOnPress = props.get("onPress")

        def onPress() -> None:
            state = _pseudoStates.setdefault(key, set())
            state.add("active")
            root.scheduleUpdate(None)
            try:
                if callable(originalOnPress):
                    originalOnPress()
            finally:
                state.discard("active")
                root.scheduleUpdate(None)

        props["onPress"] = onPress

        def setActive(active: bool) -> None:
            state = _pseudoStates.setdefault(key, set())
            if active:
                state.add("active")
            else:
                state.discard("active")
            root.scheduleUpdate(None)

        originalPointerDown = props.get("onPointerDown")
        if callable(originalPointerDown):

            def onPointerDown(event: Event) -> None:
                setActive(True)
                originalPointerDown(event)

            props["onPointerDown"] = onPointerDown
        for name in ("onPointerUp", "onPointerCancel"):
            original = props.get(name)
            if callable(original):

                def clearActive(event: Event, handler: Any = original) -> None:
                    setActive(False)
                    handler(event)

                props[name] = clearActive
    return props


def _usesPseudoElement(declared: frozenset[str], name: str, classes: frozenset[str]) -> bool:
    """Whether a rule may style ``::name``: declared by the sheet, or through a
    Tailwind variant class such as ``placeholder:text-muted`` on the element."""
    if name in declared:
        return True
    prefix = f"{name}:"
    return any(item.startswith(prefix) for item in classes)


def _generatedPseudoElements(
    pseudoElement: str,
    matchNode: MatchNode,
    root: Root,
) -> Element | None:
    kind = matchNode.kind
    if kind is None:
        return None
    # Generated content only comes from rules naming this pseudo-element.
    if not _usesPseudoElement(
        selectorTraits(root.styles).pseudoElements, pseudoElement, matchNode.classes
    ):
        return None
    pseudoStyle = _pseudoStyle(pseudoElement, matchNode, root.styles, root.size, root.environment)
    content = pseudoContent(
        root.styles,
        matchNode,
        pseudoElement,
        viewport=root.size,
        environment=root.environment,
    )
    if not content:
        return None
    return Element(
        "Text",
        {"style": pseudoStyle, "_generatedPseudo": pseudoElement},
        (content,),
    )


def _counterSystemSymbols(counterStyle: Any, sheet: StyleSheet) -> tuple[list[str], str, str, str]:
    """(symbols, system, prefix, suffix) of a @counter-style definition."""
    descriptors = counterStyle.descriptors
    system = str(descriptors.get("system", "symbolic")).strip().lower()
    rawSymbols = descriptors.get("symbols", "")
    symbols = [
        token.strip().strip("'\"") for token in _splitMarkerSymbols(rawSymbols) if token.strip()
    ]
    prefix = str(descriptors.get("prefix", "")).strip().strip("'\"")
    suffix = str(descriptors.get("suffix", ". ")).strip().strip("'\"") or ". "
    fallback = str(descriptors.get("fallback", "")).strip()
    if not symbols and fallback in sheet.counterStyles:
        return _counterSystemSymbols(sheet.counterStyles[fallback], sheet)
    return symbols, system, prefix, suffix


def _splitMarkerSymbols(value: Any) -> list[str]:
    if not isinstance(value, str):
        return []
    return re.findall(r"'[^']*'|\"[^\"]*\"|\S+", value)


_ROMAN = (
    (1000, "M"),
    (900, "CM"),
    (500, "D"),
    (400, "CD"),
    (100, "C"),
    (90, "XC"),
    (50, "L"),
    (40, "XL"),
    (10, "X"),
    (9, "IX"),
    (5, "V"),
    (4, "IV"),
    (1, "I"),
)


def _roman(value: int) -> str:
    output = ""
    for amount, digits in _ROMAN:
        while value >= amount:
            output += digits
            value -= amount
    return output


def _alpha(value: int) -> str:
    output = ""
    while value > 0:
        value -= 1
        output = chr(ord("a") + value % 26) + output
        value //= 26
    return output


def _markerText(style: Style, sheet: StyleSheet, counter: int = 1) -> str | None:
    """Generated marker text for ``list-style-type``, or ``None``."""
    listStyle = style.listStyleType
    if not listStyle:
        return None
    name = str(listStyle).strip().lower()
    if name == "none":
        return None
    if name in sheet.counterStyles:
        symbols, system, prefix, suffix = _counterSystemSymbols(sheet.counterStyles[name], sheet)
        if not symbols:
            return None
        if system.startswith("cyclic"):
            symbol = symbols[(counter - 1) % len(symbols)]
        elif system.startswith("numeric") and len(symbols) >= 2:
            base = len(symbols)
            value = counter
            digits = ""
            while value:
                value, remainder = divmod(value, base)
                digits = symbols[remainder] + digits
            symbol = digits or symbols[0]
        elif system.startswith("alphabetic") and symbols:
            base = len(symbols)
            value = counter
            digits = ""
            while value:
                value, remainder = divmod(value - 1, base)
                digits = symbols[remainder] + digits
            symbol = digits or symbols[0]
        else:
            symbol = symbols[(counter - 1) % len(symbols)]
        return f"{prefix}{symbol}{suffix}"
    if name == "disc":
        return "• "
    if name == "circle":
        return "◦ "
    if name == "square":
        return "▪ "
    if name == "decimal":
        return f"{counter}. "
    if name == "decimal-leading-zero":
        return f"{counter:02d}. "
    if name in ("lower-roman", "upper-roman"):
        text = _roman(counter)
        return f"{(text.lower() if name == 'lower-roman' else text)}. "
    if name in ("lower-alpha", "upper-alpha", "lower-latin", "upper-latin"):
        text = _alpha(counter)
        return f"{(text if name.startswith('lower') else text.upper())}. "
    if name == "disclosure-open":
        return "▾ "
    if name == "disclosure-closed":
        return "▸ "
    return None


def _childrenWithGeneratedPseudo(
    children: tuple[Element | str, ...],
    matchNode: MatchNode,
    root: Root,
    style: Style | None = None,
) -> tuple[Element | str, ...]:
    if matchNode.attributes.get("_generatedPseudo"):
        # A generated pseudo-element must not generate its own pseudos.
        return children
    before = _generatedPseudoElements("before", matchNode, root)
    marker = _generatedPseudoElements("marker", matchNode, root)
    if marker is None and style is not None:
        markerText = _markerText(style, root.styles)
        if markerText is not None:
            markerStyle = _pseudoStyle(
                "marker", matchNode, root.styles, root.size, root.environment
            )
            marker = Element(
                "Text",
                {"style": markerStyle, "_generatedPseudo": "marker"},
                (markerText,),
            )
    after = _generatedPseudoElements("after", matchNode, root)
    if before is None and marker is None and after is None:
        return children
    return (
        *((before,) if before is not None else ()),
        *((marker,) if marker is not None else ()),
        *children,
        *((after,) if after is not None else ()),
    )


_CONTAINER_UNIT = re.compile(r"(-?[\d.]+)\s*(cqw|cqh|cqi|cqb|cqmin|cqmax)\b", re.IGNORECASE)


_FONT_FEATURE_FUNCTIONS: dict[str, Callable[[str], str]] = {
    "styleset": lambda value: f'"ss{int(float(value.split()[0])):02d}" 1',
    "stylistic": lambda value: f'"salt" {value.split()[0]}',
    "character-variant": lambda value: f'"cv{int(float(value.split()[0])):02d}" 1',
    "swash": lambda value: f'"swsh" {value.split()[0]}',
    "ornaments": lambda value: f'"ornm" {value.split()[0]}',
    "annotation": lambda value: f'"anot" {value.split()[0]}',
}


def _resolveFontFeatureValues(style: Style, values: Mapping[str, Any]) -> str | None:
    """Turn ``font-variant-alternates`` into OpenType feature settings."""
    family = (style.fontFamily or "").split(",")[0].strip().strip("'\"")
    familyValues = values.get(family.lower())
    if not familyValues:
        return style.fontFeatureSettings
    result = style.fontFeatureSettings or ""
    for match in re.finditer(
        r"(styleset|stylistic|character-variant|swash|ornaments|annotation)\(([^)]*)\)",
        style.fontVariantAlternates or "",
        re.IGNORECASE,
    ):
        kind = match.group(1).lower()
        for name in (part.strip() for part in match.group(2).split(",")):
            raw = familyValues.get(kind, {}).get(name)
            if raw is None:
                continue
            rendered = _FONT_FEATURE_FUNCTIONS[kind](raw)
            if rendered not in result:
                result = f"{result} {rendered}".strip()
    return result


_containerUnitStyles: dict[int, tuple[weakref.ref[Style], bool]] = {}


def _propsUseContainerUnits(props: Mapping[str, Any]) -> bool:
    """Whether host props use container units; child elements are skipped,
    since each child is checked with its own props."""
    for name, value in props.items():
        if name != "children" and value is not None and _containsContainerUnits(value):
            return True
    return False


def _containsContainerUnits(value: Any) -> bool:
    """Whether a prop value uses CSS container query units."""
    kind = type(value)
    if kind is str:
        # Every container unit contains a "q": skip the regex otherwise.
        return ("q" in value or "Q" in value) and _CONTAINER_UNIT.search(value) is not None
    if kind is dict:
        return any(item is not None and _containsContainerUnits(item) for item in value.values())
    if kind is int or kind is float or kind is bool or value is None or callable(value):
        return False
    if isinstance(value, str):
        return _CONTAINER_UNIT.search(value) is not None
    if isinstance(value, Style):
        cached = _containerUnitStyles.get(id(value))
        if cached is not None and cached[0]() is value:
            return cached[1]
        found = any(
            _containsContainerUnits(item) for item in vars(value).values() if item is not None
        )
        if len(_containerUnitStyles) >= _CACHE_LIMIT:
            _containerUnitStyles.clear()
        _containerUnitStyles[id(value)] = (weakref.ref(value), found)
        return found
    if isinstance(value, Mapping):
        return any(_containsContainerUnits(item) for item in value.values())
    if isinstance(value, (list, tuple)):
        return any(_containsContainerUnits(item) for item in value)
    return False


def _resolveContainerUnits(value: Any, size: Size) -> Any:
    """Substitute ``cq*`` units against the nearest container size."""
    if isinstance(value, str):

        def replace(match: re.Match[str]) -> str:
            number = float(match.group(1))
            unit = match.group(2).lower()
            if unit == "cqw" or unit == "cqi":
                length = size.width * number / 100
            elif unit == "cqh" or unit == "cqb":
                length = size.height * number / 100
            elif unit == "cqmin":
                length = min(size.width, size.height) * number / 100
            else:
                length = max(size.width, size.height) * number / 100
            return f"{length:g}px"

        return _CONTAINER_UNIT.sub(replace, value)
    if isinstance(value, Style):
        changes = {
            item.name: _resolveContainerUnits(getattr(value, item.name), size)
            for item in dataclasses.fields(value)
            if _containsContainerUnits(getattr(value, item.name))
        }
        return replaceStyle(value, **changes) if changes else value
    if isinstance(value, Mapping):
        return {name: _resolveContainerUnits(item, size) for name, item in value.items()}
    if isinstance(value, tuple):
        return tuple(_resolveContainerUnits(item, size) for item in value)
    if isinstance(value, list):
        return [_resolveContainerUnits(item, size) for item in value]
    return value


def _hostInputs(
    motionElement: Element, element: Element, parentNode: Any, root: Root, nodeMatch: MatchNode
) -> tuple[Any, ...] | None:
    """Everything ``_hostProps`` depends on, or None when it reads more.

    Container queries and container units read ancestor frames, and motion
    props change over time, so those elements are always recomputed.
    """
    if motionElement is not element:
        return None
    styles = root.styles
    if styles is not None and hasContainerQueries(styles):
        return None
    props = element.props
    if _propsUseContainerUnits(props):
        return None
    parentProps = getattr(parentNode, "props", None)
    parentStyle = parentVariables = None
    if isinstance(parentProps, Mapping):
        parentStyle = parentProps.get("style")
        parentVariables = parentProps.get("_variables")
    return (
        props,
        parentStyle,
        parentVariables,
        _matchNodeKey(nodeMatch) if styles is not None else None,
        styles,
        root.size,
        root.environment,
    )


def _sameHostInputs(previous: tuple[Any, ...], current: tuple[Any, ...]) -> bool:
    # Parent style, variables, the interned selector key and the sheet are
    # compared by identity: an equal but rebuilt object is a (rare) miss.
    return (
        previous[1] is current[1]
        and previous[2] is current[2]
        and previous[3] is current[3]
        and previous[4] is current[4]
        and previous[5] == current[5]
        and previous[6] == current[6]
        and previous[0] == current[0]
    )


def _hostProps(
    element: Element,
    parentNode: Any = None,
    styles: StyleSheet | None = None,
    viewport: Size | None = None,
    environment: Environment | None = None,
    matchNode: MatchNode | None = None,
) -> Mapping[str, Any]:
    props = {name: value for name, value in element.props.items() if name != "key"}
    kind = element.type if isinstance(element.type, str) else None
    rawId = props.get("id")
    elementId = rawId if isinstance(rawId, str) else None
    container = None
    containerNames: set[str] = set()
    usesContainerUnits = _propsUseContainerUnits(props)
    if styles is not None and (hasContainerQueries(styles) or usesContainerUnits):
        ancestor = parentNode
        while ancestor is not None:
            ancestorProps = getattr(ancestor, "props", None)
            if isinstance(ancestorProps, Mapping):
                ancestorStyle = ancestorProps.get("style")
                if (
                    isinstance(ancestorStyle, Style)
                    and ancestorStyle.containerType
                    and ancestorStyle.containerType != "normal"
                ):
                    ancestorFrame = getattr(ancestor, "frame", None)
                    if ancestorFrame is not None:
                        container = Size(ancestorFrame.width, ancestorFrame.height)
                    names = ancestorStyle.containerName
                    if isinstance(names, str):
                        containerNames = {name.strip() for name in names.split(",") if name.strip()}
                    break
            ancestor = getattr(ancestor, "parent", None)
    if usesContainerUnits and container is not None:
        props = _resolveContainerUnits(props, container)
    traits = selectorTraits(styles) if styles is not None else None
    resolvedMatchNode = matchNode or _matchNodeForElement(
        element, withAttributes=traits.attributes if traits is not None else True
    )
    parentStyle = None
    parentVariables: dict[str, str] = {}
    parentProps = getattr(parentNode, "props", None)
    if isinstance(parentProps, Mapping):
        candidate = parentProps.get("style")
        if isinstance(candidate, Style):
            parentStyle = candidate
        rawVariables = parentProps.get("_variables")
        if isinstance(rawVariables, Mapping):
            parentVariables = {str(name): str(value) for name, value in rawVariables.items()}
    if styles is not None:
        style, variables = _elementStyle(
            props,
            styles,
            kind,
            elementId,
            viewport,
            environment,
            container,
            frozenset(containerNames),
            matchNode=resolvedMatchNode,
            inheritedVariables=parentVariables,
        )
        startingStyle: Style | None = None
        if styles.startingRules:
            startingStyle, _ = _elementStyle(
                props,
                styles,
                kind,
                elementId,
                viewport,
                environment,
                container,
                frozenset(containerNames),
                matchNode=resolvedMatchNode,
                includeStarting=True,
                inheritedVariables=parentVariables,
            )
        if variables:
            props["_variables"] = dict(variables)
    else:
        style = styleFromMapping(props)
        startingStyle = None
    if style is not None:
        props["style"] = _inheritStyle(style, parentStyle)
    elif parentStyle is not None:
        props["style"] = _inheritStyle(Style(), parentStyle)

    rawInline = element.props.get("style")
    if isinstance(rawInline, Style):
        # The element's own inline style, before the CSS cascade: the web
        # backend inlines only this and lets the browser apply the classes.
        props["_inline"] = rawInline
    elif isinstance(rawInline, Mapping):
        props["_inline"] = styleFromMapping({"style": rawInline})

    finalStyle = props.get("style")
    if (
        styles is not None
        and isinstance(finalStyle, Style)
        and isinstance(finalStyle.fontVariantAlternates, str)
        and styles.fontFeatureValues
    ):
        features = _resolveFontFeatureValues(finalStyle, styles.fontFeatureValues)
        if features:
            props["style"] = replaceStyle(finalStyle, fontFeatureSettings=features)

    finalStyle = props.get("style")
    if (
        styles is not None
        and isinstance(finalStyle, Style)
        and isinstance(finalStyle.positionTryFallbacks, str)
    ):
        fallbackNames = re.findall(r"--[\w-]+", finalStyle.positionTryFallbacks)
        resolvedFallbacks = tuple(
            candidate
            for name in fallbackNames
            if name in styles.positionTries
            and (candidate := styleFromMapping(dict(styles.positionTries[name].declarations)))
            is not None
        )
        if resolvedFallbacks:
            props["style"] = replaceStyle(finalStyle, positionTryStyles=resolvedFallbacks)

    finalStyle = props.get("style")
    if (
        styles is not None
        and isinstance(finalStyle, Style)
        and isinstance(finalStyle.animationTimeline, str)
        and finalStyle.animationTimeline.strip().startswith("--")
    ):
        timelineName = finalStyle.animationTimeline.strip()
        timeline = styles.scrollTimelines.get(timelineName) or styles.viewTimelines.get(
            timelineName
        )
        if timeline is not None:
            descriptors = timeline.descriptors
            orientation = str(descriptors.get("orientation", "block")).lower()
            axis = "x" if orientation in ("inline", "horizontal", "x") else "y"
            source = str(descriptors.get("source", ""))
            sourceMatch = re.search(r"selector\(\s*#([\w-]+)\s*\)", source)
            suffix = f":{sourceMatch.group(1)}" if sourceMatch else ""
            function = "view" if timeline.kind == "view" else "scroll"
            changes: dict[str, Any] = {"animationTimeline": f"{function}({axis}{suffix})"}
            offsets = descriptors.get("scroll-offsets") or descriptors.get("range")
            if isinstance(offsets, str) and not (
                finalStyle.animationRangeStart or finalStyle.animationRangeEnd
            ):
                parts = offsets.split()
                if parts:
                    changes["animationRangeStart"] = parts[0]
                    changes["animationRangeEnd"] = parts[1] if len(parts) > 1 else "100%"
            props["style"] = replaceStyle(finalStyle, **changes)

    if startingStyle is not None and startingStyle is not emptyStyle():
        inheritedStarting = _inheritStyle(startingStyle, parentStyle)
        if inheritedStarting != props.get("style"):
            props["_startingStyle"] = inheritedStarting

    if styles is not None:
        matchNode = matchNode or _matchNodeForElement(element)
        traits = selectorTraits(styles)
        for name in (
            "placeholder",
            "selection",
            "marker",
            "first-line",
            "first-letter",
        ):
            if not _usesPseudoElement(traits.pseudoElements, name, matchNode.classes):
                continue
            pseudoStyle = _pseudoStyle(name, matchNode, styles, viewport, environment)
            if pseudoStyle is not emptyStyle():
                parts = name.split("-")
                propName = parts[0] + "".join(part.capitalize() for part in parts[1:])
                props[f"_{propName}Style"] = pseudoStyle
    return props


def _componentId(componentType: Any) -> str:
    """Stable identity of a component across module reloads."""
    if isinstance(componentType, Component):
        return componentType.id
    module = getattr(componentType, "__module__", "")
    name = getattr(componentType, "__qualname__", None) or repr(componentType)
    return f"{module}.{name}"


def _componentMatchParent(instance: ComponentInstance) -> MatchNode | None:
    """Where a component's output sits for CSS matching.

    Components are transparent to selectors, like in the DOM: their host
    output matches against the component's own parent, so ``:root``, its
    custom properties and ``a > b`` work through any number of components,
    providers and layouts.
    """
    node = instance.matchNode
    return node.parent if node is not None else None


def _codeChanged(old: Any, new: Any) -> bool:
    """Whether a reloaded component's code differs from the mounted one.

    Inline closures re-created on each render share their code object, so
    only an edit (a hot reload) counts as a change.
    """
    oldCode = getattr(getattr(old, "fn", old), "__code__", None)
    newCode = getattr(getattr(new, "fn", new), "__code__", None)
    return oldCode is not None and newCode is not None and oldCode != newCode


def _sameComponent(old: Any, new: Any) -> bool:
    """Match components across module reloads by their stable identity."""
    return old is new or _componentId(old) == _componentId(new)


def _instanceKey(instance: Instance) -> str | int | None:
    if isinstance(instance, (HostInstance, ComponentInstance)):
        return instance.key
    return None


def _nodes(instance: Instance) -> list[Any]:
    if isinstance(instance, (HostInstance, TextInstance)):
        return [instance.node]
    if _isSuspenseComponent(instance.component):
        children = (
            instance.suspenseFallbackMounted
            if instance.suspenseShowingFallback
            else instance.mounted
        )
    else:
        children = instance.mounted
    return [node for child in children for node in _nodes(child)]


def _iterInstances(instance: Instance) -> Iterator[Instance]:
    """Walk an instance tree, including Suspense fallback output."""
    yield instance
    if isinstance(instance, ComponentInstance):
        for child in instance.mounted:
            yield from _iterInstances(child)
        for child in instance.suspenseFallbackMounted:
            yield from _iterInstances(child)
    elif isinstance(instance, HostInstance):
        for child in instance.mounted:
            yield from _iterInstances(child)


def _unmount(instance: Instance, root: Root) -> None:
    if isinstance(instance, ComponentInstance):
        instance.alive = False
        root._dirtyComponents.pop(id(instance), None)
        _settleSuspensePending(instance)
        retainedChildren = list(instance.mounted)
        if _isSuspenseComponent(instance.component):
            retainedChildren.extend(instance.suspenseFallbackMounted)
            instance.suspenseFallbackMounted = []
        for child in retainedChildren:
            _unmount(child, root)
        instance.mounted = []
        instance.suspenseShowingFallback = False
        for hook in instance.hooks:
            if isinstance(hook, _EffectHook) and hook.cleanup is not None:
                hook.cleanup()
                hook.cleanup = None
            elif isinstance(hook, _StoreHook):
                hook.store._unsubscribe(hook.subscription)
            elif isinstance(hook, _MotionValueHook):
                hook.value.destroy()
            elif isinstance(hook, _DerivedMotionHook):
                hook.unsubscribe()
                hook.output.destroy()
            elif isinstance(hook, (_AnimationHook, _ScrollHook)):
                hook.unsubscribe()
        # Drop the hook state so the component's closures can be collected.
        instance.hooks = []
        return
    if isinstance(instance, HostInstance):
        exitStyle = instance.props.get("_exitStyle")
        if isinstance(exitStyle, Style) and not instance.exiting:
            # Keep the node mounted for its exit animation, then remove it.
            instance.exiting = True
            updated = {**instance.props, "style": exitStyle}
            root.host.updateInstance(instance.node, updated, instance.props)
            instance.props = updated
            rawDuration = updated.get("_exitDuration", 0.2)
            duration = (
                max(float(rawDuration), 0.0) if isinstance(rawDuration, (int, float)) else 0.2
            )
            tracker = updated.get("_exitTracker")
            if isinstance(tracker, _ExitTracker):
                tracker.pending += 1

            def finish() -> None:
                _unmount(instance, root)
                if isinstance(tracker, _ExitTracker):
                    tracker.pending = max(tracker.pending - 1, 0)
                    if tracker.pending == 0 and callable(tracker.callback):
                        tracker.callback()

            root.after(duration, finish)
            return
        for child in list(instance.mounted):
            _unmount(child, root)
        instance.mounted = []
        root.syncListeners(instance.node, {})
    _removeChildSafe(root, instance.parent, instance.node)


def _reconcile(
    parentNode: Any,
    parentKind: str | None,
    instance: Instance | None,
    element: Element | str,
    root: Root,
    matchParent: MatchNode | None = None,
    matchNode: MatchNode | None = None,
) -> Instance:
    if isinstance(element, str):
        if parentKind not in {"Text", "Button", "Link"}:
            raise TypeError("text children must be inside <Text>, <Button> or <Link>")
        if isinstance(instance, TextInstance):
            if instance.text != element:
                root.host.updateText(instance.node, element)
                instance.text = element
            return instance
        if instance is not None:
            _unmount(instance, root)
        node = root.host.createText(element)
        root.host.appendChild(parentNode, node)
        return TextInstance(node, element, parentNode)

    key = element.key

    if isinstance(element.type, Component) or callable(element.type):
        if (
            isinstance(instance, ComponentInstance)
            and instance.key == key
            and _sameComponent(instance.component, element.type)
        ):
            refreshing = instance.component is not element.type and _codeChanged(
                instance.component, element.type
            )
            instance.component = element.type
            instance.props = element.props
            instance.children = element.children
            instance.parent = _currentOwner
            instance.matchNode = matchNode
            instance.refreshing = refreshing
            try:
                _renderComponent(instance, _contextStack)
            finally:
                instance.refreshing = False
            return instance
        if instance is not None:
            _unmount(instance, root)
        return _mountComponent(parentNode, parentKind, element, root, matchNode=matchNode)

    if isinstance(instance, HostInstance) and instance.kind == element.type and instance.key == key:
        motionElement = _applyAnimate(element, root, instance, mounted=False)
        nodeMatch = matchNode or _cachedMatchNode(
            element, matchParent, instance.node, selectorTraits(root.styles).attributes
        )
        nodeMatch = _withBackendPseudo(nodeMatch, instance.node)
        inputs = _hostInputs(motionElement, element, parentNode, root, nodeMatch)
        previous = instance.hostInputs
        if inputs is not None and previous is not None and _sameHostInputs(previous, inputs):
            # Same props, parent style, selector context and viewport: the
            # resolved props are the ones already applied to the host node.
            props = dict(instance.props)
        else:
            props = dict(
                _hostProps(
                    motionElement,
                    parentNode,
                    root.styles,
                    root.size,
                    root.environment,
                    matchNode=nodeMatch,
                )
            )
            props = _injectPseudoEvents(
                props, instance.node, root, dynamicPseudoClasses(root.styles)
            )
            root.syncListeners(instance.node, props)
            # @starting-style only participates in the first style of a mounted node.
            props.pop("_startingStyle", None)
            root.host.updateInstance(instance.node, props, instance.props)
            instance.props = props
        instance.hostInputs = inputs
        styleProp = props.get("style")
        renderedChildren = _childrenWithGeneratedPseudo(
            element.children,
            nodeMatch,
            root,
            styleProp if isinstance(styleProp, Style) else None,
        )
        instance.mounted = _reconcileChildren(
            instance.node,
            instance.kind,
            instance.mounted,
            renderedChildren,
            root,
            matchParent=nodeMatch,
            matchElements=element.children,
        )
        return instance

    if instance is not None:
        _unmount(instance, root)
    return _mountHost(parentNode, element, root, matchParent=matchParent, matchNode=matchNode)


def _mountHost(
    parentNode: Any,
    element: Element,
    root: Root,
    matchParent: MatchNode | None = None,
    matchNode: MatchNode | None = None,
) -> HostInstance:
    if not isinstance(element.type, str):
        raise TypeError("expected a host component")
    kind = element.type
    motionElement = _applyAnimate(element, root, None, mounted=True)
    nodeMatch = matchNode or _matchNodeForElement(
        element,
        matchParent,
        withAttributes=root.styles is None or selectorTraits(root.styles).attributes,
    )
    props = _hostProps(
        motionElement,
        parentNode,
        root.styles,
        root.size,
        root.environment,
        matchNode=nodeMatch,
    )
    node = root.host.createInstance(kind, props)
    root.host.appendChild(parentNode, node)
    interactive = _injectPseudoEvents(dict(props), node, root, dynamicPseudoClasses(root.styles))
    root.syncListeners(node, interactive)
    startingStyle = interactive.get("_startingStyle")
    previousProps: Mapping[str, Any] = (
        {**props, "style": startingStyle} if startingStyle is not None else props
    )
    root.host.updateInstance(node, interactive, previousProps)
    instance = HostInstance(kind, node, interactive, parentNode, element.key)
    if "_startingStyle" not in interactive:
        # A mounted @starting-style must be dropped by the next update.
        instance.hostInputs = _hostInputs(
            motionElement, element, parentNode, root, _withBackendPseudo(nodeMatch, node)
        )
    styleProp = interactive.get("style")
    renderedChildren = _childrenWithGeneratedPseudo(
        element.children,
        nodeMatch,
        root,
        styleProp if isinstance(styleProp, Style) else None,
    )
    instance.mounted = _reconcileChildren(
        node,
        kind,
        [],
        renderedChildren,
        root,
        matchParent=nodeMatch,
        matchElements=element.children,
    )
    return instance


def _mountComponent(
    parentNode: Any,
    parentKind: str | None,
    element: Element,
    root: Root,
    matchNode: MatchNode | None = None,
) -> ComponentInstance:
    if not (isinstance(element.type, Component) or callable(element.type)):
        raise TypeError("expected a component")
    instance = ComponentInstance(
        element.type,
        element.props,
        element.children,
        root,
        parentNode,
        parentKind,
        element.key,
        matchNode=matchNode,
    )
    instance.parent = _currentOwner
    _renderComponent(instance, _contextStack)
    return instance


def _renderComponent(
    instance: ComponentInstance,
    environment: Mapping[Context[Any], Any] | None = None,
) -> None:
    global _currentComponent
    instance.root._dirtyComponents.pop(id(instance), None)
    if _isSuspenseComponent(instance.component) and instance.suspenseSyncOnly:
        instance.suspenseSyncOnly = False
        _syncSuspenseDisplay(instance, instance.root)
        return
    instance.hookIndex = 0
    previous = _currentComponent
    savedContexts = _contextStack.copy()
    _currentComponent = instance
    try:
        # A top-down render passes the ancestors' live environment; a targeted
        # render (environment is None) restores this instance's snapshot.
        inherited = dict(instance.contexts if environment is None else environment)
        _contextStack.clear()
        _contextStack.update(inherited)
        instance.contexts = dict(inherited)
        excluded = (
            {"key"}
            if _isSuspenseComponent(instance.component)
            or _isErrorBoundaryComponent(instance.component)
            else {"key", "fallback"}
        )
        props = {name: value for name, value in instance.props.items() if name not in excluded}
        if instance.children:
            props["children"] = instance.children
        function = (
            instance.component.fn
            if isinstance(instance.component, Component)
            else instance.component
        )
        motionProps = {name: props[name] for name in _MOTION_PROP_NAMES if name in props}
        instance.motionProps = motionProps
        if motionProps:
            accepted = _acceptedMotionProps(function)
            if accepted != set(motionProps):
                # The component does not declare these props: the runtime
                # applies them to its output instead of raising TypeError.
                props = {
                    name: value
                    for name, value in props.items()
                    if name not in motionProps or name in accepted
                }
        output = function(**props)
        _applyComponentOutput(instance, output)
        if not _isSuspenseComponent(instance.component):
            hiddenBoundaries = [
                boundary
                for boundary in _findSuspenseBoundaries(instance)
                if boundary.suspenseShowingFallback
            ]
            if hiddenBoundaries:
                # A retained child re-rendered while its boundary shows the
                # fallback: keep its fresh output offscreen until it resolves.
                _removeInstanceNodes([instance], instance.hostParent, instance.root)
    except Exception as error:
        if _handleRenderError(instance, error):
            return
        raise
    finally:
        _contextStack.clear()
        _contextStack.update(savedContexts)
        _currentComponent = previous


def _applyComponentOutput(instance: ComponentInstance, output: Any) -> None:
    """Mount a component's output, awaiting it first when it is a coroutine."""
    global _currentOwner
    savedContexts = _contextStack.copy()
    previousOwner = _currentOwner
    _currentOwner = instance
    try:
        # Children may be mounted now (sync output) or after an await; the
        # instance's snapshot is what keeps context values available then.
        _contextStack.clear()
        _contextStack.update(instance.contexts)
        provider = getattr(instance.component, "context", None)
        if provider is not None:
            _contextStack[provider] = instance.props.get("value", provider.default)
        if _isSuspenseComponent(instance.component):
            _applySuspenseOutput(instance, output)
            return
        if instance.motionProps and not inspect.isawaitable(output):
            output = _withDefaultMotion(output, instance.motionProps)
        if inspect.isawaitable(output):
            if _findSuspenseBoundaries(instance):
                _registerSuspensePending(instance)
                _resolveComponent(instance, output)
                return
            if not instance.mounted:
                # First render while pending: show the declared skeleton.
                fallback = instance.props.get("fallback")
                if callable(fallback):
                    fallback = fallback()
                if fallback is not None:
                    instance.mounted = _reconcileChildren(
                        instance.hostParent,
                        instance.hostParentKind,
                        instance.mounted,
                        normalizeChildren(fallback),
                        instance.root,
                        matchParent=_componentMatchParent(instance),
                    )
            _resolveComponent(instance, output)
            return
        children = normalizeChildren(output)
        instance.mounted = _reconcileChildren(
            instance.hostParent,
            instance.hostParentKind,
            instance.mounted,
            children,
            instance.root,
            matchParent=_componentMatchParent(instance),
        )
    finally:
        _currentOwner = previousOwner
        _contextStack.clear()
        _contextStack.update(savedContexts)


def _resolveComponent(instance: ComponentInstance, awaitable: Any) -> None:
    """Await an async component's output and render it once resolved.

    The awaitable runs off the UI thread when ``Root.post`` is set (the
    backend's thread-safe way back to the main loop), on the running asyncio
    loop when there is one, or inline otherwise. Until it resolves the
    component keeps its previous output, which acts as its fallback.
    """
    import asyncio
    import threading

    root = instance.root
    instance.generation += 1
    generation = instance.generation

    async def wait() -> Any:
        return await awaitable

    def deliver(result: Any) -> None:
        if not instance.alive or instance.generation != generation:
            return
        try:
            _applyComponentOutput(instance, result)
            hiddenBoundaries = [
                boundary
                for boundary in _findSuspenseBoundaries(instance)
                if boundary.suspenseShowingFallback
            ]
            if hiddenBoundaries:
                _removeInstanceNodes([instance], instance.hostParent, root)
        except Exception as error:
            if not _handleRenderError(instance, error):
                import traceback

                traceback.print_exception(type(error), error, error.__traceback__)
        finally:
            _settleSuspensePending(instance)

    def fail(error: BaseException) -> None:
        if not instance.alive or instance.generation != generation:
            return
        import traceback

        if not (isinstance(error, Exception) and _handleRenderError(instance, error)):
            traceback.print_exception(type(error), error, error.__traceback__)
        _settleSuspensePending(instance)

    def post(callback: Callable[[], None]) -> None:
        hook = root.post
        if hook is not None:
            hook(callback)
        else:
            callback()

    try:
        loop: Any = asyncio.get_running_loop()
    except RuntimeError:
        loop = None
    if loop is not None:
        task = loop.create_task(wait())

        def finished(done: Any) -> None:
            if done.cancelled():
                return
            error = done.exception()
            if error is not None:
                post(lambda: fail(error))
            else:
                result = done.result()
                post(lambda: deliver(result))

        task.add_done_callback(finished)
        return
    if root.post is None:
        # No way back to the UI thread: resolve inline (blocking but safe).
        try:
            deliver(asyncio.run(wait()))
        except BaseException as error:
            fail(error)
        return

    def work() -> None:
        try:
            result = asyncio.run(wait())
        except BaseException as error:
            failed = error
            post(lambda: fail(failed))
            return
        post(lambda: deliver(result))

    threading.Thread(target=work, name="ruo-async-component", daemon=True).start()


def _reconcileChildren(
    parentNode: Any,
    parentKind: str | None,
    old: list[Instance],
    elements: tuple[Element | str, ...],
    root: Root,
    matchParent: MatchNode | None = None,
    matchElements: tuple[Element | str, ...] | None = None,
) -> list[Instance]:
    keyed: dict[str | int, Instance] = {}
    unkeyed: list[Instance] = []
    oldIndex: dict[int, int] = {}
    matchSource = matchElements if matchElements is not None else elements
    elementItems = [item for item in matchSource if isinstance(item, Element)]
    siblingCount = len(elementItems)
    typeTotals: dict[str, int] = {}
    for item in elementItems:
        itemKind = item.type.lower() if isinstance(item.type, str) else ""
        typeTotals[itemKind] = typeTotals.get(itemKind, 0) + 1
    matchNodes: dict[int, MatchNode] = {}
    precedingMatchSiblings: list[MatchNode] = []
    # Attribute selectors are the only reason to copy props into match nodes.
    withAttributes = root.styles is None or selectorTraits(root.styles).attributes
    for item in elementItems:
        itemKind = item.type.lower() if isinstance(item.type, str) else ""
        matchNode = _matchNodeForElement(
            item,
            matchParent,
            tuple(precedingMatchSiblings),
            siblingCount=siblingCount,
            typeCount=typeTotals.get(itemKind, 1),
            withAttributes=withAttributes,
        )
        matchNodes[id(item)] = matchNode
        precedingMatchSiblings.append(matchNode)
    orderedMatchNodes = [matchNodes[id(item)] for item in elementItems]
    updatedMatchNodes = list(orderedMatchNodes)
    # Only ``:has(+ x)`` / ``:has(~ x)`` look at following siblings; linking
    # them costs O(n²) per parent, so skip it for sheets without ``:has``.
    usesHas = root.styles is not None and "has" in selectorTraits(root.styles).pseudoClasses
    for index in range(len(orderedMatchNodes) - 1 if usesHas else -1, -1, -1):
        following = tuple(updatedMatchNodes[index + 1 :])
        updatedMatchNodes[index] = dataclasses.replace(
            orderedMatchNodes[index], followingSiblings=following
        )
    for elementItem, updated in zip(elementItems, updatedMatchNodes, strict=True):
        matchNodes[id(elementItem)] = updated
    for index, instance in enumerate(old):
        oldIndex[id(instance)] = index
        key = _instanceKey(instance)
        if key is None:
            unkeyed.append(instance)
        else:
            keyed[key] = instance

    nextUnkeyed = 0
    result: list[Instance] = []
    for element in elements:
        key = element.key if isinstance(element, Element) else None
        match: Instance | None
        if key is not None:
            match = keyed.pop(key, None)
        elif nextUnkeyed < len(unkeyed):
            match = unkeyed[nextUnkeyed]
            nextUnkeyed += 1
        else:
            match = None
        result.append(
            _reconcile(
                parentNode,
                parentKind,
                match,
                element,
                root,
                matchParent=matchParent,
                matchNode=matchNodes.get(id(element)) if isinstance(element, Element) else None,
            )
        )

    for leftover in keyed.values():
        _unmount(leftover, root)
    for leftover in unkeyed[nextUnkeyed:]:
        _unmount(leftover, root)

    _placeChildren(parentNode, oldIndex, result, root)
    return result


def _placeChildren(
    parentNode: Any,
    oldIndex: Mapping[int, int],
    instances: Sequence[Instance],
    root: Root,
) -> None:
    """Reorder children only when the new order is not a prefix-preserving one."""
    seenNew = False
    last = -1
    for instance in instances:
        index = oldIndex.get(id(instance))
        if index is None:
            seenNew = True
        elif seenNew or index < last:
            break
        else:
            last = index
    else:
        return

    for instance in instances:
        for node in _nodes(instance):
            root.host.appendChild(parentNode, node)


_mergeCache: dict[tuple[int, int], tuple[_StyleRef, _StyleRef, _StyleRef]] = {}


def _mergeStyle(base: Style, over: Style) -> Style:
    """``mergeStyles`` memoized on the two source styles' identity."""
    key = (id(base), id(over))
    hit = _mergeCache.get(key)
    if hit is not None and hit[0]() is base and hit[1]() is over:
        cachedResult = hit[2]()
        if cachedResult is not None:
            return cachedResult
    result = mergeStyles(base, over)
    if len(_mergeCache) >= _CACHE_LIMIT:
        _mergeCache.clear()
    _mergeCache[key] = (weakref.ref(base), weakref.ref(over), weakref.ref(result))
    return result


def _elementStyle(
    props: Mapping[str, Any],
    styles: StyleSheet,
    kind: str | None = None,
    elementId: str | None = None,
    viewport: Size | None = None,
    environment: Environment | None = None,
    container: Size | None = None,
    containerNames: frozenset[str] = frozenset(),
    matchNode: MatchNode | None = None,
    includeStarting: bool = False,
    inheritedVariables: Mapping[str, str] | None = None,
) -> tuple[Style | None, dict[str, str]]:
    className = props.get("className")
    resolved, variables = resolveStyleAndVariables(
        styles,
        className if isinstance(className, str) else None,
        kind,
        elementId,
        viewport,
        environment,
        container,
        containerNames,
        matchNode=matchNode,
        includeStarting=includeStarting,
        inheritedVariables=inheritedVariables,
    )
    style = styleFromMapping(props)
    if style is not None:
        if resolved is emptyStyle():
            return style, variables
        return _mergeStyle(resolved, style), variables
    if resolved is emptyStyle():
        return None, variables
    return resolved, variables


def _iterBoxes(box: Box) -> Iterable[Box]:
    yield box
    for child in box.children:
        yield from _iterBoxes(child)


def _sameBoxes(first: Sequence[Box], second: Sequence[Box]) -> bool:
    return len(first) == len(second) and all(a is b for a, b in zip(first, second, strict=True))


def _collect(
    instance: Instance,
    previous: Mapping[int, Box] | None = None,
    host: Any = None,
) -> tuple[list[Box], dict[int, Any], dict[int, Box]]:
    nodes: dict[int, Any] = {}
    current: dict[int, Box] = {}
    cachedBoxes = previous or {}

    def reuse(item: Instance, style: Style, text: str | None, children: list[Box]) -> Box:
        cached = cachedBoxes.get(id(item))
        cachedStyle = (
            cached.sourceStyle
            if cached is not None and cached.sourceStyle is not None
            else (cached.style if cached is not None else None)
        )
        sameStyle = cached is not None and (cachedStyle is style or cachedStyle == style)
        if sameStyle and cachedStyle is not None:
            # Keep the cached, equal object: identity-keyed caches then hit.
            style = cachedStyle
        if (
            sameStyle
            and cached is not None
            and cached.text == text
            and _sameBoxes(cached.children, children)
        ):
            box = cached
            box.fresh = False
        else:
            box = Box(style=style, text=text, children=children)
            if cached is not None:
                # Same position in the tree: keep incremental layout metadata.
                box.constraints = cached.constraints
                box.origin = cached.origin
                box.lastSize = cached.lastSize
                # The cached unfilled style only describes this box if the
                # collected style did not change.
                box.sourceStyle = cached.sourceStyle if sameStyle else None
            box.fresh = True
            box.ownChange = not sameStyle or (cached is not None and cached.text != text)
        for child in box.children:
            child.parent = box
        current[id(item)] = box
        return box

    def walk(item: Instance, parentStyle: Style | None = None) -> list[Box]:
        if isinstance(item, ComponentInstance):
            boxes: list[Box] = []
            for child in item.mounted:
                boxes.extend(walk(child, parentStyle))
            return boxes
        if isinstance(item, TextInstance):
            # Text has no host style of its own: inherit the font and writing
            # properties of the text-capable parent, then behave like inline
            # text, i.e. shrink to fit but never exceed the parent width.
            textBox = reuse(item, _textStyle(parentStyle), item.text, [])
            nodes[id(textBox)] = item.node
            return [textBox]
        style = item.props.get("style")
        if not isinstance(style, Style):
            style = emptyStyle()
        if item.kind == "Image" and host is not None:
            measurer = getattr(host, "measureImage", None)
            if callable(measurer) and style.width is None and style.height is None:
                src = item.props.get("src")
                if isinstance(src, str):
                    intrinsic = measurer(src)
                    if intrinsic is not None:
                        style = replaceStyle(style, width=intrinsic.width, height=intrinsic.height)
        if item.kind in ("Text", "Button", "Link") and style.width is None:
            # Inline-like elements in HTML: shrink to fit, but never wider
            # than the available space (long text still wraps).
            style = _fitContentStyle(style)
        children: list[Box] = []
        for child in item.mounted:
            children.extend(walk(child, style))
        text = None
        if item.kind == "Text" and all(isinstance(child, TextInstance) for child in item.mounted):
            text = "".join(child.text for child in item.mounted if isinstance(child, TextInstance))
            children = []
        elif item.kind == "Input":
            text = str(item.props.get("value") or item.props.get("placeholder") or "")
        hostBox = reuse(item, style, text, children)
        nodes[id(hostBox)] = item.node
        return [hostBox]

    return walk(instance), nodes, current
