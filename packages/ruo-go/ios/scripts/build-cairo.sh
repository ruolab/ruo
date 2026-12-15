#!/usr/bin/env bash
# Build pycairo for the iOS device (arm64) and install it into the bundle.
#
# No iOS wheel of pycairo exists, and Ruo's renderer (ruo_skia) paints through
# cairo. This cross-compiles pixman and cairo (Quartz backend: CoreGraphics
# and CoreText, no freetype/fontconfig) as static libraries, then links
# pycairo's extension against them and the embedded Python.framework.
#
# Runs on Linux with the Darwin SDK xtool installs (xtool setup). Needs clang,
# uv (for meson and ninja), curl, patch. Run fetch-python.sh first.
set -euo pipefail
cd "$(dirname "$0")/.."
IOS=$PWD

PYTHON=3.15
PIXMAN=0.46.4
PIXMAN_SHA512=83b133e7969ba34f883f4e08dcc5d388c4397f43ce836c191c05945fe77c16ff501d531600780c12678a0d08105828a6bdeff2156b63f9c1a84087bc7f40ae9f
CAIRO=1.18.6
PYCAIRO=1.29.2

DARWIN=${DARWIN_SDK:-$HOME/.swiftpm/swift-sdks/darwin.artifactbundle}
SDK=$DARWIN/Developer/Platforms/iPhoneOS.platform/Developer/SDKs/iPhoneOS.sdk
LD=$DARWIN/toolset/bin/ld64.lld
FW=$IOS/vendor/Python.xcframework/ios-arm64
SITE=$FW/Python.framework/python/lib/python${PYTHON}/site-packages
TARGET=(-target arm64-apple-ios13.0 -isysroot "$SDK")
LLVM=$(dirname "$(readlink -f "$(command -v clang)")")

[ -d "$SDK" ] || { echo "no iOS SDK at $SDK (run xtool setup)" >&2; exit 1; }
[ -d "$FW/include/python${PYTHON}" ] || { echo "run scripts/fetch-python.sh first" >&2; exit 1; }

# Scratch lives in the repository's tmp/ and is removed on exit.
WORK=$(realpath "$IOS/../../../tmp")/ios-cairo-build
case "$WORK" in */tmp/ios-cairo-build) ;; *) echo "unexpected work dir $WORK" >&2; exit 1 ;; esac
rm -rf "$WORK"
mkdir -p "$WORK/src"
trap 'rm -rf "$WORK"' EXIT
cd "$WORK"

fetch() { curl -fsSL --max-time 300 -o "$2" "$1"; }

