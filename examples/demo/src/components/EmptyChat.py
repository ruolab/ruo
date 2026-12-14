"""The empty right pane shown on wide screens before a chat is picked."""

from __future__ import annotations

from ruo import Text, View

from components.Icons import Icon


def EmptyChat():
    """A quiet placeholder: lock, title and one line of explanation."""
    return (
        <View className="wa-empty wa-desktop-only">
            <View className="wa-empty-art">{Icon("lock", size=52, color="#8696a0")}</View>
            <Text className="wa-empty-title">WhatsApp pour Ruo</Text>
            <Text className="wa-empty-text">
                Sélectionnez une discussion pour commencer. Vos messages sont chiffrés de bout en
                bout.
            </Text>
        </View>
    )
