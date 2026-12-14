from ruo import View

from components.SettingsPanel import AboutPane, SettingsPane


def Settings(params):
    """Profile, preferences, and the about card on wide screens."""
    return (
        <View className="wa-screen">
            <SettingsPane />
            <AboutPane />
        </View>
    )
