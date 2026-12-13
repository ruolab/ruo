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

import json
import os
import queue
import subprocess
import sys
import threading
import time
import traceback
from collections.abc import Callable, Iterator
from http import server as httpServer
from pathlib import Path
from typing import Any
from urllib.parse import urlparse

from ruo.element import Element
from ruo.layout import Size
from ruo.runtime import Root
from ruo.style import StyleSheet
from ruo_web import WebBackend, serialize

__all__ = ["WebApp", "serve"]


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
        self.viewport = Size(*size)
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
        self.subscribers: list[queue.Queue[dict[str, Any]]] = []
        self.lock = threading.Lock()
        # Renders happen from HTTP handlers and the reload thread: serialize
        # them so a tree is never half-updated.
        self.renderLock = threading.Lock()

    def setViewport(self, width: int, height: int) -> bool:
        """Resize the layout to the browser viewport (media queries, wrapping)."""
        size = Size(max(width, 1), max(height, 1))
        # Remembered so a rebuild (r) or the error overlay keeps the browser's
        # size instead of falling back to the configured default.
        self.viewport = size
        if size == self.root.size:
            return False
        self.root.setSize(size)
        self.publish()
        return True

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
                size=self.viewport,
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
        # never falls below the viewport (100dvh is the fallback when the
        # parent has no definite height).
        for child in tree.get("children", []):
            css = child.setdefault("css", {})
            css.setdefault("width", "100%")
            css.setdefault("min-width", "100vw")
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

    def unsubscribe(self, channel: queue.Queue[dict[str, Any]]) -> None:
        with self.lock:
            if channel in self.subscribers:
                self.subscribers.remove(channel)

    def handleEvent(self, payload: dict[str, Any]) -> None:
        nodeId = payload.get("id")
        kind = payload.get("type")
        if not isinstance(nodeId, int):
            return
        changed = False
        if kind == "press":
            changed = self.backend.press(nodeId)
        elif kind == "change":
            changed = self.backend.change(nodeId, str(payload.get("value") or ""))
        if changed:
            with self.renderLock:
                self.render()
                self.publish()


