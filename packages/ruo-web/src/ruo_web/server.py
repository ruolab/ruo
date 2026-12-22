"""HTTP server streaming a Ruo app to the browser.

Endpoints:

- ``GET /``: the HTML shell with the DOM client.
- ``GET /events``: Server-Sent Events, one JSON tree per update.
- ``POST /event``: ``{"id": 12, "type": "press"}`` or
  ``{"id": 12, "type": "change", "value": "text"}``.

The Python app owns the state: an event runs the matching handler, the app
re-renders, and the new tree is streamed to every connected browser.
"""

from __future__ import annotations

import contextlib
import hashlib
import json
import os
import queue
import socket
import subprocess
import sys
import threading
import time
import traceback
import webbrowser
import zipfile
from collections.abc import Callable, Iterator
from http import server as httpServer
from io import BytesIO
from pathlib import Path
from typing import Any
from urllib.parse import parse_qs, urlparse

from ruo.css import Environment
from ruo.devices import Device, androidDevices, iosDevices, launchHint, launchTarget
from ruo.element import Element
from ruo.events import Event, MouseEvent, PointerEvent, TouchEvent, hoverEvents
from ruo.gestures import GestureDetector
from ruo.layout import Size
from ruo.net import localAddress
from ruo.pairing import PairingStore
from ruo.qr import terminalQr
from ruo.runtime import Root
from ruo.style import StyleSheet
from ruo_web import WebBackend, serialize
from ruo_web.discovery import DiscoveryResponder

__all__ = ["WebApp", "serve"]


def _mouseCompat(event: Event) -> MouseEvent | None:
    """The mouse event a pointer event also fires, like the DOM."""
    if not isinstance(event, PointerEvent):
        return None
    kind = {
        "pointerdown": "mousedown",
        "pointerup": "mouseup",
        "pointermove": "mousemove",
    }.get(event.type)
    if kind is None:
        return None
    detail = event.detail if isinstance(event, MouseEvent) else 0
    return MouseEvent(
        kind,
        x=event.x,
        y=event.y,
        button=event.button,
        buttons=event.buttons,
        pointer_id=event.pointer_id,
        pointer_type=event.pointer_type,
        detail=detail,
    )


