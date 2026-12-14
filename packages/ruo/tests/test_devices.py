"""Tests for listing and launching the native development targets."""

from __future__ import annotations

import pytest


def test_native_launchers_need_their_tools(monkeypatch: pytest.MonkeyPatch) -> None:
    from ruo.devices import launchAndroid, launchIosSimulator

    monkeypatch.setattr("ruo.devices.sys.platform", "darwin")
    monkeypatch.setattr("ruo.devices.shutil.which", lambda name: None)
    assert launchIosSimulator("http://machine:8000/") is not None
    assert launchAndroid("http://machine:8000/") is not None


def test_ios_launcher_opens_the_simulator(monkeypatch: pytest.MonkeyPatch) -> None:
    from types import SimpleNamespace

    from ruo.devices import launchIosSimulator

    calls: list[list[str]] = []

    def run(command: list[str], **kwargs: object) -> SimpleNamespace:
        calls.append(command)
        return SimpleNamespace(returncode=0)

    monkeypatch.setattr("ruo.devices.sys.platform", "darwin")
    monkeypatch.setattr("ruo.devices.shutil.which", lambda name: f"/usr/bin/{name}")
    monkeypatch.setattr("ruo.devices.subprocess.run", run)

    assert launchIosSimulator("http://machine:8000/") is None
    assert calls == [["/usr/bin/xcrun", "simctl", "openurl", "booted", "http://machine:8000/"]]


def test_android_launcher_opens_the_device(monkeypatch: pytest.MonkeyPatch) -> None:
    from types import SimpleNamespace

    from ruo.devices import launchAndroid

    calls: list[list[str]] = []

    def run(command: list[str], **kwargs: object) -> SimpleNamespace:
        calls.append(command)
        return SimpleNamespace(returncode=0)

    monkeypatch.setattr("ruo.devices.shutil.which", lambda name: f"/usr/bin/{name}")
    monkeypatch.setattr("ruo.devices.subprocess.run", run)

    assert launchAndroid("ruo://machine:8000/go?token=abc") is None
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

    from ruo.devices import launchAndroid

    monkeypatch.setattr("ruo.devices.shutil.which", lambda name: f"/usr/bin/{name}")
    monkeypatch.setattr(
        "ruo.devices.subprocess.run",
        lambda command, **kwargs: SimpleNamespace(returncode=1, stderr="", stdout=""),
    )
    assert launchAndroid("ruo://machine:8000/go") is not None

    def broken(command: list[str], **kwargs: object) -> SimpleNamespace:
        raise OSError("no adb server")

    monkeypatch.setattr("ruo.devices.subprocess.run", broken)
    assert launchAndroid("ruo://machine:8000/go") is not None


def test_ios_hint_points_to_xtool_installation(monkeypatch: pytest.MonkeyPatch) -> None:
    from ruo.devices import iosHint

    monkeypatch.setattr("ruo.devices.shutil.which", lambda name: None)
    hint = iosHint("linux")
    assert "xtool" in hint
    assert "github.com/xtool-org/xtool" in hint


def test_ios_hint_uses_an_installed_xtool(monkeypatch: pytest.MonkeyPatch) -> None:
    from types import SimpleNamespace

    from ruo.devices import iosHint

    monkeypatch.setattr("ruo.devices.shutil.which", lambda name: "/usr/local/bin/xtool")
    monkeypatch.setattr(
        "ruo.devices.subprocess.run",
        lambda command, **kwargs: SimpleNamespace(returncode=0, stdout="Logged in.\n"),
    )
    hint = iosHint("linux")
    assert "xtool dev" in hint
    assert "xtool auth login" not in hint


def test_ios_hint_asks_to_sign_in_once(monkeypatch: pytest.MonkeyPatch) -> None:
    from types import SimpleNamespace

    from ruo.devices import iosHint

    monkeypatch.setattr("ruo.devices.shutil.which", lambda name: "/usr/local/bin/xtool")
    monkeypatch.setattr(
        "ruo.devices.subprocess.run",
        lambda command, **kwargs: SimpleNamespace(returncode=1, stdout="Not logged in.\n"),
    )
    assert "xtool auth login" in iosHint("linux")


