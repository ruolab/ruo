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
dev = [
    "pytest>=8.0",
    "ruo-test>=0.1.0",
    "ruff>=0.9",
    "ty>=0.0.1",
]

[tool.pytest.ini_options]
pythonpath = ["src"]
testpaths = ["src/tests"]

[tool.ruff]
line-length = 100
target-version = "py312"

[tool.ruff.lint]
select = ["E", "F", "I", "UP", "B"]

[tool.ty]
# Astral's type checker, default settings.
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

- `src/global.css`: theme tokens and the Tailwind-style utilities
- `src/app/index.py`: the dashboard screen
- `src/app/about.py`: a second screen
- `src/app/layout.py`: the responsive shell shared by every screen
- `src/components/`: `AppShell` (sidebar on desktop, bottom bar on mobile),
  `Sidebar`, `BottomNav`, `Card`
- `src/hooks/`: reusable hooks (`useToggle`)
- `src/utils/`: helpers (`cn`, navigation items)
- `src/tests/`: rendered-structure tests (`uv run pytest`)
- `public/`: static files served as-is by the web backend (`/favicon.svg`)
""",
    ".gitignore": """\
.venv/
__pycache__/
*.pyc
tmp/
.ruo/
""",
    "src/global.css": """\
/* Theme tokens and the Tailwind-style utilities the app uses. */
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

@layer utilities {
    .flex { display: flex; }
    .flex-col { flex-direction: column; }
    .flex-row { flex-direction: row; }
    .flex-wrap { flex-wrap: wrap; }
    .flex-1 { flex: 1; }
    .items-center { align-items: center; }
    .justify-between { justify-content: space-between; }
    .justify-around { justify-content: space-around; }
    .gap-1 { gap: 4px; }
    .gap-2 { gap: 8px; }
    .gap-3 { gap: 12px; }
    .gap-4 { gap: 16px; }
    .p-3 { padding: 12px; }
    .p-4 { padding: 16px; }
    .p-5 { padding: 20px; }
    .px-2 { padding-left: 8px; padding-right: 8px; }
    .px-3 { padding-left: 12px; padding-right: 12px; }
    .py-1 { padding-top: 4px; padding-bottom: 4px; }
    .py-2 { padding-top: 8px; padding-bottom: 8px; }
    .min-w-0 { min-width: 0; }
    .overflow-auto { overflow: auto; }
    .w-60 { width: 240px; }
    .w-full { width: 100%; }
    .h-full { height: 100%; }
    .text-xs { font-size: 12px; }
    .text-sm { font-size: 14px; }
    .text-lg { font-size: 18px; }
    .text-2xl { font-size: 24px; }
    .font-medium { font-weight: 500; }
    .font-bold { font-weight: bold; }
    .rounded-md { border-radius: 6px; }
    .rounded-lg { border-radius: 10px; }
    .rounded-full { border-radius: 999px; }
    .border { border: 1px solid var(--border); }
    .border-r { border-right: 1px solid var(--border); }
    .border-t { border-top: 1px solid var(--border); }
    .bg-card { background-color: var(--card); }
    .bg-accent { background-color: var(--accent); }
    .text-muted { color: var(--muted); }
    .text-accent-foreground { color: var(--accent-foreground); }
    .cursor-pointer { cursor: pointer; }
}

.w-6 { width: 24px; }
.h-6 { height: 24px; }
.mt-auto { margin-top: auto; }
.uppercase { text-transform: uppercase; }

/* Desktop: a shadcn-style sidebar, soft surfaces and one quiet active item. */
.sidebar {
    display: flex;
    flex-direction: column;
    gap: 2px;
    width: 248px;
    padding: 12px;
    border-right: 1px solid var(--border);
    background-color: var(--card);
}

.nav-item {
    flex-direction: row;
    align-items: center;
    gap: 8px;
    padding: 7px 12px;
    border-radius: 8px;
    cursor: pointer;
    font-size: 14px;
    color: var(--muted);
}

.nav-item-active {
    background-color: var(--background);
    color: var(--foreground);
    font-weight: 500;
    box-shadow: 0 1px 2px #00000014;
}

/* Mobile: the Expo tab bar, icon-ish indicator over the label. */
.bottom-nav {
    display: none;
    flex-direction: row;
    justify-content: space-around;
    align-items: center;
    padding: 6px 0 10px;
    border-top: 1px solid var(--border);
    background-color: var(--card);
}

