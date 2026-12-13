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
/* Theme tokens, in the spirit of Expo's template: one file, light and dark. */
:root {
    --background: #FFFFFF;
    --foreground: #11181C;
    --muted: #687076;
    --card: #F8F8F8;
    --border: #E6E8EB;
    --accent: #4630EB;
    --accent-foreground: #FFFFFF;
}

@media (prefers-color-scheme: dark) {
    :root {
        --background: #000000;
        --foreground: #ECEDEE;
        --muted: #9BA1A6;
        --card: #1A1A1A;
        --border: #2A2A2A;
    }
}

.app {
    background-color: var(--background);
    color: var(--foreground);
    width: 100%;
    height: 100%;
}

.hero {
    background-color: var(--accent);
    padding: 36px 24px 30px;
    gap: 8px;
}

.hero-title {
    color: var(--accent-foreground);
    font-size: 34px;
    font-weight: bold;
}

.hero-subtitle {
    color: #FFFFFFCC;
    font-size: 15px;
}

.content {
    padding: 20px 24px 40px;
    gap: 12px;
}

.card {
    background-color: var(--card);
    border: 1px solid var(--border);
    border-radius: 12px;
    padding: 16px;
    gap: 6px;
}

.card-title {
    font-size: 15px;
    font-weight: 600;
}

.card-body {
    font-size: 13px;
    color: var(--muted);
}

.primary {
    background-color: var(--accent);
    border-radius: 8px;
    padding: 12px 16px;
    align-items: center;
}

.primary-label {
    color: var(--accent-foreground);
    font-size: 14px;
    font-weight: 600;
}

.link {
    color: var(--accent);
    font-size: 14px;
    font-weight: 500;
}

.footer {
    align-items: center;
    gap: 6px;
    padding-top: 8px;
}
""",
    "ruoconfig.py": """\
title = "My App"
size = (900, 640)
backend = "auto"  # desktop window, or web without a display
""",
    "src/app/layout.py": """\
from ruo import View, useRouter

# Imported CSS applies to the app, like Vite: no config needed.
import "../global.css"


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
        <View className="app" style={{"overflow": "auto"}}>
            <View className="hero">
                <Text className="hero-title">Welcome!</Text>
                <Text className="hero-subtitle">
                    Get started with Ruo: edit src/app/index.py and save, the app reloads.
                </Text>
            </View>
            <View className="content">
                <View className="card">
                    <Text className="card-title">File-based routing</Text>
                    <Text className="card-body">
                        Screens live in src/app: index.py is /, about.py is /about,
                        [id].py takes a param.
                    </Text>
                </View>
                <View className="card">
                    <Text className="card-title">Styling</Text>
                    <Text className="card-body">
                        src/global.css holds the theme tokens. Any CSS can be imported:
                        import "./file.css".
                    </Text>
                </View>
                <View className="card">
                    <Text className="card-title">Fast to iterate</Text>
                    <Text className="card-body">
                        Save a file and both the desktop window and the web view reload.
                    </Text>
                </View>
                <View className="primary" onPress={openAbout}>
                    <Text className="primary-label">About Ruo</Text>
                </View>
                <View className="footer">
                    <Text className="card-body">Documentation: ruo.dev</Text>
                </View>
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
        <View
            className="app"
            style={{"alignItems": "center", "justifyContent": "center", "gap": 12}}
        >
            <Text style={{"fontSize": 26, "fontWeight": "bold"}}>About Ruo</Text>
            <Text className="card-body">One codebase, native rendering, no bridge.</Text>
            <View className="link" onPress={goBack}>
                <Text className="link">Go back</Text>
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
