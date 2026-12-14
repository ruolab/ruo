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
`ruo://127.0.0.1:8000`). Three ways in:

- **Scan QR Code** in the app: the camera reads the terminal QR code printed
  by `ruo start` (`ruo://machine:port` with its one-time token);
- the terminal QR code scanned by the system Camera app: the `ruo` URL scheme
  opens Ruo Go on that address;
- type the address printed by `ruo start` and press **Connect**.

Opened projects are kept under **Recent**, with their web app icon when it
has one. **On this network** lists the Ruo servers found by a UDP broadcast
(pull to refresh). In a project, nothing but the app is shown: **shake** for
the dev menu (Reload, Copy Address, Open in Browser, Go Home) - or use the
small menu button when VoiceOver / Switch Control is on.

Local http is allowed through `NSAllowsLocalNetworking`, and the scanner
through `NSCameraUsageDescription` (see `Info.plist`).

## Native Python

The shell embeds CPython (`PythonRuntime.swift`), linked from the official
iOS XCframework. The framework is not committed:

```bash
bash scripts/fetch-python.sh   # -> vendor/Python.xcframework (gitignored)
```

The script downloads the stable Python from python.org, adds the module map
SwiftPM needs and bundles the stdlib inside the framework, so xtool embeds
and signs it with the code. `Py_Initialize` runs at launch; the Diagnostics
tab shows the embedded interpreter's version.
