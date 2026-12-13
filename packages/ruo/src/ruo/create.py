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

- `src/global.css`: the app stylesheet (theme tokens, base styles)
- `src/app/index.py`: the home screen
- `src/app/about.py`: a second screen
- `src/app/layout.py`: the layout shared by every screen
""",
    ".gitignore": """\
.venv/
__pycache__/
*.pyc
tmp/
.ruo/
""",
    "src/global.css": """\
:root {
    --background: #FAFAFA;
    --foreground: #09090B;
    --muted: #71717A;
    --accent: #7C5CFF;
}

.app {
    background-color: var(--background);
    color: var(--foreground);
    height: 100%;
    width: 100%;
}
""",
    "ruoconfig.py": """\
from pathlib import Path

from ruo.css import stylesheetFromCss

title = "My App"
size = (390, 844)
backend = "auto"  # desktop window, or web without a display

ROOT = Path(__file__).parent


def styles():
    \"\"\"The app stylesheet: global.css, always present.\"\"\"
    return stylesheetFromCss((ROOT / "src" / "global.css").read_text(encoding="utf-8"))
""",
    "src/app/layout.py": """\
from ruo import View, useRouter


def Layout(children):
    useRouter()
    return <View className="app" style={{"padding": 16}}>{children}</View>
""",
    "src/app/index.py": """\
from ruo import Text, View, useRouter


def Home(params):
    router = useRouter()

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
    "src/app/about.py": """\
from ruo import Text, View, useRouter


def About(params):
    router = useRouter()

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


def createApp(target: str | Path, *, name: str | None = None, skipExisting: bool = False) -> Path:
    """Create a new application at *target* and return its directory.

    With *skipExisting*, files already present are left untouched, so an
    existing project can be initialized in place.
    """
    directory = Path(target)
    appName = name or directory.resolve().name
    if not _NAME.match(appName):
        raise ValueError(f"invalid app name: {appName!r}")
    if directory.exists():
        if not directory.is_dir():
            raise FileExistsError(f"not a directory: {directory}")
        if any(directory.iterdir()) and not skipExisting:
            raise FileExistsError(f"directory is not empty: {directory}")
    for relative, template in TEMPLATE.items():
        path = directory / relative
        if skipExisting and path.exists():
            continue
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(template.replace("__APP_NAME__", appName))
    return directory
