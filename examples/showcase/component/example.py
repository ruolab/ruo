"""Small gallery proving reusable shadcn-style components + Tailwind classes."""

from __future__ import annotations

from ruo import Element, Text, View, component, useState
from utils.cn import cn

from .ui import (
    Badge,
    Button,
    Card,
    CardAction,
    CardContent,
    CardDescription,
    CardFooter,
    CardHeader,
    CardTitle,
    Input,
    Label,
)


def ComponentGallery() -> Element:
    name, setName = useState("")
    clicks, setClicks = useState(0)

    return (
        <View className={cn("mx-4 mt-4 flex w-full max-w-4xl flex-col gap-4")}>
            <Card className="mx-auto w-full">
                <CardHeader>
                    <CardTitle>
                        <Text className="text-lg">Components shadcn-style</Text>
                    </CardTitle>
                    <CardDescription>
                        <Text>Dossier `component/ui`, utilitaires `utils`, CSS `style.css`.</Text>
                    </CardDescription>
                    <CardAction>
                        <Badge variant="secondary"><Text>Ruo</Text></Badge>
                    </CardAction>
                </CardHeader>
                <CardContent>
                    <View className="flex flex-col gap-4">
                        <View className="flex flex-col gap-2">
                            <Label>Nom</Label>
                            <Input
                                value={name}
                                placeholder="Votre nom"
                                onChange={setName}
                            />
                        </View>
                        <Text className="text-sm text-muted-foreground">
                            {name if name else "Aucun nom saisi"}
                        </Text>
                    </View>
                </CardContent>
                <CardFooter>
                    <Button className=" rounded-xl flex items-center justify-center pt-2 my-3" onPress={lambda: setClicks(clicks + 1)}>
                        <Text style={ {"color": 'red' }}>+ {clicks}</Text>

                    </Button>
                    <Button className="rounded-xl flex items-center justify-center pt-2 my-3" onPress={lambda: setClicks(clicks - 1)}>
                        <Text>-</Text>
                    </Button>
                    <Button className="rounded-xl" variant="outline" onPress={lambda: setName("")}>
                        <Text>Réinitialiser</Text>
                    </Button>
                </CardFooter>
            </Card>
        </View>
    )