class WebApp:
    """One Ruo app mounted on a :class:`WebBackend`, shared by all clients."""

    def __init__(
        self,
        app: Element | Callable[[], Element],
        styles: StyleSheet | Callable[[], StyleSheet] | None = None,
        size: tuple[int, int] = (1280, 800),
    ) -> None:
        self.app = app
        self.styles = styles
        self.size = size
        self.backend = WebBackend()
        # The browser has no window to size: the app fills the viewport, like
        # react-native-web's root view. ``size`` only guides layout estimates.
        self.container = self.backend.createInstance(
            "Root",
            {"style": __import__("ruo").style.Style(width="100vw", height="100dvh")},
        )
        self.root = Root(
            self.backend,
            self.container,
            size=Size(*size),
            styles=styles() if callable(styles) else styles,
        )
        # Static files served as-is ("public/" in a project), like Vite.
        self.public: Path | None = None
        # The project tree Ruo Go's native runtime syncs (/source.zip).
        self.sourceRoot: Path | None = None
        # Bumped by the r key: Ruo Go sees a new source tag and reloads too.
        self.reloads = 0
        self.subscribers: list[queue.Queue[dict[str, Any]]] = []
        self.lock = threading.Lock()
        # Renders happen from HTTP handlers and the reload thread: serialize
        # them so a tree is never half-updated.
        self.renderLock = threading.Lock()
        # High-level gestures (tap, pan, pinch...) recognized from the
        # pointer/touch stream the browser already sends.
        self.gestures = GestureDetector()
        # Target-first path under the mouse, for over/out/enter/leave.
        self.hoverPath: list[str] = []
        # The long-press timer ticks the detector from another thread.
        self.gestureLock = threading.Lock()
        self.gesturePath: list[str] | None = None
        self._gestureTimer: threading.Timer | None = None

    def rebuild(self) -> bool:
        """Render a fresh tree and publish it in one piece.

        The reload is atomic: the browser receives either the complete new
        app or the complete error screen, never a half-updated tree. Returns
        whether the app itself rendered.
        """
        with self.renderLock:
            backend = WebBackend()
            container = backend.createInstance(
                "Root",
                {"style": __import__("ruo").style.Style(width="100vw", height="100dvh")},
            )
            root = Root(
                backend,
                container,
                size=Size(*self.size),
                styles=self.styles() if callable(self.styles) else self.styles,
            )
            rendered = True
            try:
                element = self.app() if callable(self.app) else self.app
                root.render(element)
            except Exception:
                rendered = False
                # Show the error over the app, like the desktop devtools: the
                # next successful rebuild replaces it.
                details = traceback.format_exc()
                message = details.strip().splitlines()[-1]
                from ruo.term import printError

                printError(message, details)
                from ruo.inspector import ErrorOverlay

                root.render(ErrorOverlay(message, details))
            self.backend = backend
            self.container = container
            self.root = root
            self.publish()
            return rendered

    def refresh(self) -> bool:
        """HMR: render the new code into the live root, keeping its state.

        Open screens, sheets and inputs keep their state because matching
        instances and their hooks are reused. Code that cannot reuse the old
        state falls back to a clean rebuild of the same code.
        """
        with self.renderLock:
            try:
                element = self.app() if callable(self.app) else self.app
                self.root.render(element)
            except Exception:
                print(traceback.format_exc(), file=sys.stderr, flush=True)
            else:
                self.publish()
                return True
        return self.rebuild()

    def currentTree(self) -> dict[str, Any]:
        tree = serialize(self.container)
        # Mirror the engine's root rule: the app root fills its parent and
        # never falls below the viewport, unless it sets its own size on that
        # axis (100dvh is the fallback when the parent has no definite height).
        for child in tree.get("children", []):
            css = child.setdefault("css", {})
            if "width" not in css:
                css.setdefault("width", "100%")
                css.setdefault("min-width", "100vw")
            if "height" not in css:
                css.setdefault("height", "100%")
                css.setdefault("min-height", "100dvh")
            break
        return tree

    def render(self) -> dict[str, Any]:
        element = self.app() if callable(self.app) else self.app
        self.root.render(element)
        return self.currentTree()

    def publish(self) -> None:
        tree = self.currentTree()
        with self.lock:
            for subscriber in self.subscribers:
                subscriber.put(tree)

    def subscribe(self) -> queue.Queue[dict[str, Any]]:
        channel: queue.Queue[dict[str, Any]] = queue.Queue()
        with self.lock:
            self.subscribers.append(channel)
        channel.put(self.currentTree())
        return channel

    def adoptBrowserEnvironment(self, query: dict[str, list[str]]) -> None:
        """Adopt the media environment the DOM client reports.

        The client sends what it observes (color scheme, reduced motion,
        hover, pointer) plus its viewport, so @media rules and viewport
        units resolve here exactly as they do in the browser.
        """

        def flag(name: str, default: bool) -> bool:
            values = query.get(name)
            return default if not values else values[0] == "1"

        environment = Environment(
            colorScheme="dark" if flag("dark", False) else "light",
            reducedMotion=flag("reduce", False),
            hover=flag("hover", True),
            pointer="fine" if flag("fine", True) else "coarse",
        )
        width = query.get("w")
        height = query.get("h")
        with self.renderLock:
            self.root.setEnvironment(environment)
            if width and height:
                with contextlib.suppress(ValueError):
                    self.root.setSize(Size(int(width[0]), int(height[0])))
            self.render()

    def unsubscribe(self, channel: queue.Queue[dict[str, Any]]) -> None:
        with self.lock:
            if channel in self.subscribers:
                self.subscribers.remove(channel)

    def handleEvent(self, payload: dict[str, Any]) -> None:
        nodeId = payload.get("id")
        kind = payload.get("type")
        if kind in {"press", "change"} and not payload.get("dom"):
            if not isinstance(nodeId, int):
                return
            changed = False
            if kind == "press":
                changed = self.backend.press(nodeId)
            else:
                changed = self.backend.change(nodeId, str(payload.get("value") or ""))
            if changed:
                with self.renderLock:
                    self.render()
                    self.publish()
            return
        built = self.backend.eventFromPayload(payload)
        if built is None:
            return
        event, path = built
        # High-frequency events only publish when a handler changed the tree.
        before = self.currentTree() if kind in {"pointermove", "wheel"} else None
        # Boundary events (over/out/enter/leave) precede the move itself.
        calls = self._trackHover(event, path)
        calls += self.root.dispatch(event, path).calls
        calls += self._trackGestures(event, path)
        compat = _mouseCompat(event)
        if compat is not None:
            calls += self.root.dispatch(compat, path).calls
        changed = before is not None and self.currentTree() != before
        if changed or (before is None and calls):
            with self.renderLock:
                self.publish()

    def _trackHover(self, event: Event, path: list[str]) -> int:
        """Fire over/out/enter/leave when the pointer changes target."""
        if not isinstance(event, PointerEvent) or event.pointer_type == "touch":
            return 0
        if event.type not in ("pointermove", "pointerdown", "pointerup"):
            return 0
        previous, self.hoverPath = self.hoverPath, list(path)
        return sum(
            self.root.dispatch(hover, hoverPath).calls
            for hover, hoverPath in hoverEvents(event, previous, path)
        )

    # -- gestures ----------------------------------------------------------

    def _trackGestures(self, event: Event, path: list[str]) -> int:
        """Feed the detector and dispatch the gestures it recognizes.

        Returns how many gesture listeners ran so ``handleEvent`` still
        publishes when a gesture handler changed the tree.
        """
        if not isinstance(event, (PointerEvent, TouchEvent)):
            return 0
        if isinstance(event, PointerEvent) and event.pointer_type == "touch":
            # A touchscreen sends pointer events too; the touch stream is the
            # one that carries the multi-finger payload.
            return 0
        with self.gestureLock:
            if self.gesturePath is None:
                self.gesturePath = list(path)
            target = self.gesturePath or list(path)
            gestures = self.gestures.feed(event)
            if event.type in ("pointerdown", "touchstart"):
                self._scheduleLongPress()
            elif event.type in ("pointerup", "pointercancel", "touchend", "touchcancel"):
                self._cancelLongPress()
            if not self.gestures.active:
                self.gesturePath = None
        calls = 0
        for gesture in gestures:
            calls += self.root.dispatch(gesture, target).calls
        return calls

    def _scheduleLongPress(self) -> None:
        """Tick the detector once the long-press threshold elapses."""
        self._cancelLongPress()
        timer = threading.Timer(self.gestures.long_press, self._tickGestures)
        timer.daemon = True
        self._gestureTimer = timer
        timer.start()

    def _cancelLongPress(self) -> None:
        timer = self._gestureTimer
        if timer is not None:
            timer.cancel()
            self._gestureTimer = None

    def _tickGestures(self) -> None:
        with self.gestureLock:
            path = self.gesturePath
            if path is None:
                return
            gestures = self.gestures.tick()
        if not gestures:
            return
        with self.renderLock:
            calls = sum(self.root.dispatch(gesture, path).calls for gesture in gestures)
            if calls:
                self.publish()


