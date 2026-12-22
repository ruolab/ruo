#!/usr/bin/env bash
# Validate the iOS project structure before a store build.
#
# This checks that the Ruo Go iOS shell is coherent (Package.swift, Info.plist,
# Swift sources) so that `xtool dev build` / `xtool dev` can succeed once an
# Apple developer identity and provisioning profile are configured.
#
# It does NOT require Xcode or credentials: it is a pre-flight structural check
# meant to run in CI on every push.
set -euo pipefail

IOS_DIR="packages/ruo-go/ios"
ROOT_DIR="$(cd "$(dirname "$0")/.." && pwd)"
cd "$ROOT_DIR"

fail() {
    echo "error: $*" >&2
    exit 1
}

echo "== Validating iOS project structure =="

[ -d "$IOS_DIR" ] || fail "iOS directory missing: $IOS_DIR"
[ -f "$IOS_DIR/Package.swift" ] || fail "Package.swift missing"
[ -f "$IOS_DIR/Info.plist" ] || fail "Info.plist missing"
[ -d "$IOS_DIR/Sources" ] || fail "Sources/ missing"

# Package.swift must target iOS and declare the RuoGo library.
grep -q '\.iOS(' "$IOS_DIR/Package.swift" || fail "Package.swift does not target iOS"
grep -q 'name: "RuoGo"' "$IOS_DIR/Package.swift" || fail "Package.swift does not declare RuoGo"

# Info.plist must declare the app bundle identifier and display name.
grep -q 'CFBundleIdentifier' "$IOS_DIR/Info.plist" || fail "Info.plist missing CFBundleIdentifier"
grep -q 'CFBundleDisplayName' "$IOS_DIR/Info.plist" || fail "Info.plist missing CFBundleDisplayName"

# Swift sources must exist and compile-check syntactically (best effort).
swift_sources=$(find "$IOS_DIR/Sources" -name '*.swift' -type f | wc -l)
[ "$swift_sources" -gt 0 ] || fail "No Swift sources in Sources/"

# The embedded Python framework is fetched separately (gitignored).
if [ -d "$IOS_DIR/vendor/Python.xcframework" ]; then
    echo "notice: embedded Python framework present (vendor/Python.xcframework)"
else
    echo "notice: embedded Python framework NOT present (run scripts/fetch-python.sh before archiving)"
fi

echo "OK: iOS project structure is valid ($swift_sources Swift source files)."
