"""The desktop icon rail: sections on top, settings and profile at the bottom."""

from __future__ import annotations

from ruo import View, useRouter

from components.Avatar import Avatar
from components.Icons import Icon
from data.chats import ME
from utils.cn import cn

_ITEMS = (
    ("chat", "Discussions", "/"),
    ("status", "Statuts", "/status"),
    ("calls", "Appels", "/calls"),
)


def isActive(path: str, target: str) -> bool:
    """Whether *target* is the current section for *path*."""
    if target == "/":
        return path == "/" or path.startswith("/chat")
    return path == target or path.startswith(f"{target}/")


def NavRail():
    """The narrow left rail shown on wide screens."""
    router = useRouter()
    path = router.pathname
    return (
        <View className="wa-rail">
            <View className="wa-rail-logo">
                <Icon name="chat" size={22} color="#ffffff" />
            </View>
            <View className="wa-rail-items">
                {[
                    View(
                        className=cn("wa-rail-item", "wa-rail-item-active" if isActive(path, target) else ""),
                        onPress=lambda target=target: router.push(target),
                        role="button",
                        accessibilityLabel=label,
                        children=[
                            Icon(
                                icon,
                                size=22,
                                color="#00a884" if isActive(path, target) else "#54656f",
                            )
                        ],
                    )
                    for icon, label, target in _ITEMS
                ]}
            </View>
            <View className="wa-rail-spacer" />
            <View className="wa-rail-bottom">
                {View(
                    className=cn(
                        "wa-rail-item",
                        "wa-rail-item-active" if isActive(path, "/settings") else "",
                    ),
                    onPress=lambda: router.push("/settings"),
                    role="button",
                    accessibilityLabel="Paramètres",
                    children=[
                        Icon(
                            "settings",
                            size=22,
                            color="#00a884" if isActive(path, "/settings") else "#54656f",
                        )
                    ],
                )}
                <Avatar name={ME["name"]} initials={ME["initials"]} color={ME["color"]} size={34} />
            </View>
        </View>
    )