_HTML = """<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
<meta name="theme-color" content="#09090B">
<meta name="apple-mobile-web-app-capable" content="yes">
<meta name="apple-mobile-web-app-status-bar-style" content="black-translucent">
<title>Ruo</title>
<link rel="manifest" href="/manifest.webmanifest">
<link rel="icon" href="/favicon.svg">
<!-- Layer order first: the engine defaults lose to Tailwind's utilities
     (flex-row, ...), whatever order the stylesheets load in. -->
<style>@layer ruo-base, theme, base, components, utilities;</style>
<link rel="stylesheet" href="/app.css">
<style>
  /* @font-face */
  /* The engine's defaults: Views are flex columns, text is inline. */
  @layer ruo-base {
    [data-ruo-kind] {
      display: flex;
      flex-direction: column;
      position: relative;
      box-sizing: border-box;
    }
    [data-ruo-kind="text"], [data-ruo-kind="textinput"], [data-ruo-kind="input"] {
      display: inline;
      position: static;
    }
  }
  html, body { margin: 0; height: 100%; font-family: "Adwaita Sans", system-ui, sans-serif; }
  [data-ruo-press] { cursor: pointer; }
  [data-ruo-text] { display: inline; }
  /* Native controls must not add their own chrome (react-native-web resets). */
  button, input, textarea, a {
    font: inherit; color: inherit; margin: 0; padding: 0;
    border: none; outline: none; background: transparent; text-decoration: none;
  }
  input::placeholder { color: inherit; opacity: 0.6; }
  /* The error overlay is a sheet on phones and a dialog on wide screens. */
  @media (min-width: 680px) {
    [data-ruo-role="error-overlay"] {
      justify-content: center !important;
      padding: 24px !important;
    }
    [data-ruo-role="error-sheet"] {
      border-radius: 16px !important;
      max-width: 640px !important;
      max-height: 85% !important;
    }
  }
</style>
</head>
<body>
<script>
function css(decl) {
  return Object.entries(decl || {}).map(([k, v]) => `${k}:${v}`).join(";");
}

function sendEvent(id, type, extra) {
  fetch("/event", {
    method: "POST",
    headers: { "Content-Type": "application/json" },
    body: JSON.stringify({ id, type, ...(extra || {}) }),
  });
}

function tagFor(node) {
  switch (node.kind) {
    case "Text": return "span";
    case "Input":
    case "TextInput": return "input";
    case "Button": return "button";
    case "Link": return "a";
    case "Image": return "span";
    default: return "div";
  }
}

function applyNode(el, node) {
  if (node.css) el.setAttribute("style", css(node.css));
  el.dataset.ruoKind = node.kind.toLowerCase();
  if (node.kind === "Text") el.dataset.ruoText = "";
  if (node.role) el.dataset.ruoRole = node.role; else delete el.dataset.ruoRole;
  for (const [name, value] of Object.entries(node.aria || {})) el.setAttribute(name, value);
  el.className = node.className || "";
  if (node.clipboard !== undefined) el.dataset.ruoClipboard = node.clipboard;
  else delete el.dataset.ruoClipboard;
  // One delegated listener per event type handles the whole document.
  if (node.press) el.dataset.ruoPress = ""; else delete el.dataset.ruoPress;
  if (node.press || node.events) el.dataset.ruoId = node.id; else delete el.dataset.ruoId;
  if (node.events) el.dataset.ruoEvents = node.events.join(" "); else delete el.dataset.ruoEvents;
  if (node.kind === "Input" || node.kind === "TextInput") {
    const value = node.value || "";
    // Never clobber what the user is typing: the focused field owns its value.
    if (el.value !== value && document.activeElement !== el) el.value = value;
    el.placeholder = node.placeholder || "";
    // Focus once, when the field first mounts with autoFocus.
    if (node.autoFocus && !el._ruoAutofocused) {
      el._ruoAutofocused = true;
      el.focus();
    }
    if (node.change) {
      el._ruoChangeId = node.id;
      if (!el._ruoChangeBound) {
        el._ruoChangeBound = true;
        el.addEventListener("input", () =>
          sendEvent(el._ruoChangeId, "change", { value: el.value }));
      }
    }
  }
  if (node.kind === "Image") {
    // Content is static per source: rebuild only when the source changed.
    if (el.dataset.ruoSrc !== (node.src || "")) {
      el.dataset.ruoSrc = node.src || "";
      el.replaceChildren();
      if (node.src && node.src.trim().startsWith("<svg")) {
        el.innerHTML = node.src;
      } else if (node.src) {
        const img = document.createElement("img");
        img.src = node.src;
        el.appendChild(img);
      }
    }
  }
}

function patchNode(node, existing) {
  if (node.text !== undefined) {
    if (existing && existing.nodeType === Node.TEXT_NODE) {
      if (existing.textContent !== node.text) existing.textContent = node.text;
      return existing;
    }
    return document.createTextNode(node.text);
  }
  let el = existing;
  const tag = tagFor(node);
  if (!el || el.nodeType !== Node.ELEMENT_NODE || el.tagName.toLowerCase() !== tag) {
    el = document.createElement(tag);
  }
  applyNode(el, node);
  // An Image owns its content (see applyNode): do not reconcile it away.
  if (node.kind !== "Image") patchChildren(el, node.children || []);
  return el;
}

function patchChildren(parent, children) {
  // Positional reconciliation: the server sends the whole tree in order, so
  // a stable position keeps its DOM node (and its focus, scroll, selection).
  const existing = Array.from(parent.childNodes);
  for (let index = 0; index < children.length; index++) {
    const next = patchNode(children[index], existing[index]);
    if (next !== existing[index]) {
      if (existing[index]) parent.replaceChild(next, existing[index]);
      else parent.appendChild(next);
    }
  }
  for (let index = children.length; index < existing.length; index++) {
    existing[index].remove();
  }
}

document.body.addEventListener("click", (event) => {
  const pressed = event.target.closest("[data-ruo-press]");
  if (!pressed) return;
  event.stopPropagation();
  sendEvent(Number(pressed.dataset.ruoId), "press");
});

function ruoTarget(event) {
  const target = event.target;
  if (!target || !target.closest) return null;
  return target.closest("[data-ruo-id]");
}

function ruoPath(target) {
  // Target first, root last: the order the runtime dispatch expects.
  const path = [];
  let current = target;
  while (current && current.dataset) {
    if (current.dataset.ruoId !== undefined) path.push(Number(current.dataset.ruoId));
    current = current.parentElement;
  }
  return path;
}

function ruoPoint(target, event) {
  // Local coordinates: the browser already handles transforms, scroll and zoom.
  const rect = target.getBoundingClientRect();
  return { x: event.clientX - rect.left, y: event.clientY - rect.top };
}

function ruoListens(target, type) {
  return !!(target && target.closest(`[data-ruo-events~="${type}"]`));
}

// Implicit capture survives renderTree replacing the DOM: only ids and the
// pressed element's origin are remembered.
const captures = new Map();

function sendPointerEvent(type, event) {
  if (type === "pointerdown") {
    const target = ruoTarget(event);
    if (!target) return;
    const rect = target.getBoundingClientRect();
    captures.set(event.pointerId, {
      id: Number(target.dataset.ruoId),
      path: ruoPath(target),
      rect: { left: rect.left, top: rect.top },
    });
  }
  const capture = captures.get(event.pointerId);
  let id, path, rect;
  if (capture) {
    ({ id, path, rect } = capture);
  } else {
    const target = ruoTarget(event);
    if (!target) return;
    const box = target.getBoundingClientRect();
    id = Number(target.dataset.ruoId);
    path = ruoPath(target);
    rect = { left: box.left, top: box.top };
  }
  sendEvent(id, type, {
    path,
    x: event.clientX - rect.left,
    y: event.clientY - rect.top,
    pageX: event.pageX,
    pageY: event.pageY,
    button: event.button,
    buttons: event.buttons,
    pointerId: event.pointerId,
    pointerType: event.pointerType,
  });
  if (type === "pointerup" || type === "pointercancel") captures.delete(event.pointerId);
}

for (const type of ["pointerdown", "pointermove", "pointerup", "pointercancel"]) {
  document.addEventListener(type, (event) => sendPointerEvent(type, event));
}

document.addEventListener("wheel", (event) => {
  const target = ruoTarget(event);
  if (!target) return;
  sendEvent(Number(target.dataset.ruoId), "wheel", {
    path: ruoPath(target),
    ...ruoPoint(target, event),
    deltaX: event.deltaX,
    deltaY: event.deltaY,
  });
  if (ruoListens(target, "wheel")) event.preventDefault();
}, { passive: false });

document.addEventListener("contextmenu", (event) => {
  const target = ruoTarget(event);
  if (!target) return;
  if (ruoListens(target, "contextmenu")) event.preventDefault();
  sendEvent(Number(target.dataset.ruoId), "contextmenu", {
    path: ruoPath(target),
    ...ruoPoint(target, event),
    button: event.button,
  });
});

document.addEventListener("dblclick", (event) => {
  const target = ruoTarget(event);
  if (!target) return;
  sendEvent(Number(target.dataset.ruoId), "dblclick", {
    path: ruoPath(target),
    ...ruoPoint(target, event),
    detail: event.detail,
  });
});

function ruoModifiers(event) {
  return {
    ctrlKey: event.ctrlKey, shiftKey: event.shiftKey,
    altKey: event.altKey, metaKey: event.metaKey,
  };
}

function ruoRelated(event) {
  const related = event.relatedTarget;
  if (!related || !related.closest) return null;
  const node = related.closest("[data-ruo-id]");
  return node ? Number(node.dataset.ruoId) : null;
}

for (const type of ["keydown", "keyup"]) {
  document.addEventListener(type, (event) => {
    const target = ruoTarget(event);
    if (!target) return;
    sendEvent(Number(target.dataset.ruoId), type, {
      path: ruoPath(target),
      key: event.key, code: event.code, repeat: event.repeat,
      location: event.location, isComposing: event.isComposing,
      ...ruoModifiers(event),
    });
  }, true);
}

for (const type of ["focus", "blur", "focusin", "focusout"]) {
  // focus/blur do not bubble: capture sees every target.
  document.addEventListener(type, (event) => {
    const target = ruoTarget(event);
    if (!target) return;
    sendEvent(Number(target.dataset.ruoId), type, {
      path: ruoPath(target),
      relatedTarget: ruoRelated(event),
    });
  }, true);
}

for (const type of ["input", "beforeinput", "change"]) {
  document.addEventListener(type, (event) => {
    const target = ruoTarget(event);
    if (!target) return;
    const field = event.target;
    sendEvent(Number(target.dataset.ruoId), type, {
      path: ruoPath(target),
      dom: true,
      data: event.data,
      value: field && "value" in field ? field.value : undefined,
      inputType: event.inputType,
      isComposing: event.isComposing,
    });
  }, true);
}

for (const type of ["submit", "reset", "invalid"]) {
  document.addEventListener(type, (event) => {
    const target = ruoTarget(event);
    if (!target) return;
    if (type !== "invalid" && ruoListens(target, type)) event.preventDefault();
    sendEvent(Number(target.dataset.ruoId), type, { path: ruoPath(target), dom: true });
  }, true);
}

for (const type of ["compositionstart", "compositionupdate", "compositionend"]) {
  document.addEventListener(type, (event) => {
    const target = ruoTarget(event);
    if (!target) return;
    sendEvent(Number(target.dataset.ruoId), type, {
      path: ruoPath(target), data: event.data,
    });
  });
}

function ruoTouchPoints(list, target) {
  const rect = target.getBoundingClientRect();
  return Array.from(list || []).map((touch) => ({
    identifier: touch.identifier,
    x: touch.clientX - rect.left, y: touch.clientY - rect.top,
    radiusX: touch.radiusX, radiusY: touch.radiusY, force: touch.force,
    rotationAngle: touch.rotationAngle, touchType: touch.touchType,
  }));
}

for (const type of ["touchstart", "touchmove", "touchend", "touchcancel"]) {
  document.addEventListener(type, (event) => {
    const target = ruoTarget(event);
    if (!target) return;
    sendEvent(Number(target.dataset.ruoId), type, {
      path: ruoPath(target),
      touches: ruoTouchPoints(event.touches, target),
      changedTouches: ruoTouchPoints(event.changedTouches, target),
      targetTouches: ruoTouchPoints(event.targetTouches, target),
      ...ruoModifiers(event),
    });
    if (ruoListens(target, type)) event.preventDefault();
  }, { passive: false });
}

for (const type of ["copy", "cut", "paste"]) {
  document.addEventListener(type, (event) => {
    const target = ruoTarget(event);
    if (!target) return;
    const clipboard = event.clipboardData;
    const selection = window.getSelection();
    const data = type === "paste"
      ? (clipboard ? clipboard.getData("text/plain") : "")
      : (selection ? selection.toString() : "");
    // A Ruo selection is not a DOM selection: the app publishes its text on
    // the node so copy and cut can reach the system clipboard.
    if (type !== "paste" && clipboard && target.dataset.ruoClipboard !== undefined) {
      clipboard.setData("text/plain", target.dataset.ruoClipboard);
    }
    sendEvent(Number(target.dataset.ruoId), type, {
      path: ruoPath(target),
      data,
      types: clipboard ? Array.from(clipboard.types) : [],
    });
    if (ruoListens(target, type)) event.preventDefault();
  });
}

for (const type of ["dragstart", "drag", "dragenter", "dragover", "dragleave", "drop", "dragend"]) {
  document.addEventListener(type, (event) => {
    const target = ruoTarget(event);
    if (!target) return;
    const transfer = event.dataTransfer;
    if ((type === "dragover" || type === "dragenter") && ruoListens(target, type)) {
      event.preventDefault();
    }
    sendEvent(Number(target.dataset.ruoId), type, {
      path: ruoPath(target),
      ...ruoPoint(target, event),
      button: event.button, buttons: event.buttons,
      relatedTarget: ruoRelated(event),
      data: transfer ? transfer.getData("text/plain") : "",
      types: transfer ? Array.from(transfer.types) : [],
      dropEffect: transfer ? transfer.dropEffect : "",
      effectAllowed: transfer ? transfer.effectAllowed : "",
    });
  }, true);
}

function sendScroll(type, event) {
  const target = ruoTarget(event);
  if (!target) return;
  const scroller = event.target === document ? document.scrollingElement : event.target;
  sendEvent(Number(target.dataset.ruoId), type, {
    path: ruoPath(target),
    scrollX: scroller ? scroller.scrollLeft : window.scrollX,
    scrollY: scroller ? scroller.scrollTop : window.scrollY,
  });
}

document.addEventListener("scroll", (event) => sendScroll("scroll", event), true);
document.addEventListener("scrollend", (event) => sendScroll("scrollend", event), true);

for (const type of ["animationstart", "animationend", "animationiteration", "animationcancel"]) {
  document.addEventListener(type, (event) => {
    const target = ruoTarget(event);
    if (!target) return;
    sendEvent(Number(target.dataset.ruoId), type, {
      path: ruoPath(target),
      animationName: event.animationName,
      elapsedTime: event.elapsedTime,
      pseudoElement: event.pseudoElement,
    });
  }, true);
}

for (const type of ["transitionrun", "transitionstart", "transitionend", "transitioncancel"]) {
  document.addEventListener(type, (event) => {
    const target = ruoTarget(event);
    if (!target) return;
    sendEvent(Number(target.dataset.ruoId), type, {
      path: ruoPath(target),
      propertyName: event.propertyName,
      elapsedTime: event.elapsedTime,
      pseudoElement: event.pseudoElement,
    });
  }, true);
}

function applyToBody(node, baseCss) {
  // The app root is <body> itself (body.app), not a child div.
  const base = { ...(baseCss || {}) };
  // The viewport minimum only fills a missing dimension, like the engine:
  // an explicit width/height on the app root wins, or the body would be
  // 100vw wide in the browser and 300px in the native engines.
  if (node.css && node.css.width !== undefined) delete base["min-width"];
  if (node.css && node.css.height !== undefined) delete base["min-height"];
  const merged = { ...base, ...(node.css || {}) };
  document.body.setAttribute("style", css(merged));
  if (node.role) document.body.dataset.ruoRole = node.role;
  document.body.className = node.className || "";
  if (node.press || node.events) {
    if (node.press) document.body.dataset.ruoPress = "";
    document.body.dataset.ruoId = node.id;
    if (node.events) document.body.dataset.ruoEvents = node.events.join(" ");
  }
}

function renderTree(tree) {
  // Root -> body; its first child is the app root, also mapped onto body.
  const nodes = tree.kind === "Root" ? tree.children : [tree];
  document.body.className = "";
  delete document.body.dataset.ruoPress;
  delete document.body.dataset.ruoId;
  delete document.body.dataset.ruoEvents;
  if (!nodes.length) {
    document.body.setAttribute("style", css(tree.css || {}));
    patchChildren(document.body, []);
    return;
  }
  const first = nodes[0];
  applyToBody(first, tree.kind === "Root" ? tree.css : null);
  patchChildren(document.body, [...(first.children || []), ...nodes.slice(1)]);
}

const CACHED_TREE = "ruo-tree";

function cacheTree(data) {
  try {
    localStorage.setItem(CACHED_TREE, data);
  } catch (error) {
    // Storage full or disabled: the app still works online.
  }
}

// Show the last known tree immediately (and offline), then follow the server.
try {
  const saved = localStorage.getItem(CACHED_TREE);
  if (saved) renderTree(JSON.parse(saved));
} catch (error) {}

function environmentQuery() {
  // What the browser observes, so @media rules and viewport units resolve
  // server-side exactly as they do here.
  const matches = (query) => (window.matchMedia(query).matches ? 1 : 0);
  return (
    "?dark=" + matches("(prefers-color-scheme: dark)") +
    "&reduce=" + matches("(prefers-reduced-motion: reduce)") +
    "&hover=" + matches("(hover: hover)") +
    "&fine=" + matches("(pointer: fine)") +
    "&w=" + Math.round(window.innerWidth) +
    "&h=" + Math.round(window.innerHeight)
  );
}

function connect() {
  const events = new EventSource("/events" + environmentQuery());
  events.onmessage = (message) => {
    cacheTree(message.data);
    renderTree(JSON.parse(message.data));
  };
  events.onerror = () => {
    events.close();
    setTimeout(connect, 1000);
  };
}
connect();

// Installable on a phone: the service worker caches the shell.
if ("serviceWorker" in navigator) {
  navigator.serviceWorker.register("/sw.js").catch(() => {});
}
</script>
</body>
</html>
"""


