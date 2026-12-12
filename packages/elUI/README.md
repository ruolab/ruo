# El UI

Composants d'interface et jeu d'icônes pour [Ruo](https://github.com/ruolab/ruo), en 100 % Python
avec le JSX de Ruo. Le principe est celui de [shadcn/ui](https://github.com/shadcn-ui/ui) : le code
est copié dans votre projet par la CLI, vous le possédez et le modifiez. Les icônes s'inspirent de
[Lucide](https://github.com/lucide-icons/lucide) et
[Heroicons](https://github.com/tailwindlabs/heroicons).

## Installation

Depuis le workspace Ruo :

```bash
uv sync --all-packages
```

Le package n'est pas encore publié sur PyPI. En standalone, installez Ruo puis El UI depuis leurs
dépôts :

```bash
uv add "ruo @ git+https://github.com/ruolab/ruo#subdirectory=packages/ruo"
uv add "elUI @ git+https://github.com/ruolab/elUI"
```

## Ajouter des composants

```bash
ruo add elUI/button
ruo add elUI/icon elUI/card elUI/alert
```

`ruo add` copie les fichiers dans `component/ui/`, ajoute les exports dans
`component/ui/__init__.py`, récupère récursivement les dépendances du registre (`utils`, `tailwind`,
`elUI/theme`...) et enregistre l'installation dans `.ruo/registry.json`.

## Mettre à jour

```bash
ruo update                 # tous les composants installés
ruo update elUI/button     # un composant précis
ruo update --force        # écrase aussi les fichiers que vous avez modifiés
```

`ruo update` compare chaque fichier au hash enregistré dans `.ruo/registry.json` :

- fichier intact → il est remplacé par la dernière version du registre ;
- fichier modifié → il est conservé (`Skipped customized`) sauf avec `--force` ;
- fichier supprimé → il est signalé (`Missing`) et restauré avec `--force`.

## Supprimer

```bash
ruo remove elUI/button
```

Un fichier modifié n'est supprimé qu'avec `--force`. Les dépendances partagées (`utils`,
`style.css`...) restent en place.

## Éléments du registre

| Élément | Contenu |
| --- | --- |
| `elUI/theme` | Jetons du thème El UI (clair + sombre) dans `style.css` |
| `elUI/icon` | `Icon` + 53 icônes sur grille 24 × 24 (`Icon("home")`) |
| `elUI/button` | `Button`, `buttonVariants` |
| `elUI/badge` | `Badge`, `badgeVariants` |
| `elUI/card` | `Card`, `CardHeader`, `CardTitle`, `CardDescription`, `CardContent`, `CardFooter`, `CardAction` |
| `elUI/input` | `Input` |
| `elUI/label` | `Label` |
| `elUI/alert` | `Alert`, `AlertTitle`, `AlertDescription` |
| `elUI/avatar` | `Avatar`, `AvatarImage`, `AvatarFallback` |
| `elUI/separator` | `Separator` |
| `elUI/skeleton` | `Skeleton` |

## Utilisation

```python
from ruo import Text, View
from component.ui import Button, Card, CardTitle, Icon

def Home():
    return (
        <View className="flex flex-col gap-3 p-6">
            <Card>
                <CardTitle>El UI</CardTitle>
                <Button onPress=lambda: print("ok")>
                    <Icon name="plus" size={16} />
                    <Text>Nouveau</Text>
                </Button>
            </Card>
        </View>
    )
```

Les utilitaires Tailwind utilisés par les composants sont générés par `utils/tailwind.py` :
ajoutez `tailwindCss()` à la feuille de styles de votre application, comme dans
`examples/showcase` du dépôt Ruo.

## Développement

```bash
uv run pytest packages/elUI
uv run ruff check packages/elUI
uv run ruff format --check packages/elUI
uv run mypy packages/elUI
```

Les modèles sont dans `src/elui/templates/*.pyt` (JSX Ruo, copiés en `.py`) et le registre dans
`src/elui/registry.py`. Pour ajouter une icône : complétez `ICON_NODES` dans `icon.pyt`.

## Licence

MIT.
