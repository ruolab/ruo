"""Ruo on UIKit: the CSS renderer painted into a UIView (Ruo Go on iOS).

:class:`Session` is toolkit-free: it owns the :class:`~ruo.Root`, lays out
with cairo's text metrics, paints with :meth:`SkiaBackend.renderPixelsIncremental`
and turns taps and scrolls into Ruo events. :class:`UIKitHost` is the thin
UIKit side (rubicon-objc): a view whose layer shows the painted pixels, a
transparent ``UIScrollView`` on top for native scrolling (momentum, bounce)
and a tap recognizer.
"""

from __future__ import annotations

import contextlib
from collections.abc import Callable
from dataclasses import replace
from typing import Any, no_type_check

from ruo import Element, Root, Style
from ruo.events import MouseEvent, PointerEvent
from ruo.layout import Size

from . import SkiaBackend, _hit, _Node

__all__ = ["Session", "UIKitHost"]

Build = Callable[[], Element]
Post = Callable[[Callable[[], None]], None]


class Session:
    """One mounted Ruo app painted by :class:`SkiaBackend`, without a toolkit.

    *requestFrame* is called (at most once until the next :meth:`frame`)
    whenever something needs painting; the host then calls :meth:`frame` on
    its UI thread and shows the pixels it returns.
    """

    def __init__(
        self,
        build: Build,
        size: Size,
        *,
        scale: float = 1.0,
        requestFrame: Callable[[], None] | None = None,
        post: Post | None = None,
    ) -> None:
        self.build = build
        self.size = Size(max(float(size.width), 1.0), max(float(size.height), 1.0))
        self.scale = max(float(scale), 0.5)
        self.scrollX = 0.0
        self.scrollY = 0.0
        self.focused: _Node | None = None
        self._requestFrame = requestFrame
        self._framePending = False
        self.backend = SkiaBackend(defaultTransition=0.12)
        # Paint goes through cairo: lay out with cairo's text metrics too.
        self.backend.textMeasurer = self.backend.measureTextCairo
        self.node = self.backend.createInstance("View", {"style": self._rootStyle()})
        self.root = Root(self.backend, self.node, size=self.size)
        self.root.onUpdate = self.requestFrame
        if post is not None:
            self.root.post = post
        self.root.render(build())

    # -- frames ------------------------------------------------------------

    def requestFrame(self) -> None:
        """Ask the host for a frame once; repeated calls coalesce."""
        if self._framePending:
            return
        self._framePending = True
        if self._requestFrame is not None:
            self._requestFrame()

    @property
    def animating(self) -> bool:
        return self.backend.hasAnimations()

    def frame(self) -> tuple[bytes, int, int] | None:
        """Flush pending updates, step animations and paint what changed.

        Returns premultiplied BGRA ``(pixels, pixelWidth, pixelHeight)``, or
        ``None`` when the screen is already up to date.
        """
        self._framePending = False
        self.root.flush()
        if self.backend.hasAnimations():
            self.backend.advanceAnimations()
        self._drainAnimationEvents()
        self.backend.setDocumentExtent(self.root.contentSize)
        width, height = int(self.size.width), int(self.size.height)
        pixels = self.backend.renderPixelsIncremental(self.node, width, height, self.scale)
        if self.backend.hasAnimations():
            self.requestFrame()
        return pixels

    def reload(self) -> None:
        """Re-render from :attr:`build`, as a hot reload does."""
        self.root.render(self.build())
        self.requestFrame()

    # -- geometry ----------------------------------------------------------

    def resize(self, size: Size, scale: float | None = None) -> None:
        width, height = max(float(size.width), 1.0), max(float(size.height), 1.0)
        newScale = self.scale if scale is None else max(float(scale), 0.5)
        if (width, height) == (self.size.width, self.size.height) and newScale == self.scale:
            return
        self.size = Size(width, height)
        self.scale = newScale
        self.node.props["style"] = self._rootStyle()
        self.root.setSize(self.size)
        self.setScroll(self.scrollX, self.scrollY)
        self.requestFrame()

    def setSafeArea(self, top: float, right: float, bottom: float, left: float) -> None:
        """Feed the device insets to CSS ``env(safe-area-inset-*)``."""
        values = {
            "safe-area-inset-top": max(float(top), 0.0),
            "safe-area-inset-right": max(float(right), 0.0),
            "safe-area-inset-bottom": max(float(bottom), 0.0),
            "safe-area-inset-left": max(float(left), 0.0),
        }
        if dict(self.root.environment.platformEnv) == values:
            return
        self.root.setEnvironment(
            replace(self.root.environment, platformEnv=frozenset(values.items()))
        )

    @property
    def contentSize(self) -> Size:
        content = self.root.contentSize
        return Size(
            max(float(content.width), self.size.width),
            max(float(content.height), self.size.height),
        )

    def setScroll(self, x: float, y: float) -> None:
        content = self.contentSize
        x = min(max(float(x), 0.0), content.width - self.size.width)
        y = min(max(float(y), 0.0), content.height - self.size.height)
        if (x, y) == (self.scrollX, self.scrollY):
            return
        self.scrollX, self.scrollY = x, y
        self.backend.setScroll(y, x)
        self.root.setScroll(x, y)
        self.requestFrame()

    # -- input -------------------------------------------------------------

    def tap(self, x: float, y: float) -> None:
        """A finger tap at viewport point (*x*, *y*)."""
        hits = _hit(self.node, x + self.scrollX, y + self.scrollY)
        self.focus(next((item for item in reversed(hits) if item.kind == "Input"), None))
        target = hits[-1] if hits else self.node
        path = self._eventPath(target)
        with self.root.batch():
            for kind in ("pointerdown", "pointerup"):
                pointer = PointerEvent(kind, x=x, y=y, pointer_type="touch")
                self.root.dispatch(pointer, path)
                mouse = "mousedown" if kind == "pointerdown" else "mouseup"
                self.root.dispatch(
                    MouseEvent(mouse, x=x, y=y, pointer_type="touch", detail=1), path
                )
            clicked = self.root.dispatch(
                MouseEvent("click", x=x, y=y, pointer_type="touch", detail=1), path
            )
            if not clicked.default_prevented:
                for item in reversed(hits):
                    handler = item.props.get("onPress")
                    if callable(handler):
                        self.backend._pressedNode = item
                        try:
                            handler()
                        finally:
                            self.backend._pressedNode = None
                        break
        self.requestFrame()

    def focus(self, target: _Node | None) -> None:
        previous = self.focused
        if previous is target:
            return
        if previous is not None:
            previous.props["_focused"] = False
            self.backend.invalidate(previous)
            if callable(previous.props.get("onFocus")):
                previous.props["onFocus"](False)
        self.focused = target
        self.backend._focusedNode = target
        if target is not None:
            target.props["_focused"] = True
            caret = len(str(target.props.get("value", "")))
            target.props["_caretIndex"] = caret
            target.props["_selectionAnchor"] = caret
            self.backend.invalidate(target)
            if callable(target.props.get("onFocus")):
                target.props["onFocus"](True)
        self.requestFrame()

    # -- helpers -----------------------------------------------------------

    def _rootStyle(self) -> Style:
        return Style(width=self.size.width, height=self.size.height)

    def _eventPath(self, item: Any) -> list[str]:
        path: list[str] = []
        while item is not None:
            path.append(str(id(item)))
            item = item.parent
        return path

    def _drainAnimationEvents(self) -> None:
        for item, event in self.backend.takeAnimationEvents():
            if item.parent is None and item is not self.node:
                continue
            self.root.dispatch(event, self._eventPath(item))


