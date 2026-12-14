"""Tests for the web backend and its HTTP server."""

from __future__ import annotations

import json
import threading
import time
import urllib.error
import urllib.request
from collections.abc import Callable
from pathlib import Path
from typing import Any

import pytest
from ruo_web import WebBackend, WebNode, serialize
from ruo_web.server import serve

from ruo import Element, Text, View, useState
from ruo.element import el
from ruo.style import Style


def test_backend_builds_a_serializable_tree() -> None:
    backend = WebBackend()
    root = backend.createInstance("View", {"style": Style(padding=8, backgroundColor="#FFF")})
    button = backend.createInstance("Button", {"onPress": lambda: None, "style": Style(width=20)})
    backend.appendChild(root, button)
    backend.appendChild(button, backend.createText("ok"))

    tree = serialize(root)
    assert tree["kind"] == "View"
    # Numbers become px lengths; Ruo boxes are flex columns like the engine.
    assert tree["css"] == {
        "padding": "8px",
        "background-color": "#FFF",
        "box-sizing": "border-box",
        "display": "flex",
        "flex-direction": "column",
        "position": "relative",
    }
    child = tree["children"][0]
    assert child["kind"] == "Button"
    assert child["press"] is True
    assert child["children"][0]["text"] == "ok"


def test_backend_press_and_change_dispatch_handlers() -> None:
    backend = WebBackend()
    presses: list[str] = []
    values: list[str] = []
    button = backend.createInstance("Button", {"onPress": lambda: presses.append("hit")})
    field = backend.createInstance("Input", {"onChange": values.append})

    assert backend.press(button.id)
    assert backend.change(field.id, "abc")
    assert presses == ["hit"]
    assert values == ["abc"]
    assert not backend.press(field.id)


def test_serialize_lists_pointer_mouse_and_wheel_events() -> None:
    backend = WebBackend()
    node = backend.createInstance(
        "View",
        {
            "onPointerDown": lambda event: None,
            "onPointerDownCapture": lambda event: None,
            "onWheel": lambda event: None,
        },
    )

    tree = serialize(node)

    assert tree["events"] == ["pointerdown", "wheel"]


def test_pointer_mouse_and_wheel_payloads_dispatch_locally() -> None:
    from ruo_web.server import WebApp

    seen: list[tuple[str, float, float, float, float]] = []
    webApp = WebApp(
        View(
            onPointerDown=lambda event: seen.append((event.type, event.x, event.y, 0, 0)),
            onMouseDown=lambda event: seen.append((event.type, event.x, event.y, 0, 0)),
            onWheel=lambda event: seen.append(
                (event.type, event.x, event.y, event.delta_x, event.delta_y)
            ),
        )
    )
    webApp.render()
    node = _find(webApp.currentTree(), lambda item: "events" in item)
    assert node
    base = {"id": node["id"], "path": [node["id"]]}

    webApp.handleEvent({**base, "type": "pointerdown", "x": 5, "y": 7})
    webApp.handleEvent({**base, "type": "wheel", "x": 1, "y": 2, "deltaX": 1.5, "deltaY": -2})

    assert seen == [
        ("pointerdown", 5, 7, 0, 0),
        ("mousedown", 5, 7, 0, 0),
        ("wheel", 1, 2, 1.5, -2),
    ]


def test_touch_gesture_props_dispatch_tap_and_pan() -> None:
    from ruo_web.server import WebApp

    seen: list[tuple[str, float, float]] = []
    webApp = WebApp(
        View(
            onTap=lambda event: seen.append((event.type, event.x, event.y)),
            onPan=lambda event: seen.append((event.type, event.delta_x, event.delta_y)),
        )
    )
    webApp.render()
    node = _find(webApp.currentTree(), lambda item: "events" in item)
    assert node["events"] == ["tap", "pan"]
    base = {"id": node["id"], "path": [node["id"]]}

    webApp.handleEvent({**base, "type": "pointerdown", "x": 10, "y": 10})
    webApp.handleEvent({**base, "type": "pointerup", "x": 10, "y": 10})
    assert seen == [("tap", 10, 10)]

    webApp.handleEvent({**base, "type": "pointerdown", "x": 0, "y": 0})
    webApp.handleEvent({**base, "type": "pointermove", "x": 40, "y": 0})
    assert seen[-1] == ("pan", 40, 0)


