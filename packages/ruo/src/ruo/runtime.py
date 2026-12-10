"""Reconciler, instances, hooks and the root scheduler."""

from __future__ import annotations

import dataclasses
import functools
import inspect
from collections.abc import Callable, Iterable, Iterator, Mapping, Sequence
from contextlib import AbstractContextManager, contextmanager
from dataclasses import dataclass, field
from typing import Any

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
    ) -> None:
        self.host = host
        self.container = container
        self.theme = theme
        self.styles = styles or StyleSheet({})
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
        # Like an HTML document, the root element fills the viewport unless it
        # asks for an explicit height. Done before layout so children see it.
        if len(boxes) == 1:
            top = boxes[0]
            base = top.sourceStyle if top.sourceStyle is not None else top.style
            if base.height is None:
                top.sourceStyle = base
                top.style = dataclasses.replace(base, height=self.size.height)
            elif top.sourceStyle is not None:
                top.sourceStyle = None
                top.style = base
            top.layoutKey = None
        rootStyle = Style(width=self.size.width, height=self.size.height)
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


_STYLE_FIELDS = {f.name for f in dataclasses.fields(Style)}
_STYLE_ALIASES = {
    "flex-basis": "flexBasis",
    "flex-direction": "flexDirection",
    "flex-grow": "flexGrow",
    "flex-shrink": "flexShrink",
    "flex-wrap": "flexWrap",
    "align-items": "alignItems",
    "align-content": "alignContent",
    "align-self": "alignSelf",
    "justify-content": "justifyContent",
    "justify-items": "justifyItems",
    "justify-self": "justifySelf",
    "place-items": "placeItems",
    "place-content": "placeContent",
    "background-color": "backgroundColor",
    "border-radius": "borderRadius",
    "border-width": "borderWidth",
    "border-color": "borderColor",
    "border-top-width": "borderTopWidth",
    "border-right-width": "borderRightWidth",
    "border-bottom-width": "borderBottomWidth",
    "border-left-width": "borderLeftWidth",
    "border-style": "borderStyle",
    "box-shadow": "boxShadow",
    "font-size": "fontSize",
    "font-weight": "fontWeight",
    "font-family": "fontFamily",
    "line-height": "lineHeight",
    "text-align": "textAlign",
    "letter-spacing": "letterSpacing",
    "text-decoration-line": "textDecorationLine",
    "text-decoration-color": "textDecorationColor",
    "text-decoration-style": "textDecorationStyle",
    "text-transform": "textTransform",
    "white-space": "whiteSpace",
    "word-break": "wordBreak",
    "overflow-wrap": "overflowWrap",
    "text-overflow": "textOverflow",
    "object-fit": "objectFit",
    "object-position": "objectPosition",
    "min-width": "minWidth",
    "max-width": "maxWidth",
    "min-height": "minHeight",
    "max-height": "maxHeight",
    "z-index": "zIndex",
    "aspect-ratio": "aspectRatio",
    "row-gap": "rowGap",
    "column-gap": "columnGap",
    "padding-top": "paddingTop",
    "padding-right": "paddingRight",
    "padding-bottom": "paddingBottom",
    "padding-left": "paddingLeft",
    "margin-top": "marginTop",
    "margin-right": "marginRight",
    "margin-bottom": "marginBottom",
    "margin-left": "marginLeft",
    "overflow-x": "overflowX",
    "overflow-y": "overflowY",
    "pointer-events": "pointerEvents",
    "user-select": "userSelect",
    "box-sizing": "boxSizing",
    "grid-template-columns": "gridTemplateColumns",
    "grid-template-rows": "gridTemplateRows",
    "grid-auto-flow": "gridAutoFlow",
    "backdrop-filter": "backdropFilter",
    "transform-origin": "transformOrigin",
    "transition-property": "transitionProperty",
    "transition-duration": "transitionDuration",
    "transition-timing-function": "transitionTimingFunction",
    "transition-delay": "transitionDelay",
    "container-type": "containerType",
    "container-name": "containerName",
    "content-visibility": "contentVisibility",
}