fetch "https://cairographics.org/releases/pixman-${PIXMAN}.tar.xz" src/pixman.tar.xz
echo "${PIXMAN_SHA512}  src/pixman.tar.xz" | sha512sum -c --quiet
fetch "https://cairographics.org/releases/cairo-${CAIRO}.tar.xz" src/cairo.tar.xz
fetch "https://cairographics.org/releases/cairo-${CAIRO}.tar.xz.sha256sum" src/cairo.sha256
echo "$(cut -d' ' -f1 src/cairo.sha256)  src/cairo.tar.xz" | sha256sum -c --quiet
PYCAIRO_URL=$(curl -fsS --max-time 30 "https://pypi.org/pypi/pycairo/${PYCAIRO}/json" | python3 -c '
import json, sys
sdist = [u for u in json.load(sys.stdin)["urls"] if u["packagetype"] == "sdist"][0]
print(sdist["url"], sdist["digests"]["sha256"])')
set -- $PYCAIRO_URL
fetch "$1" src/pycairo.tar.gz
echo "$2  src/pycairo.tar.gz" | sha256sum -c --quiet

tar xf src/pixman.tar.xz -C src
tar xf src/cairo.tar.xz -C src
tar xzf src/pycairo.tar.gz -C src
patch -s -d "src/cairo-${CAIRO}" -p1 <"$IOS/patches/cairo-${CAIRO}-ios.patch"

cat >ios.cross <<EOF
[binaries]
c = ['clang', '-target', 'arm64-apple-ios13.0', '-isysroot', '$SDK']
objc = ['clang', '-target', 'arm64-apple-ios13.0', '-isysroot', '$SDK']
ar = '$LLVM/llvm-ar'
ranlib = '$LLVM/llvm-ranlib'
strip = 'true'

[built-in options]
c_args = ['-O2', '-fPIC', '-fvisibility=hidden']
c_link_args = ['-fuse-ld=lld', '--ld-path=$LD']
objc_link_args = ['-fuse-ld=lld', '--ld-path=$LD']

[properties]
needs_exe_wrapper = true

[host_machine]
system = 'darwin'
subsystem = 'ios'
kernel = 'xnu'
cpu_family = 'aarch64'
cpu = 'arm64'
endian = 'little'
EOF

export PKG_CONFIG_LIBDIR=$WORK/prefix/lib/pkgconfig
NINJA=$(uv tool run --from ninja python -c 'import ninja, os; print(ninja.BIN_DIR)')
export PATH=$NINJA:$PATH
meson() { uv tool run --from meson meson "$@"; }
JOBS=$(( $(nproc) > 4 ? 4 : $(nproc) ))

meson setup build/pixman "src/pixman-${PIXMAN}" --cross-file ios.cross --prefix "$WORK/prefix" \
    --default-library=static --buildtype=release -Dtests=disabled -Ddemos=disabled \
    -Dgtk=disabled -Dlibpng=disabled -Dopenmp=disabled -Dtimers=false -Da64-neon=enabled >/dev/null
nice ninja -C build/pixman -j"$JOBS" install >/dev/null

meson setup build/cairo "src/cairo-${CAIRO}" --cross-file ios.cross --prefix "$WORK/prefix" \
    --default-library=static --buildtype=release -Dquartz=enabled -Dfreetype=disabled \
    -Dfontconfig=disabled -Dpng=disabled -Dzlib=disabled -Dtee=disabled -Dxcb=disabled \
    -Dxlib=disabled -Dtests=disabled -Dlzo=disabled -Dglib=disabled -Dspectre=disabled \
    -Dsymbol-lookup=disabled -Ddwrite=disabled >/dev/null
nice ninja -C build/cairo -j"$JOBS" install >/dev/null

IFS=. read -r MAJOR MINOR MICRO <<<"$PYCAIRO"
mkdir -p build/pycairo out/cairo
for source in "src/pycairo-${PYCAIRO}"/cairo/*.c; do
    clang "${TARGET[@]}" -O2 -fPIC -fvisibility=hidden -Werror=implicit-function-declaration \
        -DPYCAIRO_VERSION_MAJOR="$MAJOR" -DPYCAIRO_VERSION_MINOR="$MINOR" \
        -DPYCAIRO_VERSION_MICRO="$MICRO" -DPYCAIRO_NO_X11 \
        -I"$FW/include/python${PYTHON}" -Iprefix/include/cairo \
        -c "$source" -o "build/pycairo/$(basename "$source" .c).o"
done
EXT=_cairo.cpython-${PYTHON/./}-iphoneos.so
clang "${TARGET[@]}" -fuse-ld=lld --ld-path="$LD" -shared -undefined error -dead_strip \
    -F"$FW" -framework Python -install_name "@rpath/$EXT" \
    build/pycairo/*.o prefix/lib/libcairo.a prefix/lib/libpixman-1.a \
    -framework CoreFoundation -framework CoreGraphics -framework CoreText -framework ImageIO \
    -o "out/cairo/$EXT"
cp "src/pycairo-${PYCAIRO}/cairo/__init__.py" "src/pycairo-${PYCAIRO}/cairo/__init__.pyi" out/cairo/

rm -rf "$SITE/cairo"
cp -R out/cairo "$SITE/cairo"
echo "pycairo ${PYCAIRO} (cairo ${CAIRO}, pixman ${PIXMAN}) installed into the bundle"
