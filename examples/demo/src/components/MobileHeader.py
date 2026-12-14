"""The mobile chrome: a title bar and the four section tabs."""

from __future__ import annotations

from ruo import Text, View, useRouter

from components.IconButton import IconButton
from data.chats import CALLS, STATUSES, unreadTotal
from utils.cn import cn

_TABS = (
    ("Discussions", "/"),
    ("Statuts", "/status"),
    ("Appels", "/calls"),
    ("Paramètres", "/settings"),
)


def _section(path: str) -> str:
    if path.startswith("/status"):
        return "/status"
    if path.startswith("/calls"):
        return "/calls"
    if path.startswith("/settings"):
        return "/settings"
    return "/"


def _badge(target: str) -> int:
    if target == "/":
        return unreadTotal()
    if target == "/status":
        return len(STATUSES)
    if target == "/calls":
        return sum(1 for call in CALLS if call["direction"] == "missed")
    return 0


def _tab(label: str, target: str, section: str, count: int, onPress):
    active = target == section
    kinds = [
        "wa-mobile-tab",
        "wa-mobile-tab-active" if active else "",
    ]
    children = [
        Text(
            className=cn("wa-mobile-tab-label", "wa-mobile-tab-label-active" if active else ""),
            children=[label],
        )
    ]
    if count:
        children.append(
            View(
                className="wa-mobile-tab-badge",
                children=[
                    Text(
                        className="wa-mobile-tab-badge-text",
                        children=[str(count) if count < 100 else "99+"],
                    )
                ],
            )
        )
    if active:
        children.append(View(className="wa-mobile-tab-underline"))
    return View(
        className=cn(*kinds),
        onPress=onPress,
        role="tab",
        accessibilityLabel=label,
        children=children,
    )


def MobileHeader():
    """Title, section actions and tab bar, only on narrow screens."""
    router = useRouter()
    path = router.pathname
    section = _section(path)
    titles = {
        "/": "WhatsApp",
        "/status": "Statuts",
        "/calls": "Appels",
        "/settings": "Paramètres",
    }
    actions = {
        "/": ("camera", "search", "menu"),
        "/status": ("camera", "edit"),
        "/calls": ("plus", "search"),
        "/settings": ("search", "menu"),
    }
    return (
        <View className="wa-mobile-header">
            <View className="wa-mobile-titlebar">
                <Text className="wa-mobile-title">{titles[section]}</Text>
                <View className="wa-mobile-actions">
                    {[
                        IconButton(icon=name, color="#54656f", size=21)
                        for name in actions[section]
                    ]}
                </View>
            </View>
            <View className="wa-mobile-tabs">
                {[
                    _tab(
                        label,
                        target,
                        section,
                        _badge(target),
                        lambda target=target: router.push(target),
                    )
                    for label, target in _TABS
                ]}
            </View>
        </View>
    )
