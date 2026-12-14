"""Settings: profile, option groups, toggles and an about card."""

from __future__ import annotations

from ruo import Text, View, useState

from components.Avatar import Avatar
from components.IconButton import IconButton
from components.Icons import Icon
from components.Toggle import Toggle
from data.chats import ME


def SettingsRow(icon: str, label: str, value: str = "", onPress=None):
    """One navigable settings line."""
    return (
        <View className="wa-settings-row" onPress={onPress}>
            <View className="wa-settings-icon">{Icon(icon, size=18, color="#54656f")}</View>
            <Text className="wa-settings-label">{label}</Text>
            {(Text(className="wa-settings-value", children=[value]) if value else None)}
            {Icon("chevron-right", size=18, color="#8696a0")}
        </View>
    )


def _toggleRow(icon: str, label: str, checked: bool, onChange):
    return (
        <View className="wa-settings-row">
            <View className="wa-settings-icon">{Icon(icon, size=18, color="#54656f")}</View>
            <Text className="wa-settings-label">{label}</Text>
            {Toggle(checked, onChange, label)}
        </View>
    )


def SettingsPane():
    """The left pane: who you are, then the usual WhatsApp settings."""
    notifications, setNotifications = useState(True)
    dataSaver, setDataSaver = useState(False)
    return (
        <View className="wa-list-pane wa-settings-pane">
            <View className="wa-list-header">
                <View className="wa-list-titlebar wa-desktop-only">
                    <Text className="wa-list-title">Paramètres</Text>
                    <View className="wa-row wa-gap-1">
                        <IconButton icon="search" />
                    </View>
                </View>
            </View>
            <View className="wa-chat-scroll">
                <View className="wa-profile">
                    <Avatar
                        name={ME["name"]}
                        initials={ME["initials"]}
                        color={ME["color"]}
                        size={64}
                    />
                    <View className="wa-profile-main">
                        <Text className="wa-profile-name">{ME["name"]}</Text>
                        <Text className="wa-profile-sub">{ME["phone"]}</Text>
                    </View>
                    {Icon("edit", size=18, color="#8696a0")}
                </View>
                <View className="wa-settings-group">
                    {SettingsRow("user", "Compte", ME["phone"])}
                    {SettingsRow("shield", "Confidentialité")}
                    {SettingsRow("chat", "Discussions")}
                    {SettingsRow("bell", "Notifications")}
                    {SettingsRow("storage", "Stockage et données")}
                    {SettingsRow("help", "Aide")}
                </View>
                <Text className="wa-section-label">Préférences</Text>
                <View className="wa-settings-group">
                    {_toggleRow("bell", "Notifications", notifications, setNotifications)}
                    {_toggleRow("storage", "Économiseur de données", dataSaver, setDataSaver)}
                    {SettingsRow("image", "Apparence", "Clair")}
                    {SettingsRow("status", "Langue", "Français")}
                </View>
                <Text className="wa-settings-footer">WhatsApp pour Ruo · v0.1.0</Text>
            </View>
        </View>
    )


def AboutPane():
    """The right pane: what this demo is."""
    return (
        <View className="wa-about wa-desktop-only">
            <View className="wa-about-card">
                <View className="wa-about-logo">{Icon("chat", size=40, color="#ffffff")}</View>
                <Text className="wa-about-title">WhatsApp pour Ruo</Text>
                <Text className="wa-about-version">Version 0.1.0</Text>
                <Text className="wa-about-text">
                    Une interface WhatsApp dessinée avec Ruo : un seul code, rendu natif sur le web
                    et sur le bureau.
                </Text>
                <View className="wa-about-rows">
                    {SettingsRow("lock", "Chiffrement de bout en bout")}
                    {SettingsRow("image", "Thème clair")}
                    {SettingsRow("status", "Français")}
                </View>
                <Text className="wa-about-footer">Construit avec Ruo · exemple de démonstration</Text>
            </View>
        </View>
    )