def test_ios_hint_on_macos_points_to_xcode() -> None:
    from ruo.devices import iosHint

    assert "Xcode" in iosHint("darwin")


def test_ios_hint_on_windows_points_to_a_mac() -> None:
    from ruo.devices import iosHint

    hint = iosHint("win32").lower()
    assert "mac" in hint
    assert "web" in hint


def test_android_hint_points_to_platform_tools(monkeypatch: pytest.MonkeyPatch) -> None:
    from ruo.devices import androidHint

    monkeypatch.setattr("ruo.devices.shutil.which", lambda name: None)
    assert "adb" in androidHint("win32")


def test_android_devices_are_listed(monkeypatch: pytest.MonkeyPatch) -> None:
    from types import SimpleNamespace

    from ruo.devices import androidDevices

    output = (
        "List of devices attached\n"
        "emulator-5554\tdevice product:sdk model:Pixel_7 device:emu64\n"
        "R58M123\tdevice product:beyond1 model:SM_G991B device:beyond1\n\n"
    )
    monkeypatch.setattr("ruo.devices.shutil.which", lambda name: "/usr/bin/adb")
    monkeypatch.setattr(
        "ruo.devices.subprocess.run",
        lambda command, **kwargs: SimpleNamespace(returncode=0, stdout=output),
    )

    devices = androidDevices()
    assert [(device.name, device.target) for device in devices] == [
        ("Pixel_7", "emulator-5554"),
        ("SM_G991B", "R58M123"),
    ]


def test_ios_simulators_are_listed(monkeypatch: pytest.MonkeyPatch) -> None:
    from types import SimpleNamespace

    from ruo.devices import iosDevices

    output = (
        "== Devices ==\n"
        "-- iOS 17.5 --\n"
        "    iPhone 15 Pro (AAAA-BBBB) (Booted)\n"
        "    iPhone 15 (CCCC-DDDD) (Shutdown)\n"
        "    iPhone 8 (EEEE-FFFF) (Shutdown) (unavailable, runtime missing)\n"
    )
    monkeypatch.setattr("ruo.devices.sys.platform", "darwin")
    monkeypatch.setattr("ruo.devices.shutil.which", lambda name: f"/usr/bin/{name}")
    monkeypatch.setattr(
        "ruo.devices.subprocess.run",
        lambda command, **kwargs: SimpleNamespace(returncode=0, stdout=output),
    )

    devices = iosDevices()
    assert [(device.name, device.target) for device in devices] == [
        ("iPhone 15 Pro (Booted)", "AAAA-BBBB"),
        ("iPhone 15 (Shutdown)", "CCCC-DDDD"),
    ]


def test_ios_devices_use_xtool_on_linux(monkeypatch: pytest.MonkeyPatch) -> None:
    from types import SimpleNamespace

    from ruo.devices import iosDevices

    monkeypatch.setattr("ruo.devices.sys.platform", "linux")
    monkeypatch.setattr("ruo.devices.shutil.which", lambda name: "/usr/local/bin/xtool")
    monkeypatch.setattr(
        "ruo.devices.subprocess.run",
        lambda command, **kwargs: SimpleNamespace(
            returncode=0, stdout="Espoir LOEMBA [usb]: 00008110-000944C11A62401E\n"
        ),
    )

    devices = iosDevices()
    assert [device.name for device in devices] == [
        "Espoir LOEMBA [usb]: 00008110-000944C11A62401E"
    ]
    assert devices[0].target == "00008110-000944C11A62401E"


def test_android_launcher_targets_the_chosen_device(monkeypatch: pytest.MonkeyPatch) -> None:
    from types import SimpleNamespace

    from ruo.devices import launchAndroid

    calls: list[list[str]] = []

    def run(command: list[str], **kwargs: object) -> SimpleNamespace:
        calls.append(command)
        return SimpleNamespace(returncode=0)

    monkeypatch.setattr("ruo.devices.shutil.which", lambda name: f"/usr/bin/{name}")
    monkeypatch.setattr("ruo.devices.subprocess.run", run)

    assert launchAndroid("ruo://machine:8000/go", "emulator-5554") is None
    assert calls[0][:3] == ["/usr/bin/adb", "-s", "emulator-5554"]


