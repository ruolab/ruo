#!/bin/sh
# Install the prerequisites for Runo: uv, which manages Python on demand.
#
# Usage:
#   curl -LsSf https://raw.githubusercontent.com/runolab/runo/main/install.sh | sh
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

uv --version
echo
echo "Runo prerequisites are ready."
echo "Next: uvx runo --help"
