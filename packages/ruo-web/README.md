# ruo-web

Web backend for Ruo: the Python app runs on a server and streams a DOM tree to
the browser, which paints it with native HTML and CSS.

```bash
uv run ruo start --backend web
```

- The app keeps its state and event handlers in Python (`HostConfig`).
- The browser is a thin client: it renders the serialized tree as DOM, with the
  Ruo `Style` mapped to CSS, and posts events back.
- Updates flow over Server-Sent Events; the first frame is sent immediately, so
  the page shows content while later updates stream in.
- No WASM is needed for this mode; a static (Pyodide) mode can reuse the same
  protocol later.
