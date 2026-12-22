#!/usr/bin/env bash
# Validate the Android project structure before a store build.
#
# The Android shell of Ruo Go lives under packages/ruo-go/android/: a Gradle
# application module whose WebView shows the Ruo app served by `ruo start`
# (the same role as the iOS shell). This pre-flight check verifies the
# structure needed for a Google Play Store build (applicationId, versioning,
# manifest, launcher activity and icon, local-network config).
#
# It does NOT require the Android SDK, Gradle, or credentials: it is a
# structural check meant to run in CI on every push.
set -euo pipefail

ANDROID_DIR="packages/ruo-go/android"
ROOT_DIR="$(cd "$(dirname "$0")/.." && pwd)"
cd "$ROOT_DIR"

fail() {
    echo "error: $*" >&2
    exit 1
}

echo "== Validating Android project structure =="

[ -d "$ANDROID_DIR" ] || fail "Android directory missing: $ANDROID_DIR"
[ -f "$ANDROID_DIR/settings.gradle.kts" ] || fail "settings.gradle.kts missing"
[ -f "$ANDROID_DIR/build.gradle.kts" ] || fail "build.gradle.kts missing"

# build.gradle.kts must declare applicationId and versioning.
grep -q 'applicationId' "$ANDROID_DIR/build.gradle.kts" || fail "build.gradle.kts missing applicationId"
grep -qE 'versionCode' "$ANDROID_DIR/build.gradle.kts" || fail "build.gradle.kts missing versionCode"
grep -qE 'versionName' "$ANDROID_DIR/build.gradle.kts" || fail "build.gradle.kts missing versionName"

# AndroidManifest must declare the launcher activity and the ruo scheme.
MANIFEST="$ANDROID_DIR/src/main/AndroidManifest.xml"
[ -f "$MANIFEST" ] || fail "AndroidManifest.xml missing"
grep -q 'namespace = ' "$ANDROID_DIR/build.gradle.kts" || fail "build.gradle.kts missing namespace"
grep -q 'android.intent.action.MAIN' "$MANIFEST" || fail "AndroidManifest.xml missing launcher activity"
grep -q 'android:scheme="ruo"' "$MANIFEST" || fail "AndroidManifest.xml missing ruo URL scheme"

# androidX must be enabled for WebView-based Android shells.
grep -q 'android.useAndroidX=true' "$ANDROID_DIR/gradle.properties" || \
    fail "gradle.properties missing android.useAndroidX=true"

# The Kotlin entry point must exist.
find "$ANDROID_DIR/src/main" -name 'MainActivity.kt' -type f | grep -q . || fail "MainActivity.kt missing"

# Cleartext local networking must be allowed for the dev server.
[ -f "$ANDROID_DIR/src/main/res/xml/network_security_config.xml" ] || \
    fail "network_security_config.xml missing (local http would be blocked)"

# Launcher icon must exist (mipmap or drawable, any density).
find "$ANDROID_DIR/src/main/res" \( -path '*mipmap*' -o -path '*drawable*' \) \
    -name 'ic_launcher*' -type f | grep -q . || fail "launcher icon missing"

echo "OK: Android project structure is valid."
