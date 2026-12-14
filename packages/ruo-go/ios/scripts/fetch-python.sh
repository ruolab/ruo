#!/usr/bin/env bash
# Fetch the CPython iOS XCframework embedded by the Ruo Go shell.
#
# The xcframework is not committed (vendor/ is ignored): run this once, from
# anywhere. Only the device slice gets the module map SwiftPM needs, since
# only arm64-apple-ios is built here.
set -euo pipefail
cd "$(dirname "$0")/.."

PYTHON=3.15.3
URL="https://www.python.org/ftp/python/${PYTHON}/python-${PYTHON}-iOS-XCframework.tar.gz"

if [ ! -d vendor/Python.xcframework ]; then
    mkdir -p vendor
    curl -fsSL -o vendor/python-ios.tar.gz "$URL"
    tar xzf vendor/python-ios.tar.gz -C vendor
    rm vendor/python-ios.tar.gz
fi

MODULES=vendor/Python.xcframework/ios-arm64/Python.framework/Modules
if [ ! -f "$MODULES/module.modulemap" ]; then
    mkdir -p "$MODULES"
    cat >"$MODULES/module.modulemap" <<'EOF'
framework module Python {
    header "Python.h"
    export *
}
EOF
fi

# The stdlib travels inside the framework, so xtool embeds and signs it with
# the code. This is what the Xcode "install_python" phase does for an app.
FRAMEWORK=vendor/Python.xcframework/ios-arm64/Python.framework
STDLIB=python${PYTHON%.*}
if [ ! -d "$FRAMEWORK/python/lib/$STDLIB" ]; then
    mkdir -p "$FRAMEWORK/python/lib"
    cp -R vendor/Python.xcframework/lib/. "$FRAMEWORK/python/lib/"
    cp -R vendor/Python.xcframework/ios-arm64/lib-arm64/. "$FRAMEWORK/python/lib/"
    find "$FRAMEWORK/python" -name 'libpython*.dylib' -delete
fi
