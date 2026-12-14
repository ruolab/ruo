"""The conversation list, shared by the chats screen and the chat screen."""

from __future__ import annotations

from collections.abc import Callable

from ruo import Element, Input, Text, View, useState, useRouter

from components.Avatar import Avatar
from components.IconButton import IconButton
from components.Icons import Icon
from data.chats import CHATS, lastMessage, previewOf
from utils.cn import cn

_FILTERS = (
    ("all", "Tout"),
    ("unread", "Non lus"),
    ("groups", "Groupes"),
)


def _tick(latest: dict) -> Element | None:
    """The delivery state in front of an outgoing preview."""
    if not latest["mine"]:
        return None
    if latest["status"] == "read":
        return Icon("check-double", size=15, color="#53bdeb")
    if latest["status"] == "delivered":
        return Icon("check-double", size=15, color="#8696a0")
    return Icon("check", size=15, color="#8696a0")


def ChatRow(chat: dict, selected: bool, onPress: Callable[[], None]):
    """One conversation line: avatar, name, preview, time and badges."""
    latest = lastMessage(chat)
    return (
        <View
            className={cn("wa-chat-row", "wa-chat-row-active" if selected else "")}
            onPress={onPress}
            role="button"
            accessibilityLabel={f"Discussion {chat['name']}"}
        >
            <Avatar name={chat["name"]} initials={chat["initials"]} color={chat["color"]} size={49} />
            <View className="wa-chat-main">
                <View className="wa-chat-line">
                    <View className="wa-chat-name-row">
                        <Text className="wa-chat-name">{chat["name"]}</Text>
                        {(
                            <View className="wa-verified">
                                {Icon("check", size=9, color="#ffffff", strokeWidth=3)}
                            </View>
                        ) if chat.get("verified") else None}
                    </View>
                    <Text
                        className={cn(
                            "wa-chat-time",
                            "wa-chat-time-unread" if chat["unread"] else "",
                        )}
                    >
                        {chat["time"]}
                    </Text>
                </View>
                <View className="wa-chat-line">
                    <View className="wa-chat-preview-row">
                        {_tick(latest)}
                        <Text className="wa-chat-preview">{previewOf(chat)}</Text>
                    </View>
                    <View className="wa-chat-flags">
                        {Icon("bell-off", size=14, color="#8696a0") if chat["muted"] else None}
                        {(
                            <View className="wa-badge">
                                <Text className="wa-badge-text">{str(chat["unread"])}</Text>
                            </View>
                        ) if chat["unread"] else None}
                    </View>
                </View>
            </View>
        </View>
    )


def _matches(chat: dict, query: str, filterName: str) -> bool:
    if filterName == "unread" and not chat["unread"]:
        return False
    if filterName == "groups" and not chat["group"]:
        return False
    needle = query.strip().lower()
    if not needle:
        return True
    if needle in chat["name"].lower() or needle in previewOf(chat).lower():
        return True
    return any(needle in (entry["text"] or "").lower() for entry in chat["messages"])


def ChatList(selectedId: str | None = None, className: str = "", onSelect=None):
    """The list pane. On wide screens it sits next to the conversation."""
    router = useRouter()
    query, setQuery = useState("")
    filterName, setFilter = useState("all")
    chats = [chat for chat in CHATS if _matches(chat, query, filterName)]

    def choose(chatId: str) -> None:
        if onSelect is not None:
            onSelect(chatId)
        else:
            router.push(f"/chat/{chatId}")

    return (
        <View className={cn("wa-list-pane", className)}>
            <View className="wa-list-header">
                <View className="wa-list-titlebar wa-desktop-only">
                    <Text className="wa-list-title">WhatsApp</Text>
                    <View className="wa-row wa-gap-1">
                        <IconButton icon="compose" />
                        <IconButton icon="menu" />
                    </View>
                </View>
                <View className="wa-search">
                    {Icon("search", size=18, color="#54656f")}
                    <Input
                        className="wa-search-input"
                        placeholder="Rechercher une discussion"
                        value={query}
                        onChange={setQuery}
                    />
                </View>
                <View className="wa-filters">
                    {[
                        View(
                            className=cn(
                                "wa-chip",
                                "wa-chip-active" if name == filterName else "",
                            ),
                            onPress=lambda name=name: setFilter(name),
                            children=[
                                Text(
                                    className=cn(
                                        "wa-chip-text",
                                        "wa-chip-text-active" if name == filterName else "",
                                    ),
                                    children=[label],
                                )
                            ],
                        )
                        for name, label in _FILTERS
                    ]}
                </View>
            </View>
            <View className="wa-chat-scroll">
                {[
                    ChatRow(
                        chat,
                        chat["id"] == selectedId,
                        lambda chatId=chat["id"]: choose(chatId),
                    )
                    for chat in chats
                ]}
                {(
                    <Text className="wa-list-empty">Aucune discussion trouvée.</Text>
                ) if not chats else None}
            </View>
        </View>
    )
