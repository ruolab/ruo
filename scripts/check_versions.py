"""Check that every workspace package version matches a release version."""

from __future__ import annotations

import sys
import tomllib
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent


def main(argv: list[str]) -> int:
    """Compare package versions with the expected release version."""
    if len(argv) != 2:
        print("usage: check_versions.py <version>", file=sys.stderr)
        return 2
    expected = argv[1]
    mismatched: list[str] = []
    for pyproject in sorted((ROOT / "packages").glob("*/pyproject.toml")):
        data = tomllib.loads(pyproject.read_text(encoding="utf-8"))
        project = data["project"]
        name = project["name"]
        version = project["version"]
        if version != expected:
            mismatched.append(f"{name}: {version} != {expected}")
    if mismatched:
        print("\n".join(mismatched), file=sys.stderr)
        return 1
    print(f"All packages at {expected}.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv))