def _readEvent(stream: Any) -> dict[str, Any]:
    """Next SSE event payload, skipping the blank separator lines."""
    while True:
        line = stream.readline()
        if line.startswith(b"data: "):
            payload: dict[str, Any] = json.loads(line[len(b"data: ") :])
            return payload


def _find(tree: dict[str, Any], predicate: Callable[[dict[str, Any]], bool]) -> dict[str, Any]:
    if predicate(tree):
        return tree
    for child in tree.get("children", []):
        found = _find(child, predicate)
        if found:
            return found
    return {}


def _texts(tree: dict[str, Any]) -> list[str]:
    if "text" in tree:
        return [tree["text"]]
    return [text for child in tree.get("children", []) for text in _texts(child)]


def test_server_streams_the_tree_and_handles_events() -> None:
    presses: list[str] = []

    def App() -> Element:
        count, setCount = useState(0)

        def press() -> None:
            presses.append("hit")
            setCount(count + 1)

        return View(
            children=[
                el("Button", onPress=press, children=[Text(children=[f"count {count}"])]),
            ]
        )

    url_holder: list[str] = []
    thread = threading.Thread(
        target=serve,
        kwargs={"app": el(App), "port": 0, "onReady": url_holder.append},
        daemon=True,
    )
    thread.start()
    while not url_holder:
        time.sleep(0.01)
    url = url_holder[0]

    with urllib.request.urlopen(url, timeout=2) as response:
        page = response.read().decode()
    assert "EventSource" in page and "renderNode" in page

    events = urllib.request.urlopen(url + "events", timeout=5)
    tree = _readEvent(events)
    button = _find(tree, lambda item: item.get("press") is True)
    assert button, "no pressable node in the tree"

    request = urllib.request.Request(
        url + "event",
        data=json.dumps({"id": button["id"], "type": "press"}).encode(),
        headers={"Content-Type": "application/json"},
        method="POST",
    )
    with urllib.request.urlopen(request, timeout=2) as response:
        assert json.loads(response.read()) == {"ok": True}

    # The updated tree is streamed to the connected client.
    updated = _readEvent(events)
    assert presses == ["hit"]
    assert "count 1" in _texts(updated)
    events.close()


def test_served_page_embeds_the_native_font() -> None:
    from ruo_web.server import _fontFaceCss, _fontFiles

    if not _fontFiles():
        pytest.skip("no fontconfig fonts on this machine")
    css = _fontFaceCss()
    assert "@font-face" in css
    assert 'font-family: "Adwaita Sans"' in css
    assert 'url("/font/regular")' in css


def test_app_tree_spans_the_viewport() -> None:
    from ruo_web.server import WebApp

    webApp = WebApp(View(style=Style(padding=4)))
    webApp.render()
    tree = webApp.currentTree()
    assert tree["kind"] == "Root"
    root = tree["children"][0]
    assert root["css"]["min-width"] == "100vw"
    assert root["css"]["min-height"] == "100dvh"
    assert (tree["css"]["width"], tree["css"]["height"]) == ("100vw", "100dvh")


