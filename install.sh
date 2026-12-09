#!/bin/sh
# Install Ruo (and its prerequisites) from PyPI.
#
# Usage:
#   curl -LsSf https://raw.githubusercontent.com/ruolab/ruo/main/install.sh | sh
#
# Pin a release:
#   curl -LsSf https://raw.githubusercontent.com/ruolab/ruo/main/install.sh | RUO_VERSION=0.1.0 sh
set -eu

PATH="$HOME/.local/bin:$PATH"
export PATH

if ! command -v uv >/dev/null 2>&1; then
    echo "Installing uv..."
    curl -LsSf https://astral.sh/uv/install.sh | sh
fi

if ! command -v uv >/dev/null 2>&1; then
    echo "uv is installed but not on PATH. Add $HOME/.local/bin to PATH and retry." >&2
    exit 1
fi

if [ -n "${RUO_VERSION:-}" ]; then
    package="ruo==${RUO_VERSION}"
else
    package="ruo"
fi

echo "Installing ${package}..."
uv tool install --force "$package"

echo
echo "Ruo installed. Run 'ruo --help' to get started."
echo "If 'ruo' is not found, add $HOME/.local/bin to your PATH."
