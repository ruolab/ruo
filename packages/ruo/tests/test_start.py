"""Tests for the dev server."""

from __future__ import annotations

import os
import sys
import types
from collections.abc import Iterator
from pathlib import Path
from typing import Any, cast

import pytest

from ruo.cli import main
from ruo.config import AppConfig
from ruo.start import changedFiles, purgeModules, renderOnce, snapshot

SCREEN = """
from ruo import Text, component


def Screen(params):
    return Text(children=["hello"])
"""


@pytest.fixture(autouse=True)
def cleanupImportHooks() -> Iterator[None]:
    yield
    try:
        from ruo_lang.import_hook import JsxFinder
    except ImportError:
        return
    for finder in list(sys.meta_path):
        if isinstance(finder, JsxFinder):
            sys.meta_path.remove(finder)


def writeApp(root: Path, files: dict[str, str] | None = None) -> Path:
    app = root / "app"
    app.mkdir(parents=True, exist_ok=True)
    for name, source in (files or {"index.py": SCREEN}).items():
        path = app / name
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(source)
    return root


def treeText(tree: object) -> str:
    if isinstance(tree, str):
        return tree
    if isinstance(tree, dict):
        return "".join(treeText(child) for child in tree["children"])
    return ""


def test_snapshot_ignores_generated_directories(tmp_path: Path) -> None:
    app = tmp_path / "app"
    app.mkdir()
    (app / "index.py").write_text("x = 1")
    for ignored in (".venv", "tmp", "__pycache__", ".git"):
        directory = tmp_path / ignored
        directory.mkdir()
        (directory / "hidden.py").write_text("x = 1")
    assert list(snapshot(tmp_path)) == [app / "index.py"]


def test_changed_files(tmp_path: Path) -> None:
    path = tmp_path / "a.py"
    path.write_text("x = 1")
    os.utime(path, ns=(1_000_000_000, 1_000_000_000))
    before = snapshot(tmp_path)
    os.utime(path, ns=(2_000_000_000, 2_000_000_000))
    after = snapshot(tmp_path)
    added = tmp_path / "b.py"
    added.write_text("y = 1")
    withAdded = snapshot(tmp_path)
    assert changedFiles(before, after) == [path]
    assert changedFiles(after, withAdded) == [added]
    assert changedFiles(before, before) == []


def test_purge_modules(tmp_path: Path) -> None:
    module = types.ModuleType("_ruo_route_test")
    module.__file__ = str(tmp_path / "app" / "index.py")
    outside = types.ModuleType("_ruo_outside")
    outside.__file__ = str(tmp_path.parent / "outside.py")
    sys.modules[module.__name__] = module
    sys.modules[outside.__name__] = outside
    try:
        purgeModules(tmp_path)
        assert module.__name__ not in sys.modules
        assert outside.__name__ in sys.modules
    finally:
        sys.modules.pop(module.__name__, None)
        sys.modules.pop(outside.__name__, None)


def test_render_once(tmp_path: Path) -> None:
    writeApp(tmp_path)
    tree = renderOnce(tmp_path)
    assert treeText(tree) == "hello"


def test_cli_start_once(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch, capsys: pytest.CaptureFixture[str]
) -> None:
    writeApp(tmp_path)
    monkeypatch.chdir(tmp_path)
    assert main(["start", "--once"]) == 0
    assert "hello" in capsys.readouterr().out


def test_cli_start_once_with_error(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch, capsys: pytest.CaptureFixture[str]
) -> None:
    writeApp(tmp_path, {"index.py": "raise RuntimeError('boom')\n"})
    monkeypatch.chdir(tmp_path)
    assert main(["start", "--once"]) == 1
    assert "RuntimeError" in capsys.readouterr().out


def test_cli_start_without_app(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch, capsys: pytest.CaptureFixture[str]
) -> None:
    monkeypatch.chdir(tmp_path)
    assert main(["start", "--once"]) == 1
    assert "no app/ directory" in capsys.readouterr().err


COUNTER = """
from ruo import Text, component, useState

bump = None


def Screen(params):
    global bump
    count, setCount = useState(0)
    bump = lambda: setCount(count + 1)
    return Text(children=[f"{LABEL} {count}"])
"""


def counterSource(label: str, name: str = "Screen") -> str:
    source = COUNTER.replace("{LABEL}", label)
    return source.replace("def Screen", f"def {name}")


def routeModule(root: Path) -> types.ModuleType:
    path = str(root / "app" / "index.py")
    return next(
        module for module in sys.modules.values() if getattr(module, "__file__", None) == path
    )


def bump(root: Path) -> None:
    module: Any = routeModule(root)
    module.bump()


def test_reload_preserves_state(tmp_path: Path) -> None:
    from ruo.start import _Preview

    writeApp(tmp_path, {"index.py": counterSource("count")})
    preview = _Preview(tmp_path)
    preview.render()
    bump(tmp_path)
    assert treeText(preview.testModule.toDict(preview.container)) == "count 1"

    (tmp_path / "app" / "index.py").write_text(counterSource("value"))
    preview.render()
    assert treeText(preview.testModule.toDict(preview.container)) == "value 1"


def test_reload_with_a_renamed_component_remounts(tmp_path: Path) -> None:
    from ruo.start import _Preview

    writeApp(tmp_path, {"index.py": counterSource("count")})
    preview = _Preview(tmp_path)
    preview.render()
    bump(tmp_path)

    (tmp_path / "app" / "index.py").write_text(
        counterSource("value", name="Other") + "\n_Screen = Other\n"
    )
    preview.render()
    assert treeText(preview.testModule.toDict(preview.container)) == "value 0"