def test_rebuild_is_atomic() -> None:
    from ruo_web.server import WebApp

    state = {"broken": False}

    def App() -> Element:
        if state["broken"]:
            raise RuntimeError("boom")
        return View(children=[Text(children=["ok"])])

    webApp = WebApp(App)
    webApp.render()
    before = webApp.currentTree()

    state["broken"] = True
    assert webApp.rebuild() is False
    # The failure is shown (the error overlay) instead of the old tree...
    failed = webApp.currentTree()
    assert failed != before

    def text(node: dict[str, Any]) -> str:
        if "text" in node:
            return str(node["text"])
        return " ".join(text(child) for child in node.get("children", []))

    assert "boom" in text(failed)

    # ...and the next successful rebuild restores the app.
    state["broken"] = False
    assert webApp.rebuild() is True
    assert webApp.currentTree()["children"][0]["kind"] == "View"


def test_watch_rebuilds_after_a_settled_change(tmp_path: Path) -> None:
    import threading
    import time

    from ruo_web.server import _watch

    source = tmp_path / "app.py"
    source.write_text("x = 1\n")

    class FakeWebApp:
        def __init__(self) -> None:
            self.rebuilds = 0

        def refresh(self) -> bool:
            self.rebuilds += 1
            return True

    fake = FakeWebApp()
    stop = threading.Event()
    thread = threading.Thread(target=_watch, args=(fake, tmp_path, stop), kwargs={"interval": 0.05})
    thread.start()
    try:
        time.sleep(0.1)
        source.write_text("x = 2\n")
        deadline = time.time() + 5
        while fake.rebuilds == 0 and time.time() < deadline:
            time.sleep(0.02)
        assert fake.rebuilds == 1
    finally:
        stop.set()
        thread.join(timeout=2)


def test_public_files_are_served_by_name_or_under_public(tmp_path: Path) -> None:
    from ruo_web.server import _publicFile

    public = tmp_path / "public"
    public.mkdir()
    (public / "logo.svg").write_text("<svg/>")
    (public / "nested").mkdir()
    (public / "nested" / "data.json").write_text("{}")
    (tmp_path / "secret.txt").write_text("no")

    assert _publicFile(public, "/logo.svg") == (public / "logo.svg").resolve()
    assert _publicFile(public, "/public/logo.svg") == (public / "logo.svg").resolve()
    assert _publicFile(public, "/nested/data.json") == (public / "nested" / "data.json").resolve()
    # Outside the public directory (or missing) is never served.
    assert _publicFile(public, "/../secret.txt") is None
    assert _publicFile(public, "/missing.svg") is None
    assert _publicFile(None, "/logo.svg") is None


def test_class_name_nodes_inline_only_their_own_style() -> None:
    backend = WebBackend()
    node = backend.createInstance(
        "View",
        {
            "className": "card",
            # The resolved cascade stays out of the inline style: the browser
            # applies the class CSS itself.
            "style": Style(padding=4, backgroundColor="#FFF"),
            "_inline": Style(padding=4),
        },
    )
    tree = serialize(node)
    assert tree["className"] == "card"
    assert tree["css"] == {"padding": "4px"}

    plain = serialize(backend.createInstance("View", {"className": "card"}))
    assert plain["className"] == "card"
    assert "css" not in plain


def test_manifest_and_service_worker_make_the_app_installable() -> None:
    from ruo_web.server import _SERVICE_WORKER, _manifest

    manifest = _manifest(None)
    assert manifest["display"] == "standalone"
    assert manifest["start_url"] == "/"
    assert manifest["icons"][0]["src"] == "/favicon.svg"
    assert "/events" in _SERVICE_WORKER  # the live stream is never cached
    assert "caches.open" in _SERVICE_WORKER


def test_manifest_uses_public_icons(tmp_path: Path) -> None:
    from ruo_web.server import _manifest

    public = tmp_path / "public"
    public.mkdir()
    (public / "icon.png").write_bytes(b"png")
    (public / "logo.svg").write_text("<svg/>")

    icons = _manifest(public)["icons"]
    assert [icon["src"] for icon in icons] == ["/icon.png", "/logo.svg"]
    assert icons[0]["type"] == "image/png"


