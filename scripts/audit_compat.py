"""Cross-platform audit: Style fields and event types each backend handles.

Usage: ``uv run python scripts/audit_compat.py``. A field or event missing from
a backend's source is not supported there; a present one may still be
incomplete. See ``docs/architecture/compat-audit.md``.
"""

from __future__ import annotations

import dataclasses
import re
from pathlib import Path

from ruo.style import Style

SUFFIXES = {".py", ".js", ".ts", ".rs"}


def source(*paths: str) -> str:
    """The text of every source file under *paths* (files or folders)."""
    parts: list[str] = []
    for raw in paths:
        path = Path(raw)
        files = [path] if path.is_file() else sorted(path.rglob("*"))
        parts.extend(
            item.read_text(errors="ignore")
            for item in files
            if item.is_file() and item.suffix in SUFFIXES
        )
    return "\n".join(parts)


def uses(name: str, text: str) -> bool:
    snake = re.sub(r"(?<!^)(?=[A-Z])", "_", name).lower()
    return re.search(rf"(\.{name}\b|[\"']{name}[\"']|\b{snake}\b)", text) is not None


def main() -> None:
    core = source("packages/ruo/src/ruo/layout.py", "packages/ruo-native/src")
    backends = {
        "skia": source("packages/ruo-skia/src"),
        "toga": source("packages/ruo-toga/src"),
        "web": source("packages/ruo-web/src"),
    }
    fields = [item.name for item in dataclasses.fields(Style)]
    events = sorted(
        set(
            re.findall(r"[\"'](on[A-Z][A-Za-z]+)[\"']", source("packages/ruo/src", "packages/elui"))
        )
    )
    base = sorted({re.sub(r"(Capture|Event)+$", "", name)[2:] for name in events})
    print(f"{len(fields)} style fields, {len(base)} base event types")
    for name, text in backends.items():
        # The web backend hands every field to the browser through CSS.
        missingFields = (
            []
            if name == "web"
            else [field for field in fields if not uses(field, text) and not uses(field, core)]
        )
        lowered = text.lower()
        missingEvents = [
            event
            for event in base
            if f'"{event.lower()}"' not in lowered
            and f"'{event.lower()}'" not in lowered
            and f'"on{event}"' not in text
        ]
        print(f"{name}: {len(missingFields)} fields, {len(missingEvents)} events missing")
        print("  fields:", " ".join(missingFields) or "-")
        print("  events:", " ".join(missingEvents) or "-")


if __name__ == "__main__":
    main()
