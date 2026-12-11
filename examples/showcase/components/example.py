"""Small gallery proving the reusable components and external CSS."""

from __future__ import annotations

from ruo import Element, Text, View, component, useState

from .badge import Badge
from .button import Button
from .card import Card, CardContent, CardDescription, CardFooter, CardHeader, CardTitle
from .input import Input, Label


@component
def ComponentGallery() -> Element:
    name, setName = useState("")
    clicks, setClicks = useState(0)

    return (
        <View className="component-gallery">
            <Card className="component-gallery-card">
                <CardHeader>
                    <View className="card-title-row">
                        <CardTitle>
                            <Text>Components shadcn-style</Text>
                        </CardTitle>
                        <Badge variant="secondary"><Text>Ruo</Text></Badge>
                    </View>
                    <CardDescription>
                        <Text>Dossier `components/`, CSS externe `style.css`, rendu GSk.</Text>
                    </CardDescription>
                </CardHeader>
                <CardContent>
                    <View className="form-field">
                        <Label>Nom</Label>
                        <Input
                            value={name}
                            placeholder="Votre nom"
                            onChange={setName}
                        />
                    </View>
                    <Text className="component-status">
                        {name if name else "Aucun nom saisi"}
                    </Text>
                </CardContent>
                <CardFooter>
                    <Button onPress={lambda: setClicks(clicks + 1)}>
                        <Text>{f"Cliquer ({clicks})"}</Text>
                    </Button>
                    <Button variant="outline" onPress={lambda: setName("")}>
                        <Text>Réinitialiser</Text>
                    </Button>
                </CardFooter>
            </Card>
        </View>
    )
