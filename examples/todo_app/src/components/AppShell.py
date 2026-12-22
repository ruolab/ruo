from ruo import View

from components.BottomNav import BottomNav
from components.Sidebar import Sidebar


def AppShell(children=()):
    # The responsive frame: sidebar on desktop, bottom bar on mobile.
    return (
        <View className="app flex-col">
            <View className="flex-1 flex-row min-w-0">
                <Sidebar />
                <View className="flex-1 flex-col gap-4 p-5 overflow-auto">{children}</View>
            </View>
            <BottomNav />
        </View>
    )
