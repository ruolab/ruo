"""The calls section: log on the left, details on the right."""

from __future__ import annotations

from ruo import Text, View

from components.Avatar import Avatar
from components.IconButton import IconButton
from components.Icons import Icon
from data.chats import CALLS
from utils.cn import cn


def _direction(call: dict):
    """The small arrow that tells an incoming, outgoing or missed call."""
    if call["direction"] == "missed":
        return Icon("arrow-down-left", size=14, color="#ea0038")
    if call["direction"] == "incoming":
        return Icon("arrow-down-left", size=14, color="#00a884")
    return Icon("arrow-up-right", size=14, color="#00a884")


def _meta(call: dict) -> str:
    if call["direction"] == "missed":
        return f"Manqué · {call['time']}"
    if call["duration"]:
        return f"{call['time']} · {call['duration']}"
    return call["time"]


def CallRow(call: dict, selected: bool, onPress):
    """One line of the call log."""
    return (
        <View
            className={cn("wa-call-row", "wa-chat-row-active" if selected else "")}
            onPress={onPress}
            role="button"
            accessibilityLabel={f"Appel {call['name']}"}
        >
            <Avatar name={call["name"]} initials={call["initials"]} color={call["color"]} size={44} />
            <View className="wa-call-main">
                <Text
                    className={cn(
                        "wa-call-name",
                        "wa-call-name-missed" if call["direction"] == "missed" else "",
                    )}
                >
                    {call["name"]}
                </Text>
                <View className="wa-call-meta-row">
                    {_direction(call)}
                    <Text className="wa-call-meta">{_meta(call)}</Text>
                </View>
            </View>
            {Icon("video" if call["video"] else "calls", size=20, color="#00a884")}
        </View>
    )


def CallsList(selectedId: str | None, onSelect):
    """The left pane of the calls section."""
    return (
        <View className="wa-list-pane">
            <View className="wa-list-header">
                <View className="wa-list-titlebar wa-desktop-only">
                    <Text className="wa-list-title">Appels</Text>
                    <View className="wa-row wa-gap-1">
                        <IconButton icon="plus" />
                        <IconButton icon="search" />
                        <IconButton icon="menu" />
                    </View>
                </View>
            </View>
            <View className="wa-chat-scroll">
                <Text className="wa-section-label">Récents</Text>
                {[
                    CallRow(
                        call,
                        call["id"] == selectedId,
                        lambda callId=call["id"]: onSelect(callId),
                    )
                    for call in CALLS
                ]}
                <View className="wa-status-privacy">
                    {Icon("lock", size=14, color="#8696a0")}
                    <Text className="wa-status-privacy-text">
                        Les appels sont chiffrés de bout en bout.
                    </Text>
                </View>
            </View>
        </View>
    )


def _action(icon: str, label: str, primary: bool = True):
    return (
        <View className={cn("wa-call-action", "wa-call-action-primary" if primary else "")}>
            {Icon(icon, size=18, color="#ffffff" if primary else "#00a884")}
            <Text
                className={cn(
                    "wa-call-action-text",
                    "wa-call-action-text-primary" if primary else "",
                )}
            >
                {label}
            </Text>
        </View>
    )


def CallDetail(call: dict | None):
    """The right pane: who was called, how, and for how long."""
    if call is None:
        return (
            <View className="wa-empty wa-desktop-only">
                <View className="wa-empty-art">{Icon("calls", size=48, color="#8696a0")}</View>
                <Text className="wa-empty-title">Vos appels apparaissent ici</Text>
                <Text className="wa-empty-text">Sélectionnez un appel pour voir les détails.</Text>
            </View>
        )
    direction = {
        "incoming": "Appel entrant",
        "outgoing": "Appel sortant",
        "missed": "Appel manqué",
    }[call["direction"]]
    kind = "Appel vidéo" if call["video"] else "Appel vocal"
    detailTime = call["time"] + (f" · {call['duration']}" if call["duration"] else "")
    return (
        <View className="wa-call-detail wa-desktop-only">
            <View className="wa-call-detail-card">
                {Avatar(
                    name=call["name"],
                    initials=call["initials"],
                    color=call["color"],
                    size=96,
                )}
                <Text className="wa-call-detail-name">{call["name"]}</Text>
                <Text className="wa-call-detail-meta">
                    {kind} · {direction}
                </Text>
                <Text className="wa-call-detail-time">{detailTime}</Text>
                <View className="wa-call-detail-actions">
                    {_action("calls", "Appel vocal")}
                    {_action("video", "Appel vidéo", primary=False)}
                </View>
                <View className="wa-call-detail-history">
                    {Icon("info", size=15, color="#8696a0")}
                    <Text className="wa-call-detail-history-text">
                        L'historique complet est conservé dans l'onglet Appels.
                    </Text>
                </View>
            </View>
        </View>
    )