# -- UIKit ------------------------------------------------------------------

# kCGImageAlphaPremultipliedFirst | kCGBitmapByteOrder32Little: cairo's
# ARGB32 in memory (BGRA on little endian).
_BITMAP_INFO = 2 | (2 << 12)

_uikit: dict[str, Any] = {}


@no_type_check
def _classes() -> dict[str, Any]:
    """Define the Objective-C classes once per process (rubicon cannot redefine)."""
    if _uikit:
        return _uikit
    from ctypes import c_bool, c_char_p, c_int32, c_long, c_size_t, c_uint32, c_void_p

    from rubicon.objc import (
        CGRect,
        NSObject,
        ObjCClass,
        ObjCProtocol,
        objc_method,
        objc_property,
        send_super,
    )
    from rubicon.objc.runtime import load_library

    UIView = ObjCClass("UIView")

    class RuoSurfaceView(UIView):  # type: ignore[valid-type, misc]
        host = objc_property(object, weak=True)

        @objc_method
        def layoutSubviews(self) -> None:
            send_super(__class__, self, "layoutSubviews")  # type: ignore[name-defined]
            if self.host is not None:
                self.host.layout()

        @objc_method
        def safeAreaInsetsDidChange(self) -> None:
            send_super(__class__, self, "safeAreaInsetsDidChange")  # type: ignore[name-defined]
            if self.host is not None:
                self.host.layout()

    class RuoSurfaceDelegate(NSObject, protocols=[ObjCProtocol("UIScrollViewDelegate")]):  # type: ignore[misc]
        host = objc_property(object, weak=True)

        @objc_method
        def scrollViewDidScroll_(self, scrollView) -> None:
            if self.host is not None:
                offset = scrollView.contentOffset
                self.host.scrolled(float(offset.x), float(offset.y))

        @objc_method
        def tap_(self, recognizer) -> None:
            if self.host is not None:
                point = recognizer.locationInView(self.host.view)
                self.host.tapped(float(point.x), float(point.y))

    cf = load_library("CoreFoundation")
    cg = load_library("CoreGraphics")
    cf.CFDataCreate.restype = c_void_p
    cf.CFDataCreate.argtypes = [c_void_p, c_char_p, c_long]
    cf.CFRelease.restype = None
    cf.CFRelease.argtypes = [c_void_p]
    cg.CGDataProviderCreateWithCFData.restype = c_void_p
    cg.CGDataProviderCreateWithCFData.argtypes = [c_void_p]
    cg.CGColorSpaceCreateDeviceRGB.restype = c_void_p
    cg.CGImageCreate.restype = c_void_p
    cg.CGImageCreate.argtypes = [
        c_size_t, c_size_t, c_size_t, c_size_t, c_size_t,
        c_void_p, c_uint32, c_void_p, c_void_p, c_bool, c_int32,
    ]  # fmt: skip

    _uikit.update(
        CGRect=CGRect,
        UIScreen=ObjCClass("UIScreen"),
        UIScrollView=ObjCClass("UIScrollView"),
        UITapGestureRecognizer=ObjCClass("UITapGestureRecognizer"),
        UIColor=ObjCClass("UIColor"),
        UIView=UIView,
        RuoSurfaceView=RuoSurfaceView,
        RuoSurfaceDelegate=RuoSurfaceDelegate,
        cf=cf,
        cg=cg,
        colorSpace=cg.CGColorSpaceCreateDeviceRGB(),
    )
    return _uikit


