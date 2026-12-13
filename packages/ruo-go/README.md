# ruo-go

Ruo Go is the mobile client of a Ruo dev server: it connects to the
`ruo://<machine>:<port>` address the desktop terminal prints and shows the app.

## Current state

The client runs today as an installable PWA served by `ruo-web` (manifest,
service worker, offline shell, bottom navigation). This package holds the
tool-independent part:

- `parseRuoUrl`: `ruo://machine:port` -> the web address;
- `RuoGoSession`: the dev-server session (web and events URLs);
- `MobileHost`: the contract a native shell implements;
- `RuoGoApp`: resolves the address and hands it to the host.

## Native host plan

A native shell embeds Python and a web view:

| Platform | Python | UI |
| --- | --- | --- |
| Android | Chaquopy (or BeeWare's `briefcase`) | Android WebView |
| iOS | BeeWare `Python-Apple-support` | `WKWebView` |
| Desktop fallback | the system Python | `ruo-web` in the browser |

The host implements `MobileHost.openUrl` with its web view, and keeps the
`ruo-web` server reachable (same network as the dev machine). Deep links
(`ruo://` intent / URL scheme) feed `RuoGoApp.connect`.

## Develop

```bash
uv run pytest packages/ruo-go
```
