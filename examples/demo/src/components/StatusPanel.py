"""Status updates: the list, the wide-screen preview and the story viewer."""

from __future__ import annotations

from ruo import Input, Text, View

from components.Avatar import Avatar
from components.IconButton import IconButton
from components.Icons import Icon
from data.chats import ME, STATUSES
from utils.cn import cn


def _ring(inner, seen: bool):
    """The green (unseen) or gray (seen) ring around a status avatar."""
    return View(
        className=cn("wa-status-ring", "wa-status-ring-seen" if seen else ""),
        children=[inner],
    )


def _myStatusRow():
    return (
        <View className="wa-status-row">
            <View className="wa-my-status">
                <Avatar name={ME["name"]} initials={ME["initials"]} color={ME["color"]} size={44} />
                <View className="wa-my-status-plus">{Icon("plus", size=12, color="#ffffff")}</View>
            </View>
            <View className="wa-status-main">
                <Text className="wa-status-name">Mon statut</Text>
                <Text className="wa-status-time">Ajoutez une mise à jour</Text>
            </View>
        </View>
    )


def _statusRow(status: dict, onPress):
    return (
        <View
            className="wa-status-row"
            onPress={onPress}
            role="button"
            accessibilityLabel={f"Statut {status['name']}"}
        >
            {_ring(
                Avatar(
                    name=status["name"],
                    initials=status["initials"],
                    color=status["color"],
                    size=44,
                ),
                status["seen"],
            )}
            <View className="wa-status-main">
                <Text className="wa-status-name">{status["name"]}</Text>
                <Text className="wa-status-time">{status["time"]}</Text>
            </View>
        </View>
    )


def StatusList(selectedId: str | None, onSelect):
    """The left pane: my status, then recent updates."""
    return (
        <View className="wa-list-pane wa-status-pane">
            <View className="wa-list-header">
                <View className="wa-list-titlebar wa-desktop-only">
                    <Text className="wa-list-title">Statuts</Text>
                    <View className="wa-row wa-gap-1">
                        <IconButton icon="camera" />
                        <IconButton icon="edit" />
                        <IconButton icon="menu" />
                    </View>
                </View>
            </View>
            <View className="wa-chat-scroll">
                {_myStatusRow()}
                <Text className="wa-section-label">Mises à jour récentes</Text>
                {[
                    _statusRow(status, lambda statusId=status["id"]: onSelect(statusId))
                    for status in STATUSES
                ]}
                <View className="wa-status-privacy">
                    {Icon("lock", size=14, color="#8696a0")}
                    <Text className="wa-status-privacy-text">
                        Vos mises à jour sont chiffrées de bout en bout.
                    </Text>
                </View>
            </View>
        </View>
    )


def StatusPreview(status: dict | None):
    """The right pane on wide screens: the selected status, enlarged."""
    if status is None:
        return View(className="wa-empty wa-desktop-only")
    return (
        <View className="wa-status-preview wa-desktop-only">
            <View className="wa-status-preview-card">
                <View className="wa-status-preview-top">
                    {Avatar(
                        name=status["name"],
                        initials=status["initials"],
                        color=status["color"],
                        size=56,
                    )}
                    <Text className="wa-status-preview-name">{status["name"]}</Text>
                    <Text className="wa-status-preview-time">{status["time"]}</Text>
                </View>
                <Text className="wa-status-preview-text">{status["text"]}</Text>
                <View className="wa-status-preview-footer">
                    {Icon("status", size=16, color="#8696a0")}
                    <Text className="wa-status-preview-footer-text">Mise à jour récente</Text>
                </View>
            </View>
        </View>
    )


def StatusViewer(status: dict, onClose):
    """The story overlay, opened by tapping a status."""
    return (
        <View className="wa-status-overlay">
            <View className="wa-story">
                <View className="wa-story-progress">
                    {[
                        View(
                            className="wa-story-segment",
                            children=[
                                View(
                                    className=cn(
                                        "wa-story-segment-fill",
                                        "wa-story-segment-fill-done" if index == 0 else "",
                                    )
                                )
                            ],
                        )
                        for index in range(3)
                    ]}
                </View>
                <View className="wa-story-header">
                    {Avatar(
                        name=status["name"],
                        initials=status["initials"],
                        color=status["color"],
                        size=36,
                    )}
                    <View className="wa-story-heading">
                        <Text className="wa-story-name">{status["name"]}</Text>
                        <Text className="wa-story-time">{status["time"]}</Text>
                    </View>
                    <View
                        className="wa-story-close"
                        onPress={onClose}
                        role="button"
                        accessibilityLabel="Fermer"
                    >
                        {Icon("close", size=20, color="#ffffff")}
                    </View>
                </View>
                <View className="wa-story-body">
                    <Text className="wa-story-text">{status["text"]}</Text>
                </View>
                <View className="wa-story-footer">
                    <Input className="wa-story-input" placeholder="Répondre…" />
                    {Icon("emoji", size=22, color="#8696a0")}
                </View>
            </View>
        </View>
    )
