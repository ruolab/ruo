"""A full conversation: header, message list and composer."""

from __future__ import annotations

from ruo import Text, View, useEffect, useState, useRouter

from components.Avatar import Avatar
from components.Composer import Composer
from components.IconButton import IconButton
from components.Icons import Icon
from components.MessageBubble import MessageBubble
from data.chats import addMessage, getChat, markRead
from utils.cn import cn


def Conversation(chatId: str):
    """The chat view for *chatId*, with a working message composer."""
    router = useRouter()
    chat = getChat(chatId)
    messages, setMessages = useState(list(chat["messages"]) if chat else [])
    draft, setDraft = useState("")

    def read() -> None:
        markRead(chatId)

    useEffect(read, [chatId])

    if chat is None:
        return (
            <View className="wa-conv wa-conv-missing">
                <Text className="wa-empty-title">Discussion introuvable</Text>
                <Text className="wa-empty-text">Cette conversation n'existe pas ou a été supprimée.</Text>
            </View>
        )

    def send() -> None:
        text = draft.strip()
        if not text:
            return
        addMessage(chatId, text)
        updated = getChat(chatId)
        setMessages(list(updated["messages"]) if updated else [])
        setDraft("")

    def onKeyDown(event) -> None:
        if event.key == "Enter":
            send()

    def goBack() -> None:
        router.back()

    return (
        <View className="wa-conv">
            <View className="wa-conv-header">
                <View
                    className="wa-conv-back wa-mobile-only"
                    onPress={goBack}
                    role="button"
                    accessibilityLabel="Retour"
                >
                    {Icon("back", size=22, color="#54656f")}
                </View>
                <Avatar
                    name={chat["name"]}
                    initials={chat["initials"]}
                    color={chat["color"]}
                    size={40}
                />
                <View className="wa-conv-heading">
                    <Text className="wa-conv-name">{chat["name"]}</Text>
                    <Text
                        className={cn(
                            "wa-conv-sub",
                            "wa-conv-sub-online" if chat["presence"] == "en ligne" else "",
                        )}
                    >
                        {chat["presence"]}
                    </Text>
                </View>
                <View className="wa-conv-actions">
                    <IconButton icon="video" />
                    <IconButton icon="calls" />
                    <IconButton icon="search" className="wa-desktop-only" />
                    <IconButton icon="menu" />
                </View>
            </View>
            <View className="wa-messages">
                {[MessageBubble(entry, chat) for entry in reversed(messages)]}
            </View>
            <Composer draft={draft} onChange={setDraft} onSend={send} onKeyDown={onKeyDown} />
        </View>
    )