def test_ruo_url_becomes_the_web_address() -> None:
    from ruo_web.go import RuoGoSession, parseRuoUrl

    assert parseRuoUrl("ruo://192.168.1.72:43537") == "http://192.168.1.72:43537/"
    assert parseRuoUrl("http://127.0.0.1:8000/") == "http://127.0.0.1:8000/"
    session = RuoGoSession("ruo://192.168.1.72:43537")
    assert session.webUrl == "http://192.168.1.72:43537/"
    assert session.eventsUrl == "http://192.168.1.72:43537/events"
    with pytest.raises(ValueError):
        parseRuoUrl("ftp://example.com")


def test_semantics_are_serialized_as_aria() -> None:
    backend = WebBackend()
    button = backend.createInstance(
        "Button", {"accessibilityLabel": "Delete the file", "disabled": True}
    )
    backend.appendChild(button, backend.createText("Delete"))

    tree = serialize(button)
    assert tree["aria"] == {
        "role": "button",
        "aria-label": "Delete the file",
        "aria-disabled": "true",
    }

    plain = serialize(backend.createInstance("View", {}))
    assert "aria" not in plain


def test_custom_host_component_mounts_updates_and_presses() -> None:
    from ruo_web.server import WebApp

    from ruo import View, registerHostComponent
    from ruo.host import unregisterHostComponent

    pressed: list[str] = []
    registerHostComponent("Chart", lambda props: WebNode("Chart", dict(props)))
    try:
        webApp = WebApp(
            lambda: View(
                children=[el("Chart", label="visits", onPress=lambda: pressed.append("visits"))]
            )
        )
        webApp.render()
        tree = webApp.currentTree()
        chart = tree["children"][0]["children"][0]
        assert chart["kind"] == "Chart"
        assert chart["press"] is True

        webApp.handleEvent({"id": chart["id"], "type": "press"})
        assert pressed == ["visits"]

        webApp.app = lambda: View(children=[el("Chart", label="clicks")])
        webApp.render()
        updated = webApp.currentTree()["children"][0]["children"][0]
        assert updated["id"] == chart["id"]  # the same custom node was updated
    finally:
        unregisterHostComponent("Chart")


def test_custom_host_node_receives_its_updates() -> None:
    from ruo import Root, View, registerHostComponent
    from ruo.host import unregisterHostComponent

    updates: list[dict[str, Any]] = []

    class ChartNode(WebNode):
        def update(self, props: dict[str, Any]) -> None:
            updates.append(dict(props))

    registerHostComponent("Chart", lambda props: ChartNode("Chart", dict(props)))
    try:
        backend = WebBackend()
        container = backend.createInstance("View", {})
        root = Root(backend, container)
        root.render(View(children=[el("Chart", value=1)]))
        root.render(View(children=[el("Chart", value=2)]))
        assert updates
        assert updates[-1]["value"] == 2
    finally:
        unregisterHostComponent("Chart")


def test_style_to_css_forwards_modern_properties() -> None:
    from ruo_web import _styleToCss

    css = _styleToCss(
        Style(
            outlineWidth=2,
            outlineColor="red",
            outlineStyle="dashed",
            outlineOffset=3,
            textDecorationLine="underline",
            textUnderlineOffset="4px",
            transitionDuration="150ms",
            transitionTimingFunction="ease-in",
            transitionDelay="50ms",
            mixBlendMode="multiply",
            isolation="isolate",
        )
    )
    assert css["outline-width"] == "2px"
    assert css["outline-style"] == "dashed"
    assert css["outline-color"] == "red"
    assert css["outline-offset"] == "3px"
    assert css["text-underline-offset"] == "4px"
    assert css["transition-timing-function"] == "ease-in"
    assert css["transition-delay"] == "50ms"
    assert css["mix-blend-mode"] == "multiply"
    assert css["isolation"] == "isolate"


