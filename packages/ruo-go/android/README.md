# Ruo Go for Android

The Android **development client** of Ruo Go: a WebView app showing the Ruo
app served by `ruo start` (the same role as the iOS shell in `../ios/`, which
also displays the app in a `WKWebView` after embedding CPython).

This is a development convenience, not the native rendering path: the Ruo
core renders natively through host backends (Skia canvas, Toga widgets,
headless), and the native mobile renderer lives in
`ruo_skia.uikit` (`Session` + `UIKitHost`, iOS/UIKit today). An Android
native host would embed CPython and paint the same Skia session.

## Build

Needs the Android SDK and Gradle (or the Gradle wrapper once generated):

```bash
cd packages/ruo-go/android
gradle assembleDebug          # -> build/outputs/apk/debug/*.apk
gradle bundleRelease          # -> build/outputs/bundle/release/*.aab (Play Store)
```

## Run on a device / emulator

```bash
gradle installDebug
adb shell am start -a android.intent.action.VIEW -d "ruo://192.168.1.10:8000"
```

The app starts on the emulator loopback (`http://10.0.2.2:8000`, which reaches
the host machine's `ruo start`) or on the `ruo://host:port` address from the
intent.

## Store

`scripts/deploy_store.sh <version>` runs the pre-deployment checks
(including `scripts/validate_android.sh`) and prints the upload steps. The
Play Console service account and signing key are never committed.
