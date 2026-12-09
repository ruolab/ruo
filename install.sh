#!/bin/sh
# Install the prerequisites for building and running Ruo apps.
#
# Usage:
#   curl -LsSf https://raw.githubusercontent.com/ruolab/ruo/main/install.sh | sh
#
# Platform toolchains are detected on request (they are large and
# platform-specific, so they are never installed silently):
#   curl -LsSf .../install.sh | sh -s -- --desktop
#   curl -LsSf .../install.sh | sh -s -- --android
#   curl -LsSf .../install.sh | sh -s -- --ios
#   curl -LsSf .../install.sh | sh -s -- --all
set -eu

PATH="$HOME/.local/bin:$PATH"
export PATH

info() { echo "$*"; }
warn() { echo "warning: $*" >&2; }

install_uv() {
    if command -v uv >/dev/null 2>&1; then
        return
    fi
    info "Installing uv..."
    curl -LsSf https://astral.sh/uv/install.sh | sh
    if ! command -v uv >/dev/null 2>&1; then
        echo "uv is installed but not on PATH. Add $HOME/.local/bin to PATH and retry." >&2
        exit 1
    fi
}

check_git() {
    command -v git >/dev/null 2>&1 || warn "git not found: install it to work with the repository."
}

check_desktop() {
    case "$(uname -s)" in
        Linux)
            if command -v pkg-config >/dev/null 2>&1 && pkg-config --exists gtk4; then
                info "desktop: GTK4 found."
            else
                warn "desktop: GTK4 dev files not found. Debian/Ubuntu: sudo apt install libgtk-4-dev libgirepository-2.0-dev gir1.2-gtk-4.0"
            fi
            ;;
        Darwin)
            if command -v xcode-select >/dev/null 2>&1 && xcode-select -p >/dev/null 2>&1; then
                info "desktop: Xcode command line tools found."
            else
                warn "desktop: install the Xcode command line tools: xcode-select --install"
            fi
            ;;
        *)
            info "desktop: on Windows, install the MSVC build tools if Toga needs them."
            ;;
    esac
}

check_android() {
    if [ -n "${ANDROID_HOME:-}" ] || command -v sdkmanager >/dev/null 2>&1; then
        info "android: Android SDK found."
    else
        warn "android: Android SDK not found. Install Android Studio or the command-line tools: https://developer.android.com/studio"
    fi
    command -v java >/dev/null 2>&1 || warn "android: Java not found (a JDK 17+ is required)."
}

check_ios() {
    if command -v xtool >/dev/null 2>&1; then
        info "ios: xtool found."
        command -v swift >/dev/null 2>&1 || warn "ios: Swift toolchain not found (required by xtool)."
        return
    fi
    if [ "$(uname -s)" = "Darwin" ] && command -v xcodebuild >/dev/null 2>&1; then
        info "ios: Xcode found."
        return
    fi
    warn "ios: neither Xcode nor xtool found. macOS: install Xcode. Linux/Windows: install xtool + Swift: https://github.com/xtool-org/xtool"
}

main() {
    install_uv
    check_git
    for target in "$@"; do
        case "$target" in
            --desktop) check_desktop ;;
            --android) check_android ;;
            --ios) check_ios ;;
            --all) check_desktop; check_android; check_ios ;;
            *) warn "unknown option: $target" ;;
        esac
    done
    info ""
    info "Prerequisites ready. Next: uvx ruo --help"
}

main "$@"