_HTML = """<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>Ruo</title>
<style>
  /* @font-face */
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
    [data-ruo="error-overlay"] {
      justify-content: center !important;
      padding: 24px !important;
    }
    [data-ruo="error-sheet"] {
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

function sendEvent(id, type, value) {
  fetch("/event", {
    method: "POST",
    headers: { "Content-Type": "application/json" },
    body: JSON.stringify({ id, type, value }),
  });
}

function renderNode(node) {
  if (node.text !== undefined) {
    return document.createTextNode(node.text);
  }
  let el;
  switch (node.kind) {
    case "Text": el = document.createElement("span"); break;
    case "Input":
    case "TextInput": el = document.createElement("input"); break;
    case "Button": el = document.createElement("button"); break;
    case "Link": el = document.createElement("a"); break;
    case "Image":
      el = document.createElement("span");
      if (node.src && node.src.trim().startsWith("<svg")) {
        el.innerHTML = node.src;
      } else if (node.src) {
        const img = document.createElement("img");
        img.src = node.src;
        el.appendChild(img);
      }
      break;
    default: el = document.createElement("div");
  }
  if (node.css) el.setAttribute("style", css(node.css));
  if (node.kind === "Text") el.dataset.ruoText = "";
  if (node.role) el.dataset.ruo = node.role;
  if (node.press) {
    // One delegated listener on <body> handles every press.
    el.dataset.ruoPress = "";
    el.dataset.ruoId = node.id;
  }
  if (node.kind === "Input" || node.kind === "TextInput") {
    el.value = node.value || "";
    el.placeholder = node.placeholder || "";
    if (node.change) {
      el.addEventListener("input", () => sendEvent(node.id, "change", el.value));
    }
  }
  for (const child of node.children || []) el.appendChild(renderNode(child));
  return el;
}

document.body.addEventListener("click", (event) => {
  const pressed = event.target.closest("[data-ruo-press]");
  if (!pressed) return;
  event.stopPropagation();
  sendEvent(Number(pressed.dataset.ruoId), "press");
});

function applyToBody(node, baseCss) {
  // The app root is <body> itself (body.app), not a child div.
  const merged = { ...(baseCss || {}), ...(node.css || {}) };
  document.body.setAttribute("style", css(merged));
  if (node.role) document.body.dataset.ruo = node.role;
  if (node.press) {
    document.body.dataset.ruoPress = "";
    document.body.dataset.ruoId = node.id;
  }
}

function renderTree(tree) {
  // Root -> body; its first child is the app root, also mapped onto body.
  const nodes = tree.kind === "Root" ? tree.children : [tree];
  document.body.replaceChildren();
  document.body.className = "";
  if (!nodes.length) {
    document.body.setAttribute("style", css(tree.css || {}));
    return;
  }
  const first = nodes[0];
  applyToBody(first, tree.kind === "Root" ? tree.css : null);
  for (const child of first.children || []) document.body.appendChild(renderNode(child));
  for (const extra of nodes.slice(1)) document.body.appendChild(renderNode(extra));
}

function reportViewport() {
  fetch("/resize", {
    method: "POST",
    headers: { "Content-Type": "application/json" },
    body: JSON.stringify({ width: window.innerWidth, height: window.innerHeight }),
  });
}

let resizeTimer = null;
window.addEventListener("resize", () => {
  clearTimeout(resizeTimer);
  resizeTimer = setTimeout(reportViewport, 120);
});
reportViewport();

function connect() {
  // A reconnect or reload must not lose the browser's viewport size.
  reportViewport();
  const events = new EventSource("/events");
  events.onmessage = (message) => renderTree(JSON.parse(message.data));
  events.onerror = () => {
    events.close();
    setTimeout(connect, 1000);
  };
}
connect();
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


def _makeHandler(webApp: WebApp) -> type[httpServer.BaseHTTPRequestHandler]:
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
            if path == "/events":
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
            length = int(self.headers.get("Content-Length") or 0)
            raw = self.rfile.read(length) or b"{}"
            if path == "/resize":
                try:
                    payload = json.loads(raw)
                    width = int(payload.get("width", 0))
                    height = int(payload.get("height", 0))
                except (json.JSONDecodeError, TypeError, ValueError):
                    self._json({"error": "invalid payload"}, 400)
                    return
                webApp.setViewport(width, height)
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
) -> None:
    """Render *app* and serve it over HTTP until interrupted.

    With *watch*, the sources under that directory are polled and the app is
    rebuilt (atomically) after every change.
    """
    webApp = WebApp(app, styles, size)
    webApp.public = Path(public) if public is not None else None
    webApp.render()
    httpd = httpServer.ThreadingHTTPServer((host, port), _makeHandler(webApp))
    url = f"http://{host}:{httpd.server_address[1]}/"
    stop = threading.Event()
    restoreKeys = _installCommands(webApp, httpd) if commands else (lambda: None)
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


def _installCommands(webApp: WebApp, httpd: httpServer.ThreadingHTTPServer) -> Callable[[], None]:
    """Expo-style keys for the web dev server: reload, help, quit."""
    from ruo.devkeys import installKeyCommands

    def menu() -> None:
        rows = [("r", "reload"), ("h", "show all commands"), ("q", "quit")]
        colors = sys.stderr.isatty() and os.environ.get("TERM", "") not in ("", "dumb")
        lines = [""]
        for key, label in rows:
            shown = f"\x1b[1;36m{key}\x1b[0m" if colors else key
            lines.append(f"  \u203a Press {shown} \u2502 {label}")
        lines.append("")
        print("\n".join(lines), file=sys.stderr, flush=True)

    def command(key: str) -> None:
        key = key.lower()
        if key == "r":
            started = time.perf_counter()
            if webApp.rebuild():
                elapsed = (time.perf_counter() - started) * 1000
                print(f"[ruo] reloaded in {elapsed:.0f} ms", file=sys.stderr, flush=True)
            else:
                print("[ruo] reload failed - showing the error", file=sys.stderr, flush=True)
        elif key in ("h", "?"):
            menu()
        elif key == "q":
            httpd.shutdown()

    restore = installKeyCommands(command)
    menu()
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
