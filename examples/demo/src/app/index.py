from ruo import View

from components.ChatList import ChatList
from components.EmptyChat import EmptyChat


def Home(params):
    """Discussions: the list, plus the empty right pane on wide screens."""
    return (
        <View className="wa-screen">
            <ChatList />
            <EmptyChat />
        </View>
    )