def test_ios_launcher_explains_it_needs_macos(monkeypatch: pytest.MonkeyPatch) -> None:
    from ruo.devices import launchIosSimulator

    monkeypatch.setattr("ruo.devices.sys.platform", "linux")
    monkeypatch.setattr("ruo.devices.shutil.which", lambda name: None)
    problem = launchIosSimulator("http://machine:8000/", "00008110-000944C11A62401E")
    assert problem is not None
    assert "macOS" in problem


def test_iphone_launcher_uses_xtool(
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    from types import SimpleNamespace

    from ruo.devices import launchIphone

    calls: list[list[str]] = []

    def run(command: list[str], **kwargs: object) -> SimpleNamespace:
        calls.append(command)
        return SimpleNamespace(returncode=0)

    monkeypatch.setattr("ruo.devices.sys.platform", "linux")
    monkeypatch.setattr("ruo.devices.shutil.which", lambda name: "/usr/local/bin/xtool")
    monkeypatch.setattr("ruo.devices.subprocess.run", run)

    url = "http://192.168.1.72:8000/"
    assert launchIphone(url, "00008110-000944C11A62401E") is None
    assert calls == [
        [
            "/usr/local/bin/xtool",
            "launch",
            "--udid",
            "00008110-000944C11A62401E",
            "dev.ruo.go",
            f"ruo-url={url}",
        ]
    ]


def test_launch_hint_names_the_next_step(monkeypatch: pytest.MonkeyPatch) -> None:
    from ruo.devices import Device, launchHint

    monkeypatch.setattr("ruo.devices.sys.platform", "linux")
    monkeypatch.setattr("ruo.devices.shutil.which", lambda name: None)
    assert "xtool" in launchHint("ios", [])
    assert "platform-tools" in launchHint("android", [])

    phone = [Device("Espoir LOEMBA [usb]: 00008110-000944C11A62401E", "00008110-000944C11A62401E")]
    assert "adb devices" in launchHint("android", phone)

    from types import SimpleNamespace

    monkeypatch.setattr("ruo.devices.shutil.which", lambda name: f"/usr/bin/{name}")
    monkeypatch.setattr(
        "ruo.devices.subprocess.run",
        lambda command, **kwargs: SimpleNamespace(returncode=0, stdout="Logged in.\n"),
    )
    hint = launchHint("ios", phone)
    assert "xtool dev" in hint
    assert "xtool auth login" not in hint


def test_launch_hint_boots_a_simulator_on_macos(monkeypatch: pytest.MonkeyPatch) -> None:
    from ruo.devices import Device, launchHint

    monkeypatch.setattr("ruo.devices.sys.platform", "darwin")
    simulator = Device("iPhone 15 (Shutdown)", "AAAA-BBBB", "simulator")
    assert "simulator" in launchHint("ios", [simulator])


def test_launch_target_dispatches_on_the_device_kind(
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    from types import SimpleNamespace

    from ruo.devices import Device, launchTarget

    calls: list[list[str]] = []

    def run(command: list[str], **kwargs: object) -> SimpleNamespace:
        calls.append(command)
        return SimpleNamespace(returncode=0)

    monkeypatch.setattr("ruo.devices.shutil.which", lambda name: f"/usr/bin/{name}")
    monkeypatch.setattr("ruo.devices.subprocess.run", run)
    monkeypatch.setattr("ruo.devices.sys.platform", "darwin")

    phone = Device("Espoir LOEMBA [usb]", "00008110-000944C11A62401E", "phone")
    assert launchTarget("ios", "http://machine:8000/", phone) is None
    assert calls[-1][0].endswith("xtool")

    simulator = Device("iPhone 15 (Booted)", "AAAA-BBBB", "simulator")
    assert launchTarget("ios", "http://machine:8000/", simulator) is None
    assert calls[-1][0].endswith("xcrun")

