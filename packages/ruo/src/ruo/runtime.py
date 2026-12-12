"""Reconciler, instances, hooks and the root scheduler."""

from __future__ import annotations

import copy
import dataclasses
import functools
import inspect
from collections.abc import Callable, Iterable, Iterator, Mapping, Sequence
from contextlib import AbstractContextManager, contextmanager
from dataclasses import dataclass, field
from typing import Any

from ruo.css import (
    Environment,
    emptyStyle,
    hasContainerQueries,
    resolveStyleSheet,
    styleFromMapping,
)
from ruo.element import Component, Element, normalizeChildren
from ruo.host import HostConfig
from ruo.layout import Box, MeasureText, Size, layout, layoutSubtree
from ruo.style import (
    DEFAULT_THEME,
    FIT_CONTENT,
    Style,
    StyleSheet,
    Theme,
    mergeStyles,
    replaceStyle,
)

__all__ = ["Root", "Signal", "createSignal", "useEffect", "useSignal", "useState"]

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


_Hook = _StateHook | _EffectHook | _SignalHook


# -- instances --------------------------------------------------------------


@dataclass
class ComponentInstance:
    """State of a mounted component function."""

    component: Component
    props: Mapping[str, Any]
    children: tuple[Element | str, ...]
    root: Root
    hostParent: Any
    hostParentKind: str | None
    key: str | int | None
    hooks: list[_Hook] = field(default_factory=list)
    hookIndex: int = 0
    mounted: list[Instance] = field(default_factory=list)
    alive: bool = True
    generation: int = 0


@dataclass
class HostInstance:
    """State of a mounted host component."""

    kind: str
    node: Any
    props: Mapping[str, Any]
    parent: Any
    key: str | int | None
    mounted: list[Instance] = field(default_factory=list)


@dataclass
class TextInstance:
    """State of a mounted text node."""

    node: Any
    text: str
    parent: Any


Instance = HostInstance | ComponentInstance | TextInstance


# -- hooks ------------------------------------------------------------------