_FONT_FILES: dict[str, Path] = {}
_FONTS_READY = False


def _fontFiles() -> dict[str, Path]:
    """Font files served to the browser (fontconfig lookup, Linux).

    The native renderer shapes text with Adwaita Sans; serving the same file
    keeps line breaks and sizes identical in the browser.
    """
    global _FONTS_READY
    if _FONTS_READY:
        return _FONT_FILES
    _FONTS_READY = True
    for weight, query in (("regular", "Adwaita Sans"), ("bold", "Adwaita Sans:weight=bold")):
        try:
            result = subprocess.run(
                ["fc-match", query, "-f", "%{file}"],
                capture_output=True,
                text=True,
                timeout=2,
            )
        except (OSError, subprocess.SubprocessError):
            break
        path = Path(result.stdout.strip())
        if result.returncode == 0 and path.is_file():
            _FONT_FILES[weight] = path
    return _FONT_FILES


def _fontFaceCss() -> str:
    """@font-face rules for the fonts that exist on this machine."""
    fonts = _fontFiles()
    regular = fonts.get("regular")
    bold = fonts.get("bold")
    rules: list[str] = []
    if regular is not None:
        rules.append(
            '@font-face { font-family: "Adwaita Sans"; '
            'src: url("/font/regular"); font-weight: 100 900; }'
        )
    if bold is not None and bold != regular:
        rules.append(
            '@font-face { font-family: "Adwaita Sans"; src: url("/font/bold"); font-weight: bold; }'
        )
    return "\n  ".join(rules)


