from ruo import Text, View, useRouter

from utils.cn import cn
from utils.nav import ITEMS


def Sidebar():
    # The large-screen model: a shadcn-style sidebar, soft and quiet.
    router = useRouter()
    return (
        <View className="sidebar">
            <View className="flex-row items-center gap-2 px-3 py-2">
                <View className="w-6 h-6 rounded-md bg-accent" />
                <Text className="text-lg font-bold">Ruo</Text>
            </View>
            <Text className="text-xs text-muted uppercase px-3 py-1">Platform</Text>
            {[
                <View
                    className={cn(
                        "nav-item",
                        "nav-item-active" if path == router.pathname else "",
                    )}
                    onPress={lambda target=path: router.push(target)}
                >
                    <Text>{label}</Text>
                </View>
                for label, path in ITEMS
            ]}
            <View className="mt-auto px-3 py-2">
                <Text className="text-xs text-muted">v0.1.0</Text>
            </View>
        </View>
    )
