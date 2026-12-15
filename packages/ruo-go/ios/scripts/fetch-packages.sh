#!/usr/bin/env bash
# Install the Python packages the native renderer needs into the iOS bundle.
#
# The bundle embeds Python 3.15 (fetch-python.sh); packages go to its
# site-packages so xtool ships them with the app.
set -euo pipefail
cd "$(dirname "$0")/.."

PYTHON=3.15
SITE="vendor/Python.xcframework/ios-arm64/Python.framework/python/lib/python${PYTHON}/site-packages"
LOCK=../../../uv.lock

mkdir -p "$SITE"

# Pure-Python packages resolve against macOS; the iOS binary wheels below
# replace what macOS would pick.
uv pip install --target "$SITE" --python-platform macos --python-version "$PYTHON" \
    --no-deps toga
uv pip install --target "$SITE" --python-platform macos --python-version "$PYTHON" \
    toga-core toga-ios rubicon-objc

# cffi ships per-platform binary wheels: take the iOS device one from the lock.
CFFI=$(grep -o 'https://[^"]*cffi-[^"]*cp315-cp315-ios_13_0_arm64_iphoneos\.whl' "$LOCK" | head -1)
if [ -n "$CFFI" ]; then
    rm -rf "$SITE"/cffi "$SITE"/cffi-*.dist-info "$SITE"/_cffi_backend*
    curl -fsSL -o vendor/cffi.whl "$CFFI"
    unzip -q -o vendor/cffi.whl -d "$SITE"
    rm vendor/cffi.whl
fi

# Ruo itself, as the app code imports it (sources only, no metadata needed).
cp -R ../../../packages/ruo/src/ruo "$SITE/"
cp -R ../../../packages/ruo-toga/src/ruo_toga "$SITE/"
cp -R ../../../packages/ruo-router/src/ruo_router "$SITE/"
cp -R ../../../packages/ruo-lang/src/ruo_lang "$SITE/"
# The CSS renderer; it paints through pycairo (scripts/build-cairo.sh).
cp -R ../../../packages/ruo-skia/src/ruo_skia "$SITE/"
find "$SITE/ruo" "$SITE/ruo_toga" "$SITE/ruo_router" "$SITE/ruo_lang" "$SITE/ruo_skia" -name __pycache__ -type d -exec rm -rf {} +
