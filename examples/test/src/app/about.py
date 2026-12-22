from ruo import Text, View, useRouter


def About(params):
    router = useRouter()

    def goBack():
        router.back()

    return (
        <View className="flex-col gap-3">
            <Text className="text-2xl font-bold">About</Text>
            <Text className="text-sm text-muted">
                One codebase, native rendering, no bridge.
            </Text>
            <View className="flex-row items-center gap-2 cursor-pointer" onPress={goBack}>
                <Text className="text-sm font-medium">Go back</Text>
            </View>
        </View>
    )
