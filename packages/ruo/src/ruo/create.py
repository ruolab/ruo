"""Scaffold new Ruo applications."""

from __future__ import annotations

import re
from pathlib import Path

__all__ = ["createApp"]

_NAME = re.compile(r"^[A-Za-z_][A-Za-z0-9_-]*$")

TEMPLATE: dict[str, str] = {
    "pyproject.toml": """\
[project]
name = "__APP_NAME__"
version = "0.1.0"
description = "A Ruo application"
requires-python = ">=3.12"
dependencies = [
    "ruo>=0.1.0",
    "ruo-lang>=0.1.0",
    "ruo-router>=0.1.0",
    "ruo-toga>=0.1.0",
    "ruo-ui>=0.1.0",
]

[dependency-groups]
dev = ["ruo-test>=0.1.0"]
""",
    "README.md": """\
# __APP_NAME__

A [Ruo](https://github.com/ruolab/ruo) application.

## Develop

```bash
uv run ruo start                  # headless preview, reloads on change
uv run ruo start --backend toga   # native Toga window
```

## Structure

- `app/index.py`: the home screen
- `app/about.py`: a second screen
- `app/_layout.py`: the layout shared by every screen
""",
    ".gitignore": """\
.venv/
__pycache__/
*.pyc
tmp/
""",
    "app/_layout.py": """\
from ruo import View, component


@component
def Layout(children, router):
    return <View style={{"padding": 16}}>{children}</View>
""",
    "app/index.py": """\
from ruo import Text, View, component


@component
def Screen(router, params):
    def openAbout():
        router.push("/about")

    return (
        <View style={{"gap": 12}}>
            <Text style={{"fontSize": 28, "fontWeight": "bold"}}>Welcome to Ruo</Text>
            <Text style={{"opacity": 0.7}}>
                Edit app/index.py and save: the app reloads automatically.
            </Text>
            <View onPress={openAbout}>
                <Text>About Ruo</Text>
            </View>
        </View>
    )
""",
    "app/about.py": """\
from ruo import Text, View, component


@component
def Screen(router, params):
    def goBack():
        router.back()

    return (
        <View style={{"gap": 12}}>
            <Text style={{"fontSize": 24, "fontWeight": "bold"}}>About</Text>
            <Text style={{"opacity": 0.7}}>One codebase, native rendering, no bridge.</Text>
            <View onPress={goBack}>
                <Text>Go back</Text>
            </View>
        </View>
    )
""",
}


def createApp(target: str | Path, *, name: str | None = None) -> Path:
    """Create a new application at *target* and return its directory."""
    directory = Path(target)
    appName = name or directory.resolve().name
    if not _NAME.match(appName):
        raise ValueError(f"invalid app name: {appName!r}")
    if directory.exists():
        if not directory.is_dir():
            raise FileExistsError(f"not a directory: {directory}")
        if any(directory.iterdir()):
            raise FileExistsError(f"directory is not empty: {directory}")
    for relative, template in TEMPLATE.items():
        path = directory / relative
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(template.replace("__APP_NAME__", appName))
    return directory