def test_pointer_moves_fire_enter_and_leave() -> None:
    from ruo_web.server import WebApp

    seen: list[str] = []
    webApp = WebApp(
        View(
            children=[
                View(
                    onPointerEnter=lambda event: seen.append("enter a"),
                    onMouseLeave=lambda event: seen.append("leave a"),
                ),
                View(onPointerEnter=lambda event: seen.append("enter b")),
            ]
        )
    )
    webApp.render()
    first = _find(webApp.currentTree(), lambda item: "pointerenter" in item.get("events", ()))
    assert first
    second = _find(
        webApp.currentTree(),
        lambda item: "pointerenter" in item.get("events", ()) and item["id"] != first["id"],
    )
    assert second
    move = {"type": "pointermove", "x": 1, "y": 1, "pointerType": "mouse"}
    webApp.handleEvent({**move, "id": first["id"], "path": [first["id"]]})
    webApp.handleEvent({**move, "id": first["id"], "path": [first["id"]]})
    webApp.handleEvent({**move, "id": second["id"], "path": [second["id"]]})
    assert seen == ["enter a", "leave a", "enter b"]


def test_pairing_address_carries_a_single_use_token() -> None:
    from ruo_web.go import PairingStore, tokenFromUrl

    now = [0.0]
    store = PairingStore(clock=lambda: now[0])
    url = store.address("ruo://192.168.1.72:8000")

    assert url.startswith("ruo://192.168.1.72:8000?token=")
    token = tokenFromUrl(url)
    assert token
    assert store.redeem(token)
    assert not store.redeem(token)


def test_pairing_token_expires_after_ten_minutes() -> None:
    from ruo_web.go import PairingStore, tokenFromUrl

    now = [0.0]
    store = PairingStore(clock=lambda: now[0])
    first = tokenFromUrl(store.address("ruo://192.168.1.72:8000"))
    now[0] = 601.0

    assert not store.redeem(first)
    second = tokenFromUrl(store.address("ruo://192.168.1.72:8000"))
    assert second != first
    assert store.redeem(second)


def test_pairing_token_is_never_displayed() -> None:
    from ruo_web.go import PairingStore

    token = PairingStore().current()
    assert token.value not in repr(token)
    assert token.value not in str(token)


def test_pairing_address_keeps_the_existing_query() -> None:
    from ruo_web.go import PairingStore, tokenFromUrl

    store = PairingStore()
    url = store.address("ruo://192.168.1.72:8000/app?theme=dark")
    assert "theme=dark" in url
    assert url.startswith("ruo://192.168.1.72:8000/app?")
    assert tokenFromUrl(url)


def test_go_endpoint_redeems_a_pairing_token_once() -> None:
    from ruo_web.go import PairingStore, tokenFromUrl

    store = PairingStore()
    url_holder: list[str] = []
    thread = threading.Thread(
        target=serve,
        kwargs={
            "app": View(children=[Text(children=["paired"])]),
            "port": 0,
            "commands": False,
            "pairing": store,
            "onReady": url_holder.append,
        },
        daemon=True,
    )
    thread.start()
    deadline = time.monotonic() + 5
    while not url_holder and time.monotonic() < deadline:
        time.sleep(0.01)
    assert url_holder, "the server did not start"
    url = url_holder[0]
    token = tokenFromUrl(store.address("ruo://machine:1"))

    with pytest.raises(urllib.error.HTTPError) as missing:
        urllib.request.urlopen(url + "go", timeout=2)
    assert missing.value.code == 401

    with pytest.raises(urllib.error.HTTPError) as wrong:
        urllib.request.urlopen(url + "go?token=nope", timeout=2)
    assert wrong.value.code == 401

    with urllib.request.urlopen(url + f"go?token={token}", timeout=2) as response:
        assert "EventSource" in response.read().decode()

    with pytest.raises(urllib.error.HTTPError) as reused:
        urllib.request.urlopen(url + f"go?token={token}", timeout=2)
    assert reused.value.code == 401


