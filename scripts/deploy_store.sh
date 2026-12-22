#!/usr/bin/env bash
# Pre-deployment checklist and tooling for publishing Ruo apps to app stores.
#
# This script does NOT publish anything: publishing requires credentials
# (Apple Developer account for the iOS App Store, Google Play Console service
# account for Google Play) that must never be committed. Instead it runs every
# pre-deployment check that must pass before a store upload:
#
#   1. iOS project structure   (scripts/validate_ios.sh)
#   2. Android project structure (scripts/validate_android.sh)
#   3. Version consistency     (scripts/check_versions.py <version>)
#   4. Lint, types, tests      (ruff, mypy, pytest)
#   5. Performance benchmarks  (pytest -m perf)
#   6. Core invariant          (ruo core never imports a backend)
#
# Usage:
#   bash scripts/deploy_store.sh <version>   # e.g. 0.1.0
#
# If all checks pass, the script prints the manual store-upload steps.
set -euo pipefail

ROOT_DIR="$(cd "$(dirname "$0")/.." && pwd)"
cd "$ROOT_DIR"

VERSION="${1:-}"
if [ -z "$VERSION" ]; then
    echo "usage: $0 <version>" >&2
    echo "  e.g. $0 0.1.0" >&2
    exit 2
fi

fail() {
    echo "error: $*" >&2
    exit 1
}

echo "== Ruo store pre-deployment checklist (version $VERSION) =="
echo

# 1. iOS structure
echo "[1/6] Validating iOS project structure..."
bash scripts/validate_ios.sh

# 2. Android structure
echo
echo "[2/6] Validating Android project structure..."
bash scripts/validate_android.sh

# 3. Version consistency across all workspace packages
echo
echo "[3/6] Checking version consistency ($VERSION)..."
python3 scripts/check_versions.py "$VERSION"

# 4. Lint, types, tests
echo
echo "[4/6] Running lint, typecheck and tests..."
uv sync --locked --all-packages --group dev
uv run ruff check .
uv run ruff format --check .
uv run mypy packages tests scripts
uv run pytest

# 5. Performance benchmarks (CI thresholds must not regress)
echo
echo "[5/6] Running performance benchmarks..."
uv run pytest packages/ruo/tests/test_performance.py -m perf

# 6. Core invariant: ruo must never import a backend
echo
echo "[6/6] Verifying ruo core has no backend imports..."
if grep -rnE 'import (toga|ruo_toga|gi|cairo|skia|rubicon)' packages/ruo/src/ruo/; then
    fail "ruo core imports a backend — violates the architecture invariant."
fi

echo
echo "============================================================"
echo "  All pre-deployment checks passed for version $VERSION."
echo "============================================================"
echo
echo "Next manual steps (credentials required, never commit them):"
echo
echo "  iOS App Store:"
echo "    1. bash scripts/fetch-python.sh          # embed CPython (gitignored)"
echo "    2. xtool auth login                      # Apple ID"
echo "    3. xtool dev build --release             # archive + sign"
echo "    4. Upload the .ipa via App Store Connect"
echo
echo "  Google Play Store:"
echo "    1. cd packages/ruo-go/android"
echo "    2. gradle bundleRelease               # Android App Bundle"
echo "    3. Upload the .aab via Google Play Console"
echo
echo "  Do not commit API keys, p8 keys, or service-account JSON."
