"""Build a desktop application from a Ruo project.

The bundle is a single executable ``.pyz`` (a zip application with the project
sources and a launcher): running it extracts the app into the user cache and
opens the window. A ``.desktop`` entry with the app icon is generated next to
it, so the result can be installed like any desktop app.
"""

from __future__ import annotations

import stat
import sys
import zipfile
from dataclasses import dataclass
from pathlib import Path

__all__ = ["BuildResult", "buildApp"]

_SKIPPED = {".git", ".hg", ".venv", ".ruo", "__pycache__", "dist", "tmp", "node_modules"}

_LAUNCHER = '''\
"""Ruo application launcher: extract the bundle once, then run the app."""
import os
import sys
import zipfile
from pathlib import Path

archive = Path(sys.argv[0]).resolve()
cache = Path(os.environ.get("XDG_CACHE_HOME", Path.home() / ".cache")) / "ruo" / archive.stem
stamp = cache / ".stamp"
signature = f"{archive.stat().st_size}-{int(archive.stat().st_mtime)}"
if not stamp.is_file() or stamp.read_text() != signature:
    cache.mkdir(parents=True, exist_ok=True)
    with zipfile.ZipFile(archive) as bundle:
        bundle.extractall(cache)
    stamp.write_text(signature)

for entry in (cache / "src", cache):
    if entry.is_dir() and str(entry) not in sys.path:
        sys.path.insert(0, str(entry))
os.chdir(cache)

import runpy

runpy.run_path(str(cache / "_ruo_entry.py"), run_name="__main__")
'''

_ENTRY = """\
from pathlib import Path

from ruo.config import loadConfig
from ruo.element import el
from ruo_lang.import_hook import install
from ruo_router import Router, RouterView, scanApp
from ruo_skia.gsk import run

ROOT = Path(__file__).resolve().parent
install([ROOT])

config = loadConfig(ROOT)
APP_DIR = ROOT / "src" / "app" if (ROOT / "src" / "app").is_dir() else ROOT / "app"
router = Router(scanApp(APP_DIR).routes)


def app():
    scanned = scanApp(APP_DIR)
    router.routes = scanned.routes
    router.notFound = scanned.notfound
    router.errors = scanned.errors
    return el(RouterView, router=router)


if __name__ == "__main__":
    icon = config.icon
    run(
        app,
        title=config.title,
        size=config.size,
        styles=config.styles,
        decorated=config.decorated,
        icon=(ROOT / icon) if icon and not Path(icon).is_absolute() else icon,
    )
"""


@dataclass(frozen=True)
class BuildResult:
    """What ``ruo build`` produced."""

    bundle: Path
    desktopEntry: Path
    icon: Path | None


def _iconPath(root: Path, icon: str | Path | None) -> Path | None:
    """The app icon: explicit, configured, or the first one in public/."""
    if icon is not None:
        path = Path(icon)
        return path if path.is_absolute() else (root / path)
    public = root / "public"
    if public.is_dir():
        for name in ("icon.png", "icon.svg", "favicon.svg", "logo.svg"):
            if (public / name).is_file():
                return public / name
        for candidate in sorted(public.iterdir()):
            if candidate.suffix.lower() in (".png", ".svg", ".webp"):
                return candidate
    return None


def _sources(root: Path) -> list[Path]:
    files: list[Path] = []
    for path in sorted(root.rglob("*")):
        if not path.is_file():
            continue
        if any(part in _SKIPPED for part in path.relative_to(root).parts):
            continue
        if path.suffix in (".pyc", ".pyz"):
            continue
        files.append(path)
    return files


def buildApp(
    root: str | Path,
    *,
    out: str | Path | None = None,
    name: str | None = None,
    icon: str | Path | None = None,
) -> BuildResult:
    """Bundle the project at *root* into an executable ``.pyz`` + .desktop.

    Requires the project to be a Ruo app (a ``ruoconfig.py`` and an app
    directory). The bundle keeps the project layout, so static imports and the
    router keep working from the extracted copy.
    """
    root = Path(root).resolve()
    if not (root / "ruoconfig.py").is_file():
        raise FileNotFoundError(f"not a Ruo project (no ruoconfig.py): {root}")
    appDir = root / "src" / "app" if (root / "src" / "app").is_dir() else root / "app"
    if not appDir.is_dir():
        raise FileNotFoundError(f"no app directory in {root}: run `ruo new` first")

    appName = name or root.name
    output = Path(out) if out is not None else root / "dist"
    output = output if output.is_absolute() else (root / output).resolve()
    output.mkdir(parents=True, exist_ok=True)
    bundle = output / f"{appName}.pyz"

    with bundle.open("wb") as handle:
        # A shebang makes the archive directly executable (zipimport skips
        # it). It points at the interpreter that built the app, which is the
        # one with Ruo installed.
        handle.write(f"#!{sys.executable}\n".encode())
        with zipfile.ZipFile(handle, "w", compression=zipfile.ZIP_DEFLATED) as archive:
            for path in _sources(root):
                archive.write(path, path.relative_to(root).as_posix())
            archive.writestr("__main__.py", _LAUNCHER)
            archive.writestr("_ruo_entry.py", _ENTRY)

    bundle.chmod(bundle.stat().st_mode | stat.S_IEXEC | stat.S_IXGRP | stat.S_IXOTH)

    iconPath = _iconPath(root, icon)
    desktop = output / f"{appName}.desktop"
    desktop.write_text(
        "[Desktop Entry]\n"
        "Type=Application\n"
        f"Name={appName}\n"
        f"Exec={bundle}\n"
        f"Icon={iconPath or 'application-x-executable'}\n"
        "Terminal=false\n"
        "Categories=Development;\n",
        encoding="utf-8",
    )
    return BuildResult(bundle=bundle, desktopEntry=desktop, icon=iconPath)