def test_native_launchers_need_their_tools(monkeypatch: pytest.MonkeyPatch) -> None:
    from ruo_web.go import launchAndroid, launchIos

    monkeypatch.setattr("ruo_web.go.shutil.which", lambda name: None)
    assert not launchIos("ruo://machine:8000/go")
    assert not launchAndroid("ruo://machine:8000/go")


def test_ios_launcher_opens_the_simulator(monkeypatch: pytest.MonkeyPatch) -> None:
    from types import SimpleNamespace

    from ruo_web.go import launchIos

    calls: list[list[str]] = []

    def run(command: list[str], **kwargs: object) -> SimpleNamespace:
        calls.append(command)
        return SimpleNamespace(returncode=0)

    monkeypatch.setattr("ruo_web.go.sys.platform", "darwin")
    monkeypatch.setattr("ruo_web.go.shutil.which", lambda name: f"/usr/bin/{name}")
    monkeypatch.setattr("ruo_web.go.subprocess.run", run)

    assert launchIos("ruo://machine:8000/go?token=abc")
    assert calls == [
        ["/usr/bin/xcrun", "simctl", "openurl", "booted", "ruo://machine:8000/go?token=abc"]
    ]


def test_android_launcher_opens_the_device(monkeypatch: pytest.MonkeyPatch) -> None:
    from types import SimpleNamespace

    from ruo_web.go import launchAndroid

    calls: list[list[str]] = []

    def run(command: list[str], **kwargs: object) -> SimpleNamespace:
        calls.append(command)
        return SimpleNamespace(returncode=0)

    monkeypatch.setattr("ruo_web.go.shutil.which", lambda name: f"/usr/bin/{name}")
    monkeypatch.setattr("ruo_web.go.subprocess.run", run)

    assert launchAndroid("ruo://machine:8000/go?token=abc")
    assert calls == [
        [
            "/usr/bin/adb",
            "shell",
            "am",
            "start",
            "-a",
            "android.intent.action.VIEW",
            "-d",
            "ruo://machine:8000/go?token=abc",
        ]
    ]


def test_native_launcher_reports_a_failed_command(monkeypatch: pytest.MonkeyPatch) -> None:
    from types import SimpleNamespace

    from ruo_web.go import launchAndroid

    monkeypatch.setattr("ruo_web.go.shutil.which", lambda name: f"/usr/bin/{name}")
    monkeypatch.setattr(
        "ruo_web.go.subprocess.run", lambda command, **kwargs: SimpleNamespace(returncode=1)
    )
    assert not launchAndroid("ruo://machine:8000/go")

    def broken(command: list[str], **kwargs: object) -> SimpleNamespace:
        raise OSError("no adb server")

    monkeypatch.setattr("ruo_web.go.subprocess.run", broken)
    assert not launchAndroid("ruo://machine:8000/go")


def test_ios_hint_points_to_xtool_installation(monkeypatch: pytest.MonkeyPatch) -> None:
    from ruo_web.go import iosHint

    monkeypatch.setattr("ruo_web.go.shutil.which", lambda name: None)
    hint = iosHint("linux")
    assert "xtool" in hint
    assert "github.com/xtool-org/xtool" in hint


def test_ios_hint_uses_an_installed_xtool(monkeypatch: pytest.MonkeyPatch) -> None:
    from ruo_web.go import iosHint

    monkeypatch.setattr("ruo_web.go.shutil.which", lambda name: "/usr/local/bin/xtool")
    hint = iosHint("linux")
    assert "xtool dev" in hint
    assert "xtool auth login" in hint


def test_ios_hint_on_macos_points_to_xcode() -> None:
    from ruo_web.go import iosHint

    assert "Xcode" in iosHint("darwin")


def test_ios_hint_on_windows_points_to_a_mac() -> None:
    from ruo_web.go import iosHint

    hint = iosHint("win32").lower()
    assert "mac" in hint
    assert "web" in hint