def _makeHandler(
    webApp: WebApp, pairing: PairingStore | None
) -> type[httpServer.BaseHTTPRequestHandler]:
    class Handler(httpServer.BaseHTTPRequestHandler):
        def log_message(self, format: str, *args: Any) -> None:
            pass  # keep the dev output clean

        def _json(self, data: dict[str, Any], status: int = 200) -> None:
            body = json.dumps(data).encode()
            self.send_response(status)
            self.send_header("Content-Type", "application/json")
            self.send_header("Content-Length", str(len(body)))
            self.end_headers()
            self.wfile.write(body)

        def do_GET(self) -> None:
            path = urlparse(self.path).path
            if path == "/go":
                # Pairing: the QR code carries the pairing token; the app itself
                # stays reachable for the browser preview.
                if pairing is None:
                    self.send_error(404)
                    return
                token = parse_qs(urlparse(self.path).query).get("token", [None])[0]
                if not pairing.redeem(token):
                    print(
                        "  Ruo Go   pairing token already used or expired: scan the new QR",
                        file=sys.stderr,
                        flush=True,
                    )
                    self.send_error(401)
                    return
                print("  Ruo Go   paired", file=sys.stderr, flush=True)
                self.send_response(302)
                self.send_header("Location", "/")
                self.end_headers()
                return
            if path == "/events":
                query = parse_qs(urlparse(self.path).query)
                if any(name in query for name in ("dark", "reduce", "hover", "fine", "w", "h")):
                    webApp.adoptBrowserEnvironment(query)
                self.send_response(200)
                self.send_header("Content-Type", "text/event-stream")
                self.send_header("Cache-Control", "no-cache")
                self.send_header("Connection", "keep-alive")
                self.end_headers()
                channel = webApp.subscribe()
                try:
                    for tree in self._stream(channel):
                        payload = json.dumps(tree).encode()
                        self.wfile.write(b"data: " + payload + b"\n\n")
                        self.wfile.flush()
                except (BrokenPipeError, ConnectionResetError):
                    pass
                finally:
                    webApp.unsubscribe(channel)
                return
            asset = _publicFile(webApp.public, path)
            if asset is not None:
                data = asset.read_bytes()
                self.send_response(200)
                self.send_header("Content-Type", _mimeType(asset))
                self.send_header("Content-Length", str(len(data)))
                self.end_headers()
                self.wfile.write(data)
                return
            if path == "/manifest.webmanifest":
                self._json(_manifest(webApp.public))
                return
            if path == "/source.zip":
                # Ruo Go's native runtime runs the project on the phone: it
                # needs the sources, not the rendered DOM.
                root = webApp.sourceRoot
                tag = _sourceTag(root) if root is not None else None
                if tag is not None and webApp.reloads:
                    tag = f"{tag}-{webApp.reloads}"
                if root is None or tag is None:
                    self.send_error(404)
                    return
                # Ruo Go polls with If-None-Match to hot-reload on change.
                if self.headers.get("If-None-Match") == tag:
                    self.send_response(304)
                    self.send_header("ETag", tag)
                    self.end_headers()
                    return
                source = _sourceZip(root)
                if source is None:
                    self.send_error(404)
                    return
                self.send_response(200)
                self.send_header("Content-Type", "application/zip")
                self.send_header("Content-Length", str(len(source)))
                self.send_header("ETag", tag)
                self.end_headers()
                self.wfile.write(source)
                print(
                    f"  Ruo Go   synced the sources ({len(source) // 1024} KiB)",
                    file=sys.stderr,
                    flush=True,
                )
                return
            if path == "/sw.js":
                data = _SERVICE_WORKER.encode("utf-8")
                self.send_response(200)
                self.send_header("Content-Type", "text/javascript; charset=utf-8")
                self.send_header("Content-Length", str(len(data)))
                self.end_headers()
                self.wfile.write(data)
                return
            if path == "/app.css":
                from ruo.css import globalCss

                data = globalCss().encode("utf-8")
                self.send_response(200)
                self.send_header("Content-Type", "text/css; charset=utf-8")
                self.send_header("Content-Length", str(len(data)))
                self.end_headers()
                self.wfile.write(data)
                return
            if path.startswith("/font/"):
                font = _fontFiles().get(path.rsplit("/", 1)[-1])
                if font is None:
                    self.send_error(404)
                    return
                data = font.read_bytes()
                self.send_response(200)
                self.send_header("Content-Type", "font/ttf")
                self.send_header("Content-Length", str(len(data)))
                self.end_headers()
                self.wfile.write(data)
                return
            body = _HTML.replace("/* @font-face */", _fontFaceCss()).encode()
            self.send_response(200)
            self.send_header("Content-Type", "text/html; charset=utf-8")
            self.send_header("Content-Length", str(len(body)))
            self.end_headers()
            self.wfile.write(body)

        def _stream(self, channel: queue.Queue[dict[str, Any]]) -> Iterator[dict[str, Any]]:
            while True:
                yield channel.get()

        def do_POST(self) -> None:
            path = urlparse(self.path).path
            try:
                length = int(self.headers.get("Content-Length") or 0)
            except ValueError:
                length = -1
            # Any device on the network can post: bound what is read.
            if not 0 <= length <= _POST_LIMIT:
                self._json({"error": "invalid length"}, 413)
                return
            raw = self.rfile.read(length) or b"{}"
            if path == "/native-log":
                # Ruo Go posts its native runtime errors here: the phone has
                # no console, the dev machine has a file.
                root = getattr(webApp, "sourceRoot", None)
                if root is None:
                    self._json({"error": "not found"}, 404)
                    return
                _appendNativeLog(root, raw)
                print(
                    "  Ruo Go   " + raw.decode("utf-8", "replace").strip(),
                    file=sys.stderr,
                    flush=True,
                )
                self._json({"ok": True})
                return
            if path != "/event":
                self._json({"error": "not found"}, 404)
                return
            try:
                payload = json.loads(raw)
            except json.JSONDecodeError:
                self._json({"error": "invalid json"}, 400)
                return
            if not isinstance(payload, dict):
                self._json({"error": "invalid payload"}, 400)
                return
            webApp.handleEvent(payload)
            self._json({"ok": True})

    return Handler


