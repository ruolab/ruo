from ruo import View

from components.ChatList import ChatList
from components.Conversation import Conversation


def Chat(params):
    """One conversation. The list stays beside it on wide screens."""
    chatId = params.get("id", "")
    return (
        <View className="wa-screen">
            <ChatList selectedId={chatId} className="wa-desktop-only" />
            <Conversation chatId={chatId} />
        </View>
    )
