from ruo import Text, View, useRouter

from utils.cn import cn
from utils.nav import ITEMS


def BottomNav():
    # The mobile model: an Expo-style tab bar.
    router = useRouter()
    return (
        <View className="bottom-nav">
            {[
                <View
                    className={cn(
                        "bottom-item",
                        "bottom-item-active" if path == router.pathname else "",
                    )}
                    onPress={lambda target=path: router.push(target)}
                >
                    <View
                        className={cn(
                            "bottom-dot",
                            "bottom-dot-active" if path == router.pathname else "",
                        )}
                    />
                    <Text>{label}</Text>
                </View>
                for label, path in ITEMS
            ]}
        </View>
    )