_PAINT_ONLY_STYLE_FIELDS = frozenset(
    {
        "animation",
        "backdropBlur",
        "backdropFilter",
        "backgroundColor",
        "borderColor",
        "borderRadius",
        "borderStyle",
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


def _styleLayoutKey(style: Style) -> tuple[Any, ...]:
    """The style fields layout depends on, ignoring paint-only ones."""
    return tuple(
        getattr(style, item.name)
        for item in dataclasses.fields(Style)
        if item.name not in _PAINT_ONLY_STYLE_FIELDS
    )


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


_SHORTHAND_FIELDS = {
    "margin": ("marginTop", "marginRight", "marginBottom", "marginLeft"),
    "padding": ("paddingTop", "paddingRight", "paddingBottom", "paddingLeft"),
    "inset": ("top", "right", "bottom", "left"),
    "gap": ("rowGap", "columnGap"),
    "borderWidth": ("borderTopWidth", "borderRightWidth", "borderBottomWidth", "borderLeftWidth"),
}


def _splitValues(value: str) -> list[str]:
    """Split on top-level whitespace, keeping calc(...) expressions whole."""
    parts: list[str] = []
    current = ""
    depth = 0
    for char in value:
        if char == "(":
            depth += 1
        elif char == ")":
            depth = max(depth - 1, 0)
        if char.isspace() and depth == 0:
            if current:
                parts.append(current)
                current = ""
            continue
        current += char
    if current:
        parts.append(current)
    return parts


def _expandShorthands(values: Mapping[str, Any]) -> dict[str, Any]:
    """Expand CSS-like shorthands such as ``margin: "8px 16px"``."""
    expanded: dict[str, Any] = {}
    for name, value in values.items():
        parts = _splitValues(value) if isinstance(value, str) else []
        if name not in _SHORTHAND_FIELDS or not 1 <= len(parts) <= 4:
            expanded[name] = value
            continue
        top = parts[0]
        right = parts[1] if len(parts) > 1 else top
        bottom = parts[2] if len(parts) > 2 else top
        left = parts[3] if len(parts) > 3 else right
        for fieldName, part in zip(
            _SHORTHAND_FIELDS[name], (top, right, bottom, left), strict=True
        ):
            expanded.setdefault(fieldName, part)
    return expanded


def _styleProp(props: Mapping[str, Any]) -> Style | None:
    style = props.get("style")
    if isinstance(style, Style):
        return style
    if not isinstance(style, Mapping):
        return None
    values: dict[str, Any] = {}
    for key, value in style.items():
        name = _STYLE_ALIASES.get(key, key)
        if name in _STYLE_FIELDS:
            values[name] = value
    values = _expandShorthands(values)
    if not values:
        return Style()
    try:
        return Style(**values)
    except TypeError:
        filtered = {k: v for k, v in values.items() if k in _STYLE_FIELDS}
        return Style(**filtered)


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
        "textTransform",
        "visibility",
        "whiteSpace",
        "wordBreak",
        "overflowWrap",
    }
)


def _inheritStyle(style: Style, parent: Style | None) -> Style:
    """Apply CSS inheritance for inherited properties the child does not set."""
    if parent is None:
        return style
    values = {
        name: getattr(parent, name)
        for name in _INHERITED_STYLE_FIELDS
        if getattr(style, name) is None and getattr(parent, name) is not None
    }
    if not values:
        return style
    return dataclasses.replace(style, **values)


def _hostProps(
    element: Element,
    parentNode: Any = None,
    styles: StyleSheet | None = None,
) -> Mapping[str, Any]:
    props = {name: value for name, value in element.props.items() if name != "key"}
    style = _elementStyle(props, styles) if styles is not None else _styleProp(props)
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
        if parentKind != "Text":
            raise TypeError("text children must be inside <Text>")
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
        props = _hostProps(element, parentNode, root.styles)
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
    props = _hostProps(element, parentNode, root.styles)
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
        props = {name: value for name, value in instance.props.items() if name != "key"}
        if instance.children:
            props["children"] = instance.children
        output = instance.component.fn(**props)
    finally:
        _currentComponent = previous
    if inspect.isawaitable(output):
        close = getattr(output, "close", None)
        if callable(close):
            close()
        raise RuntimeError(
            "async components are not supported yet: return a sync element "
            "or use a data hook (see issue #35)"
        )
    children = normalizeChildren(output)
    instance.mounted = _reconcileChildren(
        instance.hostParent,
        instance.hostParentKind,
        instance.mounted,
        children,
        instance.root,
    )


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


def _elementStyle(props: Mapping[str, Any], styles: StyleSheet) -> Style | None:
    className = props.get("className")
    resolved = styles.resolve(className if isinstance(className, str) else None)
    style = _styleProp(props)
    if style is not None:
        return mergeStyles(resolved, style)
    if className:
        return resolved
    return None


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
        if (
            cached is not None
            and cachedStyle == style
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
                box.sourceStyle = cached.sourceStyle if cachedStyle == style else None
            box.fresh = True
            box.ownChange = cached is None or cachedStyle != style or cached.text != text
        for child in box.children:
            child.parent = box
        current[id(item)] = box
        return box

    def walk(item: Instance) -> list[Box]:
        if isinstance(item, ComponentInstance):
            boxes: list[Box] = []
            for child in item.mounted:
                boxes.extend(walk(child))
            return boxes
        if isinstance(item, TextInstance):
            textBox = reuse(item, Style(), item.text, [])
            nodes[id(textBox)] = item.node
            return [textBox]
        children: list[Box] = []
        for child in item.mounted:
            children.extend(walk(child))
        text = None
        if item.kind == "Text" and all(isinstance(child, TextInstance) for child in item.mounted):
            text = "".join(child.text for child in item.mounted if isinstance(child, TextInstance))
            children = []
        elif item.kind == "TextInput":
            text = str(item.props.get("value") or item.props.get("placeholder") or "")
        style = item.props.get("style")
        if not isinstance(style, Style):
            style = Style()
        if item.kind == "Image" and host is not None:
            measurer = getattr(host, "measureImage", None)
            if callable(measurer) and style.width is None and style.height is None:
                src = item.props.get("src")
                if isinstance(src, str):
                    intrinsic = measurer(src)
                    if intrinsic is not None:
                        style = dataclasses.replace(
                            style, width=intrinsic.width, height=intrinsic.height
                        )
        if item.kind in ("Text", "Button") and style.width is None:
            # Inline-like elements in HTML: shrink to fit, but never wider
            # than the available space (long text still wraps).
            style = dataclasses.replace(style, width=FIT_CONTENT)
        hostBox = reuse(item, style, text, children)
        nodes[id(hostBox)] = item.node
        return [hostBox]

    return walk(instance), nodes, current
