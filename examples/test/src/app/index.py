from ruo import Text, View

from components.Card import Card


def Home(params):
    stats = (
        ("Visitors", "12,480"),
        ("Conversion", "3.2%"),
        ("Revenue", "$8,920"),
    )
    activity = (
        ("Isabella Davis", "Signed up", "2 min"),
        ("Jackson Lee", "Upgraded", "18 min"),
        ("Martin Kim", "Invited a teammate", "1 h"),
    )
    return (
        <View className="flex-col gap-4">
            <View className="flex-col gap-1">
                <Text className="text-2xl font-bold">Dashboard</Text>
                <Text className="text-sm text-muted">
                    A Ruo starter: file-based routing, Tailwind-style utilities
                    and a responsive shell.
                </Text>
            </View>
            <View className="flex-row flex-wrap gap-3">
                {[<Card label={label} value={value} /> for label, value in stats]}
            </View>
            <View className="flex-col gap-2 bg-card rounded-lg border p-4">
                <Text className="text-lg font-bold">Recent activity</Text>
                {[
                    <View className="flex-row justify-between py-1">
                        <Text className="text-sm">{who}</Text>
                        <Text className="text-xs text-muted">
                            {what} - {when}
                        </Text>
                    </View>
                    for who, what, when in activity
                ]}
            </View>
        </View>
    )