class _QuietServer(httpServer.ThreadingHTTPServer):
    """Threading HTTP server that stays quiet when a client disconnects.

    A browser that closes a tab or navigates away aborts its pending
    requests; the resulting BrokenPipeError/ConnectionResetError is normal
    and must not print a traceback in the dev terminal.
    """

    def handle_error(self, request: Any, client_address: Any) -> None:
        error = sys.exception()
        if isinstance(error, (BrokenPipeError, ConnectionResetError)):
            return
        super().handle_error(request, client_address)


def serve(
    app: Element | Callable[[], Element],
    *,
    styles: StyleSheet | Callable[[], StyleSheet] | None = None,
    host: str = "127.0.0.1",
    port: int = 8000,
    size: tuple[int, int] = (1280, 800),
    onReady: Callable[[str], None] | None = None,
    watch: str | Path | None = None,
    commands: bool = True,
    public: str | Path | None = None,
    pairing: PairingStore | None = None,
) -> None:
    """Render *app* and serve it over HTTP until interrupted.

    With *watch*, the sources under that directory are polled and the app is
    rebuilt (atomically) after every change. With *pairing*, the ``/go``
    endpoint accepts the one-time token of a Ruo Go client.
    """
    webApp = WebApp(app, styles, size)
    webApp.public = Path(public) if public is not None else None
    # Ruo Go's native runtime syncs the project from here (/source.zip).
    webApp.sourceRoot = Path(watch) if watch is not None else None
    webApp.render()
    httpd = _QuietServer((host, port), _makeHandler(webApp, pairing))
    url = f"http://{host}:{httpd.server_address[1]}/"
    stop = threading.Event()
    restoreKeys = _installCommands(webApp, httpd, pairing) if commands else (lambda: None)
    # Ruo Go finds the server on the LAN; a loopback-only preview has
    # nothing to announce.
    discovery = (
        DiscoveryResponder(httpd.server_address[1], socket.gethostname())
        if host not in ("127.0.0.1", "localhost", "::1")
        else None
    )
    if discovery is not None:
        discovery.start()
    if watch is not None:
        watcher = threading.Thread(
            target=_watch, args=(webApp, Path(watch), stop), name="ruo-web-watch", daemon=True
        )
        watcher.start()
    if onReady is not None:
        onReady(url)
    try:
        httpd.serve_forever()
    except KeyboardInterrupt:
        pass
    finally:
        stop.set()
        if discovery is not None:
            discovery.stop()
        restoreKeys()
        httpd.server_close()


