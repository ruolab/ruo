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
import queue
import threading
from collections.abc import Callable, Iterator
from http import server as httpServer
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
        self.backend = WebBackend()
        self.container = self.backend.createInstance(
            "View", {"style": __import__("ruo").style.Style(width=size[0], height=size[1])}
        )
        self.root = Root(
            self.backend,
            self.container,
            size=Size(*size),
            styles=styles() if callable(styles) else styles,
        )
        self.subscribers: list[queue.Queue[dict[str, Any]]] = []
        self.lock = threading.Lock()

    def currentTree(self) -> dict[str, Any]:
        return serialize(self.container)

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
            self.render()
            self.publish()


_HTML = """<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>Ruo</title>
<style>
  html, body { margin: 0; height: 100%; font-family: "Adwaita Sans", system-ui, sans-serif; }
  #app { height: 100%; }
  [data-ruo-press] { cursor: pointer; }
  [data-ruo-text] { display: inline; }
  /* Native controls must not add their own chrome (react-native-web resets). */
  button, input, textarea, a {
    font: inherit; color: inherit; margin: 0; padding: 0;
    border: none; outline: none; background: transparent; text-decoration: none;
  }
  input::placeholder { color: inherit; opacity: 0.6; }
</style>
</head>
<body>
<div id="app"></div>
<script>
const app = document.getElementById("app");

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
  if (node.press) {
    el.dataset.ruoPress = "";
    el.addEventListener("click", (event) => {
      event.stopPropagation();
      sendEvent(node.id, "press");
    });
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

function renderTree(tree) {
  app.replaceChildren(renderNode(tree));
}

function connect() {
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
            body = _HTML.encode()
            self.send_response(200)
            self.send_header("Content-Type", "text/html; charset=utf-8")
            self.send_header("Content-Length", str(len(body)))
            self.end_headers()
            self.wfile.write(body)

        def _stream(self, channel: queue.Queue[dict[str, Any]]) -> Iterator[dict[str, Any]]:
            while True:
                yield channel.get()

        def do_POST(self) -> None:
            if urlparse(self.path).path != "/event":
                self._json({"error": "not found"}, 404)
                return
            length = int(self.headers.get("Content-Length") or 0)
            try:
                payload = json.loads(self.rfile.read(length) or b"{}")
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
) -> None:
    """Render *app* and serve it over HTTP until interrupted."""
    webApp = WebApp(app, styles, size)
    webApp.render()
    httpd = httpServer.ThreadingHTTPServer((host, port), _makeHandler(webApp))
    url = f"http://{host}:{httpd.server_address[1]}/"
    if onReady is not None:
        onReady(url)
    try:
        httpd.serve_forever()
    except KeyboardInterrupt:
        pass
    finally:
        httpd.server_close()