.bottom-item {
    flex-direction: column;
    align-items: center;
    gap: 3px;
    padding: 6px 18px;
    cursor: pointer;
    font-size: 11px;
    color: var(--muted);
}

.bottom-item-active {
    color: var(--accent);
    font-weight: 600;
}

.bottom-dot {
    width: 20px;
    height: 20px;
    border-radius: 7px;
    background-color: var(--border);
}

.bottom-dot-active {
    background-color: var(--accent);
}

@media (max-width: 767px) {
    .sidebar { display: none; }
    .bottom-nav { display: flex; }
}
""",
    "src/components/AppShell.py": """\
from ruo import View

from components.BottomNav import BottomNav
from components.Sidebar import Sidebar


def AppShell(children=()):
    # The responsive frame: sidebar on desktop, bottom bar on mobile.
    return (
        <View className="app flex-col">
            <View className="flex-1 flex-row min-w-0">
                <Sidebar />
                <View className="flex-1 flex-col gap-4 p-5 overflow-auto">{children}</View>
            </View>
            <BottomNav />
        </View>
    )
""",
    "src/components/Sidebar.py": """\
from ruo import Text, View, useRouter

from utils.cn import cn
from utils.nav import ITEMS


def Sidebar():
    # The large-screen model: a shadcn-style sidebar, soft and quiet.
    router = useRouter()
    return (
        <View className="sidebar">
            <View className="flex-row items-center gap-2 px-3 py-2">
                <View className="w-6 h-6 rounded-md bg-accent" />
                <Text className="text-lg font-bold">Ruo</Text>
            </View>
            <Text className="text-xs text-muted uppercase px-3 py-1">Platform</Text>
            {[
                <View
                    className={cn(
                        "nav-item",
                        "nav-item-active" if path == router.pathname else "",
                    )}
                    onPress={lambda target=path: router.push(target)}
                >
                    <Text>{label}</Text>
                </View>
                for label, path in ITEMS
            ]}
            <View className="mt-auto px-3 py-2">
                <Text className="text-xs text-muted">v0.1.0</Text>
            </View>
        </View>
    )
""",
    "src/components/BottomNav.py": """\
from ruo import Text, View, useRouter

from utils.cn import cn
from utils.nav import ITEMS


def BottomNav():
    # The mobile model: an Expo-style tab bar.
    router = useRouter()
    return (
        <View className="bottom-nav">
            {[
                <View
                    className={cn(
                        "bottom-item",
                        "bottom-item-active" if path == router.pathname else "",
                    )}
                    onPress={lambda target=path: router.push(target)}
                >
                    <View
                        className={cn(
                            "bottom-dot",
                            "bottom-dot-active" if path == router.pathname else "",
                        )}
                    />
                    <Text>{label}</Text>
                </View>
                for label, path in ITEMS
            ]}
        </View>
    )
""",
    "src/components/Card.py": """\
from ruo import Text, View


def Card(label, value):
    return (
        <View className="flex-1 flex-col gap-1 bg-card rounded-lg border p-4">
            <Text className="text-xs text-muted">{label}</Text>
            <Text className="text-lg font-bold">{value}</Text>
        </View>
    )
""",
    "src/hooks/useToggle.py": """\
from collections.abc import Callable

from ruo import useState


def useToggle(initial: bool = False) -> tuple[bool, Callable[[], None]]:
    # Boolean state with a toggle, for show/hide UI.
    value, setValue = useState(initial)

    def toggle() -> None:
        setValue(not value)

    return value, toggle
""",
    "src/utils/cn.py": """\
def cn(*classes: str) -> str:
    # Join the class names that are set (the usual Tailwind helper).
    return " ".join(name for name in classes if name)
""",
    "src/utils/nav.py": """\
ITEMS = (
    ("Home", "/"),
    ("About", "/about"),
)
""",
    "src/tests/test_app.py": """\
# Rendered structure of the starter screens.

from pathlib import Path

from ruo import Element, Root
from ruo.element import el
from ruo.layout import Size
from ruo_lang.import_hook import install
from ruo_router import Router
from ruo_test import HeadlessBackend, Node, TextNode

ROOT = Path(__file__).resolve().parents[1]
install([ROOT])

from app.index import Home  # noqa: E402  (needs the JSX hook above)
from app.layout import Layout  # noqa: E402
from ruo.link import RouterContext  # noqa: E402