_MIME_TYPES = {
    ".css": "text/css; charset=utf-8",
    ".html": "text/html; charset=utf-8",
    ".ico": "image/x-icon",
    ".js": "text/javascript; charset=utf-8",
    ".json": "application/json",
    ".png": "image/png",
    ".jpg": "image/jpeg",
    ".jpeg": "image/jpeg",
    ".svg": "image/svg+xml",
    ".txt": "text/plain; charset=utf-8",
    ".webp": "image/webp",
    ".woff2": "font/woff2",
}


def _manifest(public: Path | None) -> dict[str, Any]:
    """The web app manifest, with the icons found in the public directory."""
    icons: list[dict[str, Any]] = []
    if public is not None and public.is_dir():
        for name in sorted(public.iterdir()):
            suffix = name.suffix.lower()
            if suffix not in (".png", ".svg", ".webp"):
                continue
            icons.append(
                {
                    "src": f"/{name.name}",
                    "sizes": "any" if suffix == ".svg" else "512x512",
                    "type": _mimeType(name).split(";")[0],
                    "purpose": "any",
                }
            )
    if not icons:
        icons = [{"src": "/favicon.svg", "sizes": "any", "type": "image/svg+xml"}]
    return {
        "name": "Ruo",
        "short_name": "Ruo",
        "start_url": "/",
        "scope": "/",
        "display": "standalone",
        "orientation": "any",
        "background_color": "#09090B",
        "theme_color": "#09090B",
        "icons": icons,
    }


_SERVICE_WORKER = """\
// Ruo web shell: cache the page and its styles, never the live stream.
const CACHE = "ruo-shell-v1";
const SHELL = ["/", "/app.css"];

self.addEventListener("install", (event) => {
  event.waitUntil(caches.open(CACHE).then((cache) => cache.addAll(SHELL)));
  self.skipWaiting();
});

self.addEventListener("activate", (event) => {
  event.waitUntil(self.clients.claim());
});

self.addEventListener("fetch", (event) => {
  const url = new URL(event.request.url);
  // Live data must always hit the server.
  if (url.pathname === "/events" || url.pathname === "/event") return;
  if (event.request.mode === "navigate") {
    event.respondWith(
      fetch(event.request).catch(() => caches.match("/"))
    );
    return;
  }
  event.respondWith(
    caches.match(event.request).then((cached) => cached || fetch(event.request))
  );
});
"""


#: What Ruo Go never needs from a project: caches, environments, VCS data.
_SOURCE_SKIP = {
    ".git",
    ".hg",
    ".svn",
    ".venv",
    "venv",
    "__pycache__",
    ".pytest_cache",
    ".mypy_cache",
    ".ruff_cache",
    "node_modules",
    "tmp",
    ".ruo",
    "dist",
    "build",
    ".build",
}
#: A dev project's sources are small; anything bigger is not a source tree.
_SOURCE_LIMIT = 64 * 1024 * 1024


def _sourceFiles(root: Path) -> Iterator[Path]:
    """The files Ruo Go syncs from *root*: no caches, environments or VCS."""
    for directory, dirnames, filenames in os.walk(root):
        dirnames[:] = sorted(
            name for name in dirnames if name not in _SOURCE_SKIP and not name.endswith(".egg-info")
        )
        for name in sorted(filenames):
            if name.endswith((".pyc", ".pyo")):
                continue
            path = Path(directory) / name
            if path.is_file():
                yield path


_POST_LIMIT = 1_000_000


def _sourceTag(root: Path) -> str | None:
    """A stable tag of the source tree, for ``If-None-Match`` polling."""
    if not root.is_dir():
        return None
    digest = hashlib.sha1()
    for path in _sourceFiles(root):
        stat = path.stat()
        digest.update(f"{path.relative_to(root)}:{stat.st_mtime_ns}:{stat.st_size}".encode())
    return digest.hexdigest()


def _sourceZip(root: Path) -> bytes | None:
    """The project sources as a zip, for Ruo Go's native runtime.

    Skips caches, virtualenvs and VCS metadata; None when the tree is too big.
    """
    if not root.is_dir():
        return None
    buffer = BytesIO()
    total = 0
    with zipfile.ZipFile(buffer, "w", zipfile.ZIP_DEFLATED) as archive:
        for path in _sourceFiles(root):
            total += path.stat().st_size
            if total > _SOURCE_LIMIT:
                return None
            archive.write(path, path.relative_to(root))
    return buffer.getvalue()


def _appendNativeLog(root: Path, raw: bytes) -> Path:
    """Append Ruo Go's native runtime report to the project's log."""
    log = root / ".ruo" / "native.log"
    log.parent.mkdir(parents=True, exist_ok=True)
    with log.open("ab") as file:
        file.write(raw[:1_000_000] + b"\n")
    return log


