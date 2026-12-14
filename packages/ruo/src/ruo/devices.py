"""Native development targets: simulators, emulators and phones.

Listing and launching the iOS/Android targets of a Ruo app, independent of
Ruo Go: the project URL opens on whatever platform tooling exists (simctl,
adb, xtool).
"""

from __future__ import annotations

import re
import shutil
import subprocess
import sys
from dataclasses import dataclass

__all__ = [
    "Device",
    "androidDevices",
    "androidHint",
    "iosDevices",
    "iosHint",
    "launchAndroid",
    "launchHint",
    "launchIosSimulator",
    "launchIphone",
    "launchTarget",
]


def _runLauncher(command: list[str]) -> str | None:
    """Run a native launcher command, bounded.

    Returns ``None`` when it worked, else the tool's own error text (last
    line of its output), so the menu can show why nothing opened.
    """
    try:
        result = subprocess.run(
            command, capture_output=True, text=True, timeout=10, check=False
        )
    except (OSError, subprocess.SubprocessError) as error:
        return str(error)
    if result.returncode == 0:
        return None
    details = (result.stderr or result.stdout or "").strip().splitlines()
    return details[-1] if details else f"exit code {result.returncode}"


# The bundle id of the iOS shell (packages/ruo-go/ios/xtool.yml).
_IOS_BUNDLE_ID = "dev.ruo.go"


def launchIosSimulator(url: str, device: str | None = None) -> str | None:
    """Open *url* in the iOS Simulator, which only macOS provides.

    *device* picks a simulator (udid), default the booted one. Returns
    ``None`` on success, else why.
    """
    if sys.platform != "darwin":
        return "the iOS Simulator needs macOS and Xcode"
    xcrun = shutil.which("xcrun")
    if xcrun is None:
        return "xcrun not found: install Xcode"
    return _runLauncher([xcrun, "simctl", "openurl", device or "booted", url])


def launchIphone(url: str, device: str | None = None) -> str | None:
    """Open *url* in Ruo Go on the iPhone, over USB or the network.

    xtool reaches the device whichever way it is connected; the app receives
    the address as its launch argument (installing it once is ``xtool dev``).
    Returns ``None`` on success, else why.
    """
    xtool = shutil.which("xtool")
    if xtool is None:
        return "xtool not found"
    selected = ["--udid", device] if device else []
    return _runLauncher([xtool, "launch", *selected, _IOS_BUNDLE_ID, f"ruo-url={url}"])


def launchAndroid(url: str, device: str | None = None) -> str | None:
    """Open *url* on a connected Android device or emulator, when there is one.

    *device* picks an adb serial, default the only connected one. Returns
    ``None`` on success, else why.
    """
    adb = shutil.which("adb")
    if adb is None:
        return "adb not found"
    selected = ["-s", device] if device else []
    return _runLauncher(
        [
            adb,
            *selected,
            "shell",
            "am",
            "start",
            "-a",
            "android.intent.action.VIEW",
            "-d",
            url,
        ]
    )


def launchTarget(target: str, url: str, device: Device | None = None) -> str | None:
    """Open *url* on *device*, or on the platform's default target.

    The iPhone comes first when one is listed: a plugged or networked device
    is the app the developer is looking at, the simulator a fallback.
    """
    if target == "android":
        return launchAndroid(url, device.target if device else None)
    if device is None:
        if sys.platform == "darwin":
            return launchIosSimulator(url)
        return launchIphone(url)
    if device.kind == "simulator":
        return launchIosSimulator(url, device.target)
    return launchIphone(url, device.target)


def launchHint(target: str, devices: list[Device]) -> str:
    """Why pressing i/a did not open the target, and the next step."""
    if target == "ios":
        if any(device.kind == "simulator" for device in devices):
            return "boot an iOS simulator (or open Simulator), then press i again"
        if devices:
            return f"the app is not installed on the iPhone: {xtoolSetup()}"
        return iosHint()
    if devices:
        return "the Android target did not answer: check `adb devices`"
    return androidHint()


_XTOOL_URL = "https://github.com/xtool-org/xtool"


def _xtoolSignedIn(xtool: str) -> bool:
    """Whether xtool already holds an Apple Developer Services session."""
    try:
        result = subprocess.run(
            [xtool, "auth", "status"],
            capture_output=True,
            text=True,
            timeout=10,
            check=False,
        )
    except (OSError, subprocess.SubprocessError):
        return False
    return result.returncode == 0 and "logged in" in result.stdout.lower()


