# Ruo Go for iOS

The native iOS shell of Ruo Go: a SwiftUI app whose web view shows the Ruo app
served by `ruo start` (`ruo://<machine>:<port>`).

## Build

Needs [xtool](https://github.com/xtool-org/xtool) with the Darwin SDK and a
Swift toolchain.

```bash
xtool dev build          # -> xtool/RuoGo.app
```

## Run on a device

Connect the iPhone (Developer Mode on), then:

```bash
xtool dev                # builds, signs and installs, then launches
xtool devices            # lists connected devices
```

Signing uses the Apple ID configured with `xtool auth login`.

## Connect

The app starts on the address stored in `ruo.address` (default
`ruo://127.0.0.1:8000`). Enter the `ruo://` address printed by `ruo start`
(Ruo Go / desktop terminal) and press **Connect**, or scan the terminal QR
code: it encodes `ruo://machine:port`, and the `ruo` URL scheme opens Ruo Go
on that address. The refresh button reloads the web view.

Local http is allowed through `NSAllowsLocalNetworking` (see `Info.plist`).