def _mimeType(path: Path) -> str:
    return _MIME_TYPES.get(path.suffix.lower(), "application/octet-stream")


def _publicFile(public: Path | None, urlPath: str) -> Path | None:
    """The file of the public directory behind *urlPath*, if any.

    Files are served both at their own name (``/logo.svg``, Vite-style) and
    under ``/public/`` (``/public/logo.svg``, the path app code uses).
    """
    if public is None:
        return None
    root = public.resolve()
    relative = urlPath.lstrip("/")
    if relative.startswith("public/"):
        relative = relative[len("public/") :]
    if not relative or relative.endswith("/"):
        return None
    candidate = (root / relative).resolve()
    if candidate != root and root not in candidate.parents:
        return None
    return candidate if candidate.is_file() else None


def _installCommands(
    webApp: WebApp, httpd: httpServer.ThreadingHTTPServer, pairing: PairingStore | None = None
) -> Callable[[], None]:
    """Expo-style keys for the web dev server: Ruo Go, reload, help, quit."""
    from ruo.devkeys import installKeyCommands

    def webUrl() -> str:
        return f"http://{localAddress()}:{httpd.server_address[1]}/"

    def goBase() -> str:
        return f"ruo://{localAddress()}:{httpd.server_address[1]}"

    def menu() -> None:
        rows = []
        if pairing is not None:
            rows += [
                ("i", "open iOS (simulator or iPhone)"),
                ("a", "open Android (emulator or device)"),
            ]
        rows += [
            ("w", "show the web URL"),
            ("r", "reload"),
            ("h", "show all commands"),
            ("q", "quit"),
        ]
        colors = sys.stderr.isatty() and os.environ.get("TERM", "") not in ("", "dumb")
        lines = [""]
        for key, label in rows:
            shown = f"\x1b[1;36m{key}\x1b[0m" if colors else key
            lines.append(f"  \u203a Press {shown} \u2502 {label}")
        lines.append("")
        print("\n".join(lines), file=sys.stderr, flush=True)

    def banner() -> None:
        """The QR code of the pairing address, then the command menu."""
        if pairing is not None:
            # The token only travels inside the QR code, never in the text:
            # scanning it opens /go, which redeems the token once and
            # redirects to the app.
            print("", file=sys.stderr)
            print(terminalQr(pairing.address(goBase() + "/go")), file=sys.stderr)
            print(f"  Ruo Go   {goBase()}", file=sys.stderr, flush=True)
        menu()

    pending: list[tuple[str, list[Device]]] = []

    def openTarget(target: str, devices: list[Device], index: int | None = None) -> None:
        """Open the project URL on the chosen device, or the platform default."""
        device = devices[index] if index is not None else (devices[0] if devices else None)
        url = webUrl()
        # The project URL, not the Ruo Go pairing one: i/a only drive the
        # platform tooling, installed or not.
        problem = launchTarget(target, url, device)
        if problem is None:
            print(f"  opened {target} at {url}", file=sys.stderr, flush=True)
        else:
            # The tool's own error, then the next step. The QR stays one key
            # away (h) instead of flooding the terminal.
            print(f"  {problem}", file=sys.stderr, flush=True)
            print(f"  {launchHint(target, devices)}", file=sys.stderr, flush=True)

    def command(key: str) -> None:
        key = key.lower()
        if pending:
            target, devices = pending.pop()
            if key.isdigit() and 1 <= int(key) <= len(devices):
                openTarget(target, devices, int(key) - 1)
                return
        if key == "r":
            webApp.reloads += 1
            started = time.perf_counter()
            if webApp.rebuild():
                elapsed = (time.perf_counter() - started) * 1000
                print(f"[ruo] reloaded in {elapsed:.0f} ms", file=sys.stderr, flush=True)
            else:
                print("[ruo] reload failed - showing the error", file=sys.stderr, flush=True)
        elif key in ("i", "a"):
            target = "android" if key == "a" else "ios"
            devices = androidDevices() if target == "android" else iosDevices()
            names = ", ".join(device.name for device in devices) or "none found"
            print(f"  {target}: {names}", file=sys.stderr, flush=True)
            if len(devices) > 1:
                for number, device in enumerate(devices, 1):
                    print(f"  {number}) {device.name}", file=sys.stderr, flush=True)
                print("  press a number to choose the device", file=sys.stderr, flush=True)
                pending.append((target, devices))
            else:
                openTarget(target, devices)
        elif key == "w":
            url = webUrl()
            if not webbrowser.open(url):
                print(f"  web      {url}", file=sys.stderr, flush=True)
        elif key in ("h", "?"):
            banner()
        elif key == "q":
            httpd.shutdown()

    restore = installKeyCommands(command)
    banner()
    return restore


def _snapshot(root: Path) -> dict[Path, float]:
    files = [*root.rglob("*.py"), *root.rglob("*.css")]
    return {
        path: path.stat().st_mtime
        for path in files
        if "__pycache__" not in path.parts and ".ruo" not in path.parts
    }


def _purgeModules(root: Path) -> None:
    resolved = root.resolve()
    for name, module in list(sys.modules.items()):
        modulePath = getattr(module, "__file__", None)
        if not modulePath:
            continue
        try:
            path = Path(modulePath).resolve()
        except OSError:
            continue
        if resolved in path.parents or path == resolved:
            sys.modules.pop(name, None)


def _watch(webApp: WebApp, root: Path, stop: threading.Event, interval: float = 0.4) -> None:
    """Rebuild the app after file changes, atomically.

    A change is only applied once the files stop changing (editors write in
    several steps), and only if the new tree renders.
    """
    mtimes = _snapshot(root)
    while not stop.wait(interval):
        current = _snapshot(root)
        if current == mtimes:
            continue
        # Debounce: wait until the writes settle.
        while not stop.is_set():
            if stop.wait(0.15):
                return
            settled = _snapshot(root)
            if settled == current:
                break
            current = settled
        changed = sorted(
            str(path.relative_to(root)) for path in current if mtimes.get(path) != current[path]
        ) or ["files"]
        mtimes = current
        _purgeModules(root)
        print(f"[ruo] change: {', '.join(changed[:3])} - reloading...", file=sys.stderr, flush=True)
        started = time.perf_counter()
        if webApp.refresh():
            elapsed = (time.perf_counter() - started) * 1000
            print(f"[ruo] hot reloaded in {elapsed:.0f} ms", file=sys.stderr, flush=True)
        else:
            print("[ruo] reload failed - showing the error", file=sys.stderr, flush=True)