def test_stop_previous_instance_terminates_the_recorded_process(tmp_path: Path) -> None:
    import os
    import subprocess
    import sys

    from ruo.start import _stopPreviousInstance

    pidFile = tmp_path / ".ruo" / "dev.pid"
    pidFile.parent.mkdir(parents=True)
    process = subprocess.Popen([sys.executable, "-c", "import time; time.sleep(30)"])
    try:
        pidFile.write_text(str(process.pid))
        _stopPreviousInstance(tmp_path)
        assert pidFile.read_text() == str(os.getpid())
        process.wait(timeout=5)
    finally:
        if process.poll() is None:
            process.kill()


def test_cli_start_parses_go_and_backend() -> None:
    from ruo.cli import buildParser

    args = buildParser().parse_args(["start", "--no-go", "--backend", "web"])
    assert args.no_go is True
    assert args.backend == "web"
    assert buildParser().parse_args(["start"]).backend is None


def test_cli_start_passes_the_go_choice(monkeypatch: pytest.MonkeyPatch) -> None:
    import ruo.cli

    calls: dict[str, Any] = {}

    def fakeStart(root: Path, **kwargs: Any) -> int:
        calls.update(kwargs)
        return 0

    monkeypatch.setattr(ruo.cli, "start", fakeStart)
    assert ruo.cli.main(["start", "--no-go"]) == 0
    assert calls["go"] is False
    assert calls["backend"] is None


def test_web_without_go_stays_on_loopback(tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> None:
    import ruo_web.server

    from ruo import View
    from ruo.start import _runWeb

    captured: dict[str, Any] = {}

    def fakeServe(app: Any, **kwargs: Any) -> None:
        captured.update(kwargs)

    monkeypatch.setattr(ruo_web.server, "serve", fakeServe)
    config = cast(
        AppConfig, types.SimpleNamespace(app=lambda: View(), styles=None, size=(100, 100))
    )
    assert _runWeb(tmp_path, config, go=False) == 0
    assert captured["host"] == "127.0.0.1"
    assert captured["pairing"] is None


def test_web_with_go_serves_the_pairing_endpoint(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    import ruo_web.server

    from ruo import View
    from ruo.pairing import PairingStore
    from ruo.start import _runWeb

    captured: dict[str, Any] = {}

    def fakeServe(app: Any, **kwargs: Any) -> None:
        captured.update(kwargs)

    monkeypatch.setattr(ruo_web.server, "serve", fakeServe)
    config = cast(
        AppConfig, types.SimpleNamespace(app=lambda: View(), styles=None, size=(100, 100))
    )
    assert _runWeb(tmp_path, config, go=True) == 0
    assert captured["host"] == "0.0.0.0"
    assert isinstance(captured["pairing"], PairingStore)


def test_auto_uses_the_window_with_a_display(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    from ruo.start import start

    writeApp(tmp_path)
    monkeypatch.setenv("DISPLAY", ":0")
    monkeypatch.setattr("ruo.start._hasGsk", lambda: True)
    calls: list[tuple[str, dict[str, Any]]] = []
    monkeypatch.setattr(
        "ruo.start._runGsk",
        lambda root, config, **kwargs: calls.append(("gsk", kwargs)) or 0,  # type: ignore[func-returns-value]
    )
    monkeypatch.setattr(
        "ruo.start._runWeb",
        lambda root, config, **kwargs: calls.append(("web", kwargs)) or 0,  # type: ignore[func-returns-value]
    )

    assert start(tmp_path) == 0
    assert calls == [("gsk", {"reload": True, "go": True})]


def test_auto_falls_back_to_web_without_gtk(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    from ruo.start import start

    writeApp(tmp_path)
    monkeypatch.setenv("DISPLAY", ":0")
    monkeypatch.setattr("ruo.start._hasGsk", lambda: False)
    calls: list[tuple[str, dict[str, Any]]] = []
    monkeypatch.setattr(
        "ruo.start._runGsk",
        lambda root, config, **kwargs: calls.append(("gsk", kwargs)) or 0,  # type: ignore[func-returns-value]
    )
    monkeypatch.setattr(
        "ruo.start._runWeb",
        lambda root, config, **kwargs: calls.append(("web", kwargs)) or 0,  # type: ignore[func-returns-value]
    )

    assert start(tmp_path) == 0
    assert calls == [("web", {"go": True})]


def test_auto_explains_a_missing_desktop_backend(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch, capsys: pytest.CaptureFixture[str]
) -> None:
    """With a display but no GTK bindings, start() says why it uses the web."""
    from ruo.start import start

    writeApp(tmp_path)
    monkeypatch.setenv("DISPLAY", ":0")
    monkeypatch.setattr("ruo.start._hasGsk", lambda: False)
    monkeypatch.setattr(
        "ruo.start._runWeb",
        lambda root, config, **kwargs: 0,
    )

    assert start(tmp_path) == 0
    captured = capsys.readouterr()
    assert "desktop window unavailable" in captured.err
    assert "pygobject" in captured.err


def test_auto_goes_web_without_a_display(tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> None:
    from ruo.start import start

    writeApp(tmp_path)
    monkeypatch.delenv("DISPLAY", raising=False)
    monkeypatch.delenv("WAYLAND_DISPLAY", raising=False)
    monkeypatch.setattr("ruo.start._hasGsk", lambda: True)
    calls: list[str] = []
    monkeypatch.setattr(
        "ruo.start._runGsk",
        lambda root, config, **kwargs: calls.append("gsk") or 0,  # type: ignore[func-returns-value]
    )
    monkeypatch.setattr(
        "ruo.start._runWeb",
        lambda root, config, **kwargs: calls.append("web") or 0,  # type: ignore[func-returns-value]
    )

    assert start(tmp_path) == 0
    assert calls == ["web"]