def render(element: Element, size: tuple[int, int] = (1024, 800)) -> Node:
    backend = HeadlessBackend()
    container = backend.createRoot()
    root = Root(backend, container, size=Size(*size))
    root.render(element)
    return container


def texts(node: Node | TextNode) -> str:
    if isinstance(node, TextNode):
        return node.text
    return "".join(texts(child) for child in node.children)


def findByClass(node: Node, class_name: str) -> Node | None:
    if class_name in str(node.props.get("className") or ""):
        return node
    for child in node.children:
        if isinstance(child, Node):
            found = findByClass(child, class_name)
            if found is not None:
                return found
    return None


def test_home_shows_the_dashboard() -> None:
    container = render(el(Home, params={}))
    page = texts(container)
    assert "Dashboard" in page
    assert "Visitors" in page


def test_shell_is_desktop_first() -> None:
    router = Router(())
    shell = RouterContext.provider(
        value=router,
        children=(el(Layout, children=()),),
    )
    desktop = findByClass(render(shell, (1024, 800)), "sidebar")
    mobile = findByClass(render(shell, (390, 844)), "sidebar")
    assert desktop is not None and mobile is not None
    assert desktop.props["style"].display != "none"
    # The sidebar model is hidden on mobile, where the bottom bar shows.
    assert mobile.props["style"].display == "none"
""",
    "public/favicon.svg": """\
<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 64 64" width="64" height="64">
  <rect width="64" height="64" rx="14" fill="#4630EB"/>
  <rect x="17" y="17" width="30" height="8" rx="4" fill="#FFFFFF"/>
  <rect x="17" y="29" width="20" height="8" rx="4" fill="#FFFFFF" opacity="0.72"/>
  <rect x="17" y="41" width="24" height="6" rx="3" fill="#FFFFFF" opacity="0.44"/>
</svg>
""",
    "public/logo.svg": """\
<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 64 64" width="64" height="64">
  <rect width="64" height="64" rx="14" fill="#4630EB"/>
  <rect x="17" y="17" width="30" height="8" rx="4" fill="#FFFFFF"/>
  <rect x="17" y="29" width="20" height="8" rx="4" fill="#FFFFFF" opacity="0.72"/>
  <rect x="17" y="41" width="24" height="6" rx="3" fill="#FFFFFF" opacity="0.44"/>
</svg>
""",
    "ruoconfig.py": """\
title = "My App"
size = (900, 640)
backend = "auto"  # desktop window, or web without a display
""",
    "src/app/layout.py": """\
from ruo import View

# Importing CSS applies it, like Vite: no config needed.
import "../global.css"

from components.AppShell import AppShell


def Layout(children=()):
    return <AppShell>{children}</AppShell>
""",
    "src/app/index.py": """\
from ruo import Text, View

from components.Card import Card


def Home(params):
    stats = (
        ("Visitors", "12,480"),
        ("Conversion", "3.2%"),
        ("Revenue", "$8,920"),
    )
    activity = (
        ("Isabella Davis", "Signed up", "2 min"),
        ("Jackson Lee", "Upgraded", "18 min"),
        ("Martin Kim", "Invited a teammate", "1 h"),
    )
    return (
        <View className="flex-col gap-4">
            <View className="flex-col gap-1">
                <Text className="text-2xl font-bold">Dashboard</Text>
                <Text className="text-sm text-muted">
                    A Ruo starter: file-based routing, Tailwind-style utilities
                    and a responsive shell.
                </Text>
            </View>
            <View className="flex-row flex-wrap gap-3">
                {[<Card label={label} value={value} /> for label, value in stats]}
            </View>
            <View className="flex-col gap-2 bg-card rounded-lg border p-4">
                <Text className="text-lg font-bold">Recent activity</Text>
                {[
                    <View className="flex-row justify-between py-1">
                        <Text className="text-sm">{who}</Text>
                        <Text className="text-xs text-muted">
                            {what} - {when}
                        </Text>
                    </View>
                    for who, what, when in activity
                ]}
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
        <View className="flex-col gap-3">
            <Text className="text-2xl font-bold">About</Text>
            <Text className="text-sm text-muted">
                One codebase, native rendering, no bridge.
            </Text>
            <View className="flex-row items-center gap-2 cursor-pointer" onPress={goBack}>
                <Text className="text-sm font-medium">Go back</Text>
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