class UIKitHost:
    """Show a Ruo app in a UIKit view, painted by :class:`SkiaBackend`.

    *parent* is the ``UIView`` to fill; *post* runs a callback on the UI
    thread at the next frame (``ruo_toga.sync.mainThreadPost``).
    """

    def __init__(self, parent: Any, build: Build, post: Post) -> None:
        objc = _classes()
        # Errors in frames and gestures go here (the ruo start terminal),
        # never up into UIKit; unset, they print.
        self.onError: Callable[[str], None] | None = None
        self._objc = objc
        self._post = post
        self._scheduled = False
        self._syncingScroll = False
        bounds = parent.bounds
        self.view = objc["RuoSurfaceView"].alloc().initWithFrame(bounds)
        # UIViewAutoresizingFlexibleWidth | FlexibleHeight
        self.view.autoresizingMask = 2 | 16
        self.canvas = objc["UIView"].alloc().initWithFrame(bounds)
        self.canvas.userInteractionEnabled = False
        self.scroll = objc["UIScrollView"].alloc().initWithFrame(bounds)
        self.scroll.backgroundColor = objc["UIColor"].clearColor
        self.scroll.showsHorizontalScrollIndicator = False
        # The app lays itself out in the safe area: no automatic insets, so
        # contentOffset is exactly Ruo's scroll position.
        self.scroll.contentInsetAdjustmentBehavior = 2  # Never
        self.delegate = objc["RuoSurfaceDelegate"].alloc().init()
        self.scroll.delegate = self.delegate
        tap = objc["UITapGestureRecognizer"].alloc().initWithTarget(self.delegate, action="tap:")
        self.scroll.addGestureRecognizer(tap)
        self.view.addSubview(self.canvas)
        self.view.addSubview(self.scroll)
        parent.addSubview(self.view)
        scale = float(objc["UIScreen"].mainScreen.scale)
        self.session = Session(
            build,
            Size(float(bounds.size.width), float(bounds.size.height)),
            scale=scale,
            requestFrame=self._schedule,
            post=post,
        )
        # UIKit callbacks reach the host only once the session exists.
        self.delegate.host = self
        self.view.host = self
        self._schedule()

    # -- called by UIKit ---------------------------------------------------

    def _guard(self, action: Callable[[], None]) -> None:
        try:
            action()
        except Exception:
            import traceback

            text = traceback.format_exc()
            if self.onError is not None:
                with contextlib.suppress(Exception):
                    self.onError(text)
                    return
            print(text)

    def layout(self) -> None:
        self._guard(self._layout)

    def _layout(self) -> None:
        bounds = self.view.bounds
        self.canvas.frame = bounds
        self.scroll.frame = bounds
        insets = self.view.safeAreaInsets
        self.session.setSafeArea(
            float(insets.top), float(insets.right), float(insets.bottom), float(insets.left)
        )
        self.session.resize(Size(float(bounds.size.width), float(bounds.size.height)))
        self._syncContentSize()

    def scrolled(self, x: float, y: float) -> None:
        if not self._syncingScroll:
            self._guard(lambda: self.session.setScroll(x, y))

    def tapped(self, x: float, y: float) -> None:
        self._guard(lambda: self.session.tap(x, y))

    # -- frames ------------------------------------------------------------

    def reload(self) -> None:
        self._guard(self.session.reload)

    def _schedule(self) -> None:
        if self._scheduled:
            return
        self._scheduled = True
        self._post(lambda: self._guard(self._frame))

    def _frame(self) -> None:
        self._scheduled = False
        result = self.session.frame()
        self._syncContentSize()
        if result is not None:
            self._show(*result)

    def _syncContentSize(self) -> None:
        content = self.session.contentSize
        current = self.scroll.contentSize
        if (float(current.width), float(current.height)) != (content.width, content.height):
            from rubicon.objc import CGSize

            self._syncingScroll = True
            try:
                self.scroll.contentSize = CGSize(content.width, content.height)
            finally:
                self._syncingScroll = False

    def _show(self, pixels: bytes, width: int, height: int) -> None:
        from ctypes import c_void_p

        from rubicon.objc import send_message

        cf, cg = self._objc["cf"], self._objc["cg"]
        # CFData copies the bytes: the image never points into Python memory.
        data = cf.CFDataCreate(None, pixels, len(pixels))
        provider = cg.CGDataProviderCreateWithCFData(data)
        image = cg.CGImageCreate(
            width,
            height,
            8,
            32,
            width * 4,
            self._objc["colorSpace"],
            _BITMAP_INFO,
            provider,
            None,
            False,
            0,
        )
        try:
            layer = self.canvas.layer
            layer.contentsScale = self.session.scale
            send_message(layer, "setContents:", c_void_p(image), restype=None, argtypes=[c_void_p])
        finally:
            # The layer retains the image, the image its provider and data.
            for ref in (image, provider, data):
                if ref:
                    with contextlib.suppress(Exception):
                        cf.CFRelease(ref)