_currentComponent: ComponentInstance | None = None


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
    changed = newDeps is None or hook.deps != newDeps
    hook.deps = newDeps
    if changed:
        instance.root.pendingEffects.append((instance, hook))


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
        self.styles = styles or StyleSheet({})
        self.environment = environment or Environment()
        for name, keyframes in getattr(self.styles, "keyframes", {}).items():
            define = getattr(host, "defineKeyframes", None)
            if callable(define):
                define(name, keyframes)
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
        self._measureCache: dict[tuple[Any, ...], Size] = {}
        self._boxByInstance: dict[int, Box] = {}
        self._rootBox: Box | None = None
        self.onUpdate: Callable[[], None] | None = None
        # Thread-safe way to run a callback on the UI thread, set by the
        # backend's event loop (e.g. GLib.idle_add). Used by async components.
        self.post: Callable[[Callable[[], None]], None] | None = None
        self._updateScheduled = False

    def setSize(self, size: Size) -> None:
        """Update the viewport size and re-layout."""
        self.size = size
        if self._element is not None:
            self.scheduleUpdate()

    def render(self, element: Element | str) -> None:
        """Mount or update the root element."""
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
                    self._dirtyComponents.clear()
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
        rootStyle = Style(
            width=self.size.width,
            minWidth="100dvw",
            minHeight="100dvh",
            overflowX="auto",
            overflowY="auto",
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
        signature = (_boxLayoutKey(rootBox), self.size)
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
            layout(rootBox, self.size, measure, self.theme)
        self._layoutSignature = signature
        contentWidth = 0.0
        contentHeight = 0.0
        for box in _iterBoxes(rootBox):
            node = nodes.get(id(box))
            if node is not None and box.frame is not None:
                self.host.setFrame(node, box.frame)
            if box.frame is not None:
                contentWidth = max(contentWidth, box.frame.x + box.frame.width)
                contentHeight = max(contentHeight, box.frame.y + box.frame.height)
        self.contentSize = Size(contentWidth, contentHeight)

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
            size = layoutSubtree(node, measure, self.theme, natural=True, viewport=self.size)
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
                if len(self._measureCache) > 4096:
                    self._measureCache.clear()
                self._measureCache[key] = cached
            return cached

        return measure


# -- reconciliation ---------------------------------------------------------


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


def _styleLayoutKey(style: Style) -> tuple[Any, ...]:
    """The style fields layout depends on, ignoring paint-only ones."""
    values = vars(style)
    return tuple(values[name] for name in _LAYOUT_STYLE_FIELDS)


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
        "fontFamily",
        "fontSize",
        "fontWeight",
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


_inheritCache: dict[tuple[int, int], tuple[Style, Style, Style]] = {}


def _inheritStyle(style: Style, parent: Style | None) -> Style:
    """Apply CSS inheritance for inherited properties the child does not set."""
    if parent is None:
        return style
    key = (id(style), id(parent))
    hit = _inheritCache.get(key)
    if hit is not None and hit[0] is style and hit[1] is parent:
        return hit[2]
    inherited = None
    for name in _INHERITED_STYLE_FIELDS:
        if getattr(style, name) is not None:
            continue
        value = getattr(parent, name)
        if value is not None:
            if inherited is None:
                inherited = copy.copy(style)
            object.__setattr__(inherited, name, value)
    result = inherited if inherited is not None else style
    # Styles are immutable, so the result only depends on these two objects.
    # Holding them keeps their ids unique while the entry lives.
    if len(_inheritCache) >= 4096:
        _inheritCache.clear()
    _inheritCache[key] = (style, parent, result)
    return result


_textStyleCache: dict[int, tuple[Style | None, Style]] = {}


def _textStyle(parent: Style | None) -> Style:
    """The style of raw text: inherited typography, shrunk to its content."""
    key = id(parent)
    hit = _textStyleCache.get(key)
    if hit is not None and hit[0] is parent:
        return hit[1]
    style = replaceStyle(_inheritStyle(emptyStyle(), parent), width=FIT_CONTENT)
    if len(_textStyleCache) >= 512:
        _textStyleCache.clear()
    _textStyleCache[key] = (parent, style)
    return style


_fitContentCache: dict[int, tuple[Style, Style]] = {}


def _fitContentStyle(style: Style) -> Style:
    """*style* with ``width: fit-content``, cached per source style."""
    key = id(style)
    hit = _fitContentCache.get(key)
    if hit is not None and hit[0] is style:
        return hit[1]
    result = replaceStyle(style, width=FIT_CONTENT)
    if len(_fitContentCache) >= 2048:
        _fitContentCache.clear()
    _fitContentCache[key] = (style, result)
    return result


def _hostProps(
    element: Element,
    parentNode: Any = None,
    styles: StyleSheet | None = None,
    viewport: Size | None = None,
    environment: Environment | None = None,
) -> Mapping[str, Any]:
    props = {name: value for name, value in element.props.items() if name != "key"}
    kind = element.type if isinstance(element.type, str) else None
    rawId = props.get("id")
    elementId = rawId if isinstance(rawId, str) else None
    container = None
    containerNames: set[str] = set()
    if styles is not None and hasContainerQueries(styles):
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
    style = (
        _elementStyle(
            props,
            styles,
            kind,
            elementId,
            viewport,
            environment,
            container,
            frozenset(containerNames),
        )
        if styles is not None
        else styleFromMapping(props)
    )
    parentStyle = None
    parentProps = getattr(parentNode, "props", None)
    if isinstance(parentProps, Mapping):
        candidate = parentProps.get("style")
        if isinstance(candidate, Style):
            parentStyle = candidate
    if style is not None:
        props["style"] = _inheritStyle(style, parentStyle)
    elif parentStyle is not None:
        props["style"] = _inheritStyle(Style(), parentStyle)
    return props


def _sameComponent(old: Component, new: Component) -> bool:
    """Match components across module reloads by their stable identity."""
    return old is new or old.id == new.id


def _instanceKey(instance: Instance) -> str | int | None:
    if isinstance(instance, (HostInstance, ComponentInstance)):
        return instance.key
    return None


def _nodes(instance: Instance) -> list[Any]:
    if isinstance(instance, (HostInstance, TextInstance)):
        return [instance.node]
    return [node for child in instance.mounted for node in _nodes(child)]


def _unmount(instance: Instance, root: Root) -> None:
    if isinstance(instance, ComponentInstance):
        instance.alive = False
        root._dirtyComponents.pop(id(instance), None)
        for child in instance.mounted:
            _unmount(child, root)
        for hook in instance.hooks:
            if isinstance(hook, _EffectHook) and hook.cleanup is not None:
                hook.cleanup()
                hook.cleanup = None
        return
    if isinstance(instance, HostInstance):
        for child in instance.mounted:
            _unmount(child, root)
    root.host.removeChild(instance.parent, instance.node)


def _reconcile(
    parentNode: Any,
    parentKind: str | None,
    instance: Instance | None,
    element: Element | str,
    root: Root,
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

    if isinstance(element.type, Component):
        if (
            isinstance(instance, ComponentInstance)
            and instance.key == key
            and _sameComponent(instance.component, element.type)
        ):
            instance.component = element.type
            instance.props = element.props
            instance.children = element.children
            _renderComponent(instance)
            return instance
        if instance is not None:
            _unmount(instance, root)
        return _mountComponent(parentNode, parentKind, element, root)

    if isinstance(instance, HostInstance) and instance.kind == element.type and instance.key == key:
        props = _hostProps(element, parentNode, root.styles, root.size, root.environment)
        root.host.updateInstance(instance.node, props, instance.props)
        instance.props = props
        instance.mounted = _reconcileChildren(
            instance.node, instance.kind, instance.mounted, element.children, root
        )
        return instance

    if instance is not None:
        _unmount(instance, root)
    return _mountHost(parentNode, element, root)


def _mountHost(parentNode: Any, element: Element, root: Root) -> HostInstance:
    if not isinstance(element.type, str):
        raise TypeError("expected a host component")
    props = _hostProps(element, parentNode, root.styles, root.size, root.environment)
    node = root.host.createInstance(element.type, props)
    root.host.appendChild(parentNode, node)
    instance = HostInstance(element.type, node, props, parentNode, element.key)
    instance.mounted = _reconcileChildren(node, element.type, [], element.children, root)
    return instance


def _mountComponent(
    parentNode: Any, parentKind: str | None, element: Element, root: Root
) -> ComponentInstance:
    if not isinstance(element.type, Component):
        raise TypeError("expected a component")
    instance = ComponentInstance(
        element.type,
        element.props,
        element.children,
        root,
        parentNode,
        parentKind,
        element.key,
    )
    _renderComponent(instance)
    return instance


def _renderComponent(instance: ComponentInstance) -> None:
    global _currentComponent
    instance.root._dirtyComponents.pop(id(instance), None)
    instance.hookIndex = 0
    previous = _currentComponent
    _currentComponent = instance
    try:
        props = {
            name: value for name, value in instance.props.items() if name not in ("key", "fallback")
        }
        if instance.children:
            props["children"] = instance.children
        output = instance.component.fn(**props)
    finally:
        _currentComponent = previous
    _applyComponentOutput(instance, output)


def _applyComponentOutput(instance: ComponentInstance, output: Any) -> None:
    """Mount a component's output, awaiting it first when it is a coroutine."""
    if inspect.isawaitable(output):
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
    )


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
        _applyComponentOutput(instance, result)

    def fail(error: BaseException) -> None:
        if not instance.alive or instance.generation != generation:
            return
        import traceback

        traceback.print_exception(type(error), error, error.__traceback__)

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
) -> list[Instance]:
    keyed: dict[str | int, Instance] = {}
    unkeyed: list[Instance] = []
    oldIndex: dict[int, int] = {}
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
        result.append(_reconcile(parentNode, parentKind, match, element, root))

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


_mergeCache: dict[tuple[int, int], tuple[Style, Style, Style]] = {}


def _mergeStyle(base: Style, over: Style) -> Style:
    """``mergeStyles`` memoized on the two source styles' identity."""
    key = (id(base), id(over))
    hit = _mergeCache.get(key)
    if hit is not None and hit[0] is base and hit[1] is over:
        return hit[2]
    result = mergeStyles(base, over)
    if len(_mergeCache) >= 4096:
        _mergeCache.clear()
    _mergeCache[key] = (base, over, result)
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
) -> Style | None:
    className = props.get("className")
    resolved = resolveStyleSheet(
        styles,
        className if isinstance(className, str) else None,
        kind,
        elementId,
        viewport,
        environment,
        container,
        containerNames,
    )
    style = styleFromMapping(props)
    if style is not None:
        if resolved is emptyStyle():
            return style
        return _mergeStyle(resolved, style)
    if resolved is emptyStyle():
        return None
    return resolved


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
        elif item.kind == "TextInput":
            text = str(item.props.get("value") or item.props.get("placeholder") or "")
        hostBox = reuse(item, style, text, children)
        nodes[id(hostBox)] = item.node
        return [hostBox]

    return walk(instance), nodes, current