def test_android_hint_points_to_platform_tools(monkeypatch: pytest.MonkeyPatch) -> None:
    from ruo_web.go import androidHint

    monkeypatch.setattr("ruo_web.go.shutil.which", lambda name: None)
    assert "adb" in androidHint("win32")


def test_android_devices_are_listed(monkeypatch: pytest.MonkeyPatch) -> None:
    from types import SimpleNamespace

    from ruo_web.go import androidDevices

    output = (
        "List of devices attached\n"
        "emulator-5554\tdevice product:sdk model:Pixel_7 device:emu64\n"
        "R58M123\tdevice product:beyond1 model:SM_G991B device:beyond1\n\n"
    )
    monkeypatch.setattr("ruo_web.go.shutil.which", lambda name: "/usr/bin/adb")
    monkeypatch.setattr(
        "ruo_web.go.subprocess.run",
        lambda command, **kwargs: SimpleNamespace(returncode=0, stdout=output),
    )

    devices = androidDevices()
    assert [(device.name, device.target) for device in devices] == [
        ("Pixel_7", "emulator-5554"),
        ("SM_G991B", "R58M123"),
    ]


def test_ios_simulators_are_listed(monkeypatch: pytest.MonkeyPatch) -> None:
    from types import SimpleNamespace

    from ruo_web.go import iosDevices

    output = (
        "== Devices ==\n"
        "-- iOS 17.5 --\n"
        "    iPhone 15 Pro (AAAA-BBBB) (Booted)\n"
        "    iPhone 15 (CCCC-DDDD) (Shutdown)\n"
        "    iPhone 8 (EEEE-FFFF) (Shutdown) (unavailable, runtime missing)\n"
    )
    monkeypatch.setattr("ruo_web.go.sys.platform", "darwin")
    monkeypatch.setattr("ruo_web.go.shutil.which", lambda name: f"/usr/bin/{name}")
    monkeypatch.setattr(
        "ruo_web.go.subprocess.run",
        lambda command, **kwargs: SimpleNamespace(returncode=0, stdout=output),
    )

    devices = iosDevices()
    assert [(device.name, device.target) for device in devices] == [
        ("iPhone 15 Pro (Booted)", "AAAA-BBBB"),
        ("iPhone 15 (Shutdown)", "CCCC-DDDD"),
    ]


def test_ios_devices_use_xtool_on_linux(monkeypatch: pytest.MonkeyPatch) -> None:
    from types import SimpleNamespace

    from ruo_web.go import iosDevices

    monkeypatch.setattr("ruo_web.go.sys.platform", "linux")
    monkeypatch.setattr("ruo_web.go.shutil.which", lambda name: "/usr/local/bin/xtool")
    monkeypatch.setattr(
        "ruo_web.go.subprocess.run",
        lambda command, **kwargs: SimpleNamespace(
            returncode=0, stdout="iPhone 13 (00008110-001A2B3C)\n"
        ),
    )

    devices = iosDevices()
    assert [device.name for device in devices] == ["iPhone 13 (00008110-001A2B3C)"]
    assert devices[0].target == ""


def test_android_launcher_targets_the_chosen_device(monkeypatch: pytest.MonkeyPatch) -> None:
    from types import SimpleNamespace

    from ruo_web.go import launchAndroid

    calls: list[list[str]] = []

    def run(command: list[str], **kwargs: object) -> SimpleNamespace:
        calls.append(command)
        return SimpleNamespace(returncode=0)

    monkeypatch.setattr("ruo_web.go.shutil.which", lambda name: f"/usr/bin/{name}")
    monkeypatch.setattr("ruo_web.go.subprocess.run", run)

    assert launchAndroid("ruo://machine:8000/go", "emulator-5554")
    assert calls[0][:3] == ["/usr/bin/adb", "-s", "emulator-5554"]
