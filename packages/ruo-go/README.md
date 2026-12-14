# ruo-go

Ruo Go is the mobile client of a Ruo dev server: it connects to the
`ruo://<machine>:<port>` address the desktop terminal prints and shows the app.

## Current state

The client runs today as an installable PWA served by `ruo-web` (manifest,
service worker, offline shell, bottom navigation). This package holds the
tool-independent part:

- `parseRuoUrl`: `ruo://machine:port` -> the web address;
- `tokenFromUrl`: the one-time pairing token carried by a QR address;
- `RuoGoSession`: the dev-server session (web and events URLs);
- `MobileHost`: the contract a native shell implements;
- `RuoGoApp`: resolves the address and hands it to the host.

## Native host

The iOS shell lives in `ios/`: a SwiftUI app with a `WKWebView`, built with
[xtool](https://github.com/xtool-org/xtool) on Linux (`xtool dev build`).
It shows the Ruo app served by `ruo start`; the address is entered in the app
and kept across launches.

| Platform | Python | UI |
| --- | --- | --- |
| iOS | none needed (the web view runs the app) | `WKWebView` (`ios/`) |
| Android | planned | Android WebView |
| Desktop fallback | the system Python | `ruo-web` in the browser |

The host implements `MobileHost.openUrl` with its web view, and keeps the
`ruo-web` server reachable (same network as the dev machine). Deep links
(`ruo://` URL scheme) feed `RuoGoApp.connect`.

## Develop

```bash
uv run pytest packages/ruo-go
```
