"""The fictional workspace rs-code opens: a tree and the files' contents."""

from __future__ import annotations

# Folders are ("name", (entries...)), files are plain paths.
TREE: tuple = (
    (
        "src",
        (
            ("app", ("index.py", "about.py", "layout.py")),
            ("components", ("Button.py", "Card.py")),
            ("hooks", ("useToggle.py",)),
            "app.py",
            "global.css",
        ),
    ),
    ("tests", ("test_app.py",)),
    "README.md",
    "pyproject.toml",
    "ruoconfig.py",
)

INDEX_PY = '''"""The dashboard screen of Acme, a Ruo app."""

from ruo import Text, View

from components.Card import Card
from components.Button import Button
from hooks.useToggle import useToggle


def Index(params):
    showDetails, toggleDetails = useToggle(False)
    stats = (
        ("Visitors", "12,480"),
        ("Conversion", "3.2%"),
        ("Revenue", "$8,920"),
    )
    return (
        <View className="flex-col gap-4 p-5">
            <Text className="text-2xl font-bold">Dashboard</Text>
            <Button onPress={toggleDetails}>
                {showDetails and "Hide details" or "Show details"}
            </Button>
            {showDetails and (
                <View className="flex-row gap-3">
                    {[<Card label={label} value={value} /> for label, value in stats]}
                </View>
            )}
        </View>
    )
'''

ABOUT_PY = '''"""About screen: version and credits."""

from ruo import Text, View


def About(params):
    version = "1.4.0"
    return (
        <View className="flex-col gap-2 p-5">
            <Text className="text-xl font-bold">Acme {version}</Text>
            <Text className="text-sm text-muted">
                Built with Ruo, the cross-platform UI framework for Python.
            </Text>
        </View>
    )
'''

LAYOUT_PY = """from ruo import View

import "../global.css"

from components.NavBar import NavBar


def Layout(children=()):
    # The shell shared by every screen.
    return (
        <View className="app flex-col">
            <NavBar />
            <View className="flex-1 overflow-auto">{children}</View>
        </View>
    )
"""

BUTTON_PY = '''"""A small button: states, variants and a press callback."""

from ruo import Text, View


def Button(label="Button", onPress=None, variant="primary"):
    hovered, setHovered = useState(False)
    background = "#007ACC" if variant == "primary" else "transparent"
    return (
        <View
            className="rounded-md px-3 py-2"
            style={{"backgroundColor": background, "opacity": 0.85 if hovered else 1}}
            onPress={onPress}
            onPointerEnter={lambda event: setHovered(True)}
            onPointerLeave={lambda event: setHovered(False)}
        >
            <Text className="text-sm font-bold">{label}</Text>
        </View>
    )
'''

CARD_PY = """from ruo import Text, View


def Card(label, value):
    return (
        <View className="flex-1 flex-col gap-1 bg-card rounded-lg border p-4">
            <Text className="text-xs text-muted">{label}</Text>
            <Text className="text-lg font-bold">{value}</Text>
        </View>
    )
"""

TOGGLE_PY = '''"""useToggle: a boolean state with a flip function."""

from ruo import useState


def useToggle(initial=False):
    value, setValue = useState(initial)
    return value, lambda: setValue(not value)
'''

APP_PY = '''"""Entry module: shared helpers for the Acme app."""

from ruo import createStore

# One store for the session: the sidebar collapse state.
sidebar = createStore({"collapsed": False})


def formatMoney(cents: int) -> str:
    dollars, rest = divmod(cents, 100)
    return f"${dollars:,}.{rest:02d}"


def slugify(title: str) -> str:
    return "-".join(title.lower().split())
'''

GLOBAL_CSS = """/* Acme theme tokens and utilities. */
:root {
    --background: #FFFFFF;
    --foreground: #11181C;
    --accent: #4630EB;
    --radius: 8px;
}

@media (prefers-color-scheme: dark) {
    :root {
        --background: #000000;
        --foreground: #ECEDEE;
    }
}

.app {
    background-color: var(--background);
    color: var(--foreground);
    width: 100%;
    height: 100%;
}
"""

TEST_APP_PY = '''"""Rendered-structure tests of the starter screens."""

from ruo import Root
from ruo.element import el
from ruo.layout import Size
from ruo_test import HeadlessBackend


def render(element, size=(1024, 800)):
    backend = HeadlessBackend()
    container = backend.createRoot()
    Root(backend, container, size=Size(*size)).render(element)
    return container


def test_index_shows_the_dashboard():
    from app.index import Index

    container = render(el(Index, params={}))
    assert "Dashboard" in str(container)
'''

README_MD = """# Acme

A dashboard starter built with [Ruo](https://ruolab.dev).

## Develop

```bash
uv run ruo start
```

## Structure

- `src/app/`: file-based routes (`index.py`, `about.py`, `layout.py`)
- `src/components/`: reusable UI (`Button`, `Card`)
- `src/global.css`: theme tokens
"""

PYPROJECT_TOML = """[project]
name = "acme"
version = "0.1.0"
requires-python = ">=3.12"
dependencies = ["ruo>=0.1.0", "ruo-lang>=0.1.0"]

[tool.ruff]
line-length = 100
target-version = "py312"
"""

RUOCONFIG_PY = """title = "Acme"
size = (1100, 760)
backend = "auto"  # desktop window, or web without a display
"""

FILES: dict[str, str] = {
    "src/app/index.py": INDEX_PY,
    "src/app/about.py": ABOUT_PY,
    "src/app/layout.py": LAYOUT_PY,
    "src/components/Button.py": BUTTON_PY,
    "src/components/Card.py": CARD_PY,
    "src/hooks/useToggle.py": TOGGLE_PY,
    "src/app.py": APP_PY,
    "src/global.css": GLOBAL_CSS,
    "tests/test_app.py": TEST_APP_PY,
    "README.md": README_MD,
    "pyproject.toml": PYPROJECT_TOML,
    "ruoconfig.py": RUOCONFIG_PY,
}

LANGUAGES: dict[str, str] = {
    ".py": "python",
    ".css": "css",
    ".md": "markdown",
    ".toml": "toml",
}

# The dot color of a file, shared by the explorer and the tab bar.
LANGUAGE_COLORS: dict[str, str] = {
    "python": "#4B8BBE",
    "css": "#A074C4",
    "markdown": "#519ABA",
    "toml": "#C97B4A",
    "plain": "#858585",
}


def languageColor(path: str) -> str:
    """The language dot color of *path*."""
    return LANGUAGE_COLORS.get(languageOf(path), LANGUAGE_COLORS["plain"])


def languageOf(path: str) -> str:
    """The editor language of *path*."""
    for suffix, language in LANGUAGES.items():
        if path.endswith(suffix):
            return language
    return "plain"


def allPaths() -> tuple[str, ...]:
    """Every file path of the tree, depth first."""
    paths: list[str] = []

    def walk(entries: tuple, prefix: str) -> None:
        for entry in entries:
            if isinstance(entry, str):
                paths.append(f"{prefix}{entry}" if prefix else entry)
            else:
                name, children = entry
                walk(children, f"{prefix}{name}/")

    walk(TREE, "")
    return tuple(paths)
