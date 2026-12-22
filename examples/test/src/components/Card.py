from ruo import Text, View


def Card(label, value):
    return (
        <View className="flex-1 flex-col gap-1 bg-card rounded-lg border p-4">
            <Text className="text-xs text-muted">{label}</Text>
            <Text className="text-lg font-bold">{value}</Text>
        </View>
    )