def xtoolSetup() -> str:
    """The xtool next step, asking to sign in only when no session exists."""
    xtool = shutil.which("xtool")
    if xtool is None:
        return f"install xtool ({_XTOOL_URL}#installation)"
    if _xtoolSignedIn(xtool):
        return "run `xtool dev` in packages/ruo-go/ios"
    return "run `xtool auth login` once, then `xtool dev` in packages/ruo-go/ios"


def iosHint(platform: str | None = None) -> str:
    """How to get Ruo Go running on iOS from this system."""
    name = sys.platform if platform is None else platform
    if name == "darwin":
        return "install Xcode and boot an iOS simulator, then press i again"
    if name.startswith("linux"):
        if shutil.which("xtool"):
            return (
                "xtool is installed: connect an iPhone (Developer Mode), then "
                + xtoolSetup()
            )
        return (
            "install xtool to build the iOS shell on Linux "
            f"({_XTOOL_URL}#installation), with the Darwin SDK and a Swift toolchain"
        )
    if name.startswith(("win", "cygwin", "msys")):
        return (
            "iOS builds need macOS or Linux with xtool: use a Mac, a Linux machine "
            f"({_XTOOL_URL}), or the web client"
        )
    return "no iOS client on this system: scan the QR code with Ruo Go"


def androidHint(platform: str | None = None) -> str:
    """How to get Ruo Go running on Android from this system."""
    name = sys.platform if platform is None else platform
    if shutil.which("adb"):
        return "connect an Android device or start an emulator, then press a again"
    if name.startswith(("win", "linux", "darwin")):
        return "install Android platform-tools for adb, or Android Studio"
    return "no Android client on this system: scan the QR code with Ruo Go"


@dataclass(frozen=True)
class Device:
    """A native client target: simulator, emulator or phone.

    *target* is the identifier the launcher takes (simulator udid, device
    udid, adb serial); *kind* picks the launcher that handles it.
    """

    name: str
    target: str = ""
    kind: str = "device"


def _commandLines(command: list[str]) -> list[str]:
    """The non-empty output lines of *command*, bounded: [] when it fails."""
    try:
        result = subprocess.run(
            command, capture_output=True, text=True, timeout=5, check=False
        )
    except (OSError, subprocess.SubprocessError):
        return []
    if result.returncode != 0:
        return []
    return [line for line in (raw.rstrip() for raw in result.stdout.splitlines()) if line]


_SIMULATOR = re.compile(r"^\s+(.+?) \(([0-9A-Fa-f-]{8,})\)(?: \((.+)\))?$")
# xtool prints "Name [usb]: UDID" per connected iPhone.
_XTOOL_DEVICE = re.compile(r"([0-9A-Fa-f-]{8,})\s*$")


def iosDevices(platform: str | None = None) -> list[Device]:
    """Simulators or devices the iOS client can run on, per platform.

    macOS lists the iOS simulators of Xcode; Linux lists what ``xtool`` sees
    (an iPhone over USB or the network).
    """
    name = sys.platform if platform is None else platform
    if name == "darwin":
        xcrun = shutil.which("xcrun")
        if xcrun is None:
            return []
        devices = []
        for line in _commandLines([xcrun, "simctl", "list", "devices", "available"]):
            if "unavailable" in line:
                continue
            found = _SIMULATOR.match(line)
            if found is None:
                continue
            label = found.group(1)
            if found.group(3):
                label += f" ({found.group(3)})"
            devices.append(Device(label, found.group(2), "simulator"))
        return devices
    if name.startswith("linux"):
        xtool = shutil.which("xtool")
        if xtool is None:
            return []
        devices = []
        for line in _commandLines([xtool, "devices"]):
            found = _XTOOL_DEVICE.search(line)
            devices.append(Device(line, found.group(1) if found else "", "phone"))
        return devices
    return []


def androidDevices() -> list[Device]:
    """Connected Android devices and emulators, as ``adb`` lists them."""
    adb = shutil.which("adb")
    if adb is None:
        return []
    devices = []
    for line in _commandLines([adb, "devices", "-l"])[1:]:
        parts = line.split()
        if len(parts) < 2 or parts[1] != "device":
            continue
        fields = dict(part.split(":", 1) for part in parts[2:] if ":" in part)
        kind = "emulator" if parts[0].startswith("emulator-") else "device"
        devices.append(Device(fields.get("model", parts[0]), parts[0], kind))
    return devices
