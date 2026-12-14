# ELUI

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

Le package n'est pas encore publié sur PyPI. En standalone, installez Ruo puis ELUI depuis leurs
dépôts :

```bash
uv add "ruo @ git+https://github.com/ruolab/ruo#subdirectory=packages/ruo"
uv add "elui @ git+https://github.com/ruolab/elui"
```

## Ajouter des composants

```bash
ruo add elui/button
ruo add elui/icon elui/card elui/alert
```

`ruo add` copie les fichiers dans `component/ui/`, ajoute les exports dans
`component/ui/__init__.py`, récupère récursivement les dépendances du registre (`utils`, `tailwind`,
`elui/theme`...) et enregistre l'installation dans `.ruo/registry.json`.

## Mettre à jour

```bash
ruo update                 # tous les composants installés
ruo update elui/button     # un composant précis
ruo update --force        # écrase aussi les fichiers que vous avez modifiés
```

`ruo update` compare chaque fichier au hash enregistré dans `.ruo/registry.json` :

- fichier intact → il est remplacé par la dernière version du registre ;
- fichier modifié → il est conservé (`Skipped customized`) sauf avec `--force` ;
- fichier supprimé → il est signalé (`Missing`) et restauré avec `--force`.

## Supprimer

```bash
ruo remove elui/button
```

Un fichier modifié n'est supprimé qu'avec `--force`. Les dépendances partagées (`utils`,
`style.css`...) restent en place.

## Éléments du registre

| Élément | Contenu |
| --- | --- |
| `elui/theme` | Jetons du thème ELUI (clair + sombre) dans `style.css` |
| `elui/icon` | 2 725 icônes par famille (`icons/user.py` : `User`, `Users`...), variantes Heroicons, motion Ruo |
| `elui/button` | `Button`, `buttonVariants` |
| `elui/badge` | `Badge`, `badgeVariants` |
| `elui/card` | `Card`, `CardHeader`, `CardTitle`, `CardDescription`, `CardContent`, `CardFooter`, `CardAction` |
| `elui/input` | `Input` |
| `elui/label` | `Label` |
| `elui/alert` | `Alert`, `AlertTitle`, `AlertDescription` |
| `elui/avatar` | `Avatar`, `AvatarImage`, `AvatarFallback` |
| `elui/separator` | `Separator` |
| `elui/skeleton` | `Skeleton` |
| `elui/kbd` | `Kbd`, `KbdGroup` |
| `elui/spinner` | `Spinner` |
| `elui/progress` | `Progress` |
| `elui/empty` | `Empty`, `EmptyHeader`, `EmptyMedia`, `EmptyTitle`, `EmptyDescription`, `EmptyContent` |
| `elui/field` | `Field`, `FieldLabel`, `FieldDescription`, `FieldError` |
| `elui/input-group` | `InputGroup`, `InputGroupAddon`, `InputGroupInput` |
| `elui/toggle` | `Toggle` |
| `elui/toggle-group` | `ToggleGroup` |
| `elui/checkbox` | `Checkbox` |
| `elui/switch` | `Switch` |
| `elui/tabs` | `Tabs` |
| `elui/breadcrumb` | `Breadcrumb`, `BreadcrumbList`, `BreadcrumbItem`, `BreadcrumbLink`, `BreadcrumbPage`, `BreadcrumbSeparator` |
| `elui/pagination` | `Pagination`, `PaginationLink`, `PaginationPrevious`, `PaginationNext`, `PaginationEllipsis` |
| `elui/dialog` | `Dialog`, `DialogHeader`, `DialogTitle`, `DialogDescription`, `DialogFooter`, `DialogClose` |
| `elui/select` | `Select` |
| `elui/native-select` | `NativeSelect` |
| `elui/button-group` | `ButtonGroup`, `ButtonGroupText`, `ButtonGroupSeparator` |
| `elui/item` | `Item`, `ItemGroup`, `ItemSeparator`, `ItemMedia`, `ItemContent`, `ItemTitle`, `ItemDescription`, `ItemActions`, `ItemHeader`, `ItemFooter` |
| `elui/table` | `Table`, `TableHeader`, `TableBody`, `TableFooter`, `TableRow`, `TableHead`, `TableCell`, `TableCaption` |
| `elui/tooltip` | `Tooltip` |
| `elui/popover` | `Popover` |
| `elui/toast` | `Toast`, `ToastTitle`, `ToastDescription`, `ToastAction` |
| `elui/accordion` | `Accordion` |
| `elui/calendar` | `Calendar` |
| `elui/radio-group` | `RadioGroup` |
| `elui/slider` | `Slider` |
| `elui/textarea` | `Textarea` |
| `elui/input-otp` | `InputOTP` |
| `elui/combobox` | `Combobox` |
| `elui/command` | `Command` |
| `elui/dropdown-menu` | `DropdownMenu`, `DropdownMenuItem`, `DropdownMenuLabel`, `DropdownMenuSeparator`, `DropdownMenuShortcut` |
| `elui/sheet` | `Sheet`, `SheetHeader`, `SheetTitle`, `SheetDescription`, `SheetFooter` |
| `elui/drawer` | `Drawer`, `DrawerHeader`, `DrawerTitle`, `DrawerDescription`, `DrawerFooter` |
| `elui/alert-dialog` | `AlertDialog`, `AlertDialogHeader`, `AlertDialogTitle`, `AlertDialogDescription`, `AlertDialogFooter`, `AlertDialogAction`, `AlertDialogCancel` |
| `elui/sonner` | `Sonner` |
| `elui/collapsible` | `Collapsible` |
| `elui/scroll-area` | `ScrollArea`, `ScrollBar` |
| `elui/aspect-ratio` | `AspectRatio` |
| `elui/hover-card` | `HoverCard` |
| `elui/menubar` | `Menubar`, `MenubarMenu`, `MenubarItem`, `MenubarLabel`, `MenubarSeparator`, `MenubarShortcut` |
| `elui/navigation-menu` | `NavigationMenu`, `NavigationMenuList`, `NavigationMenuItem`, `NavigationMenuTrigger`, `NavigationMenuContent`, `NavigationMenuLink` |
| `elui/context-menu` | `ContextMenu`, `ContextMenuItem`, `ContextMenuLabel`, `ContextMenuSeparator`, `ContextMenuShortcut` |
| `elui/toolbar` | `Toolbar`, `ToolbarGroup`, `ToolbarButton`, `ToolbarToggleGroup`, `ToolbarSeparator`, `ToolbarLink` |
| `elui/resizable` | `ResizablePanelGroup`, `ResizablePanel`, `ResizableHandle` |
| `elui/sidebar` | `Sidebar`, `SidebarHeader`, `SidebarContent`, `SidebarFooter`, `SidebarGroup`, `SidebarGroupLabel`, `SidebarItem` |
| `elui/chart` | `ChartContainer`, `BarChart`, `LineChart`, `ChartLegend` |
| `elui/carousel` | `Carousel` |
| `elui/data-table` | `DataTable` |
| `elui/form` | `Form`, `FormField`, `FormItem`, `FormLabel`, `FormControl`, `FormDescription`, `FormMessage`, `FormSubmit` |
| `elui/date-picker` | `DatePicker` |
| `elui/number-field` | `NumberField` |
| `elui/segmented-control` | `SegmentedControl` |
| `elui/meter` | `Meter` |
| `elui/autocomplete` | `Autocomplete` |
| `elui/checkbox-group` | `CheckboxGroup` |
| `elui/composer` | `Composer` |
| `elui/fieldset` | `Fieldset`, `FieldsetLegend`, `FieldsetDescription` |
| `elui/frame` | `Frame`, `FrameHeader`, `FrameTitle`, `FrameDescription`, `FramePanel`, `FrameFooter` |
| `elui/group` | `Group`, `GroupItem`, `GroupText`, `GroupSeparator` |

La plupart des composants exposent des variantes (`variant`, `size`) : `button`, `badge`,
`card`, `input`, `dialog`, `dropdown-menu`, `table`, `toolbar`, `meter`, `progress`, `toggle`,
`alert`, `toast`, `sheet`... Une variante inconnue retombe sur la variante par défaut, sauf pour les
icônes où elle lève une `ValueError` explicite.

## Utilisation

```python
from ruo import Text, View
from component.ui import Button, Card, CardTitle
from component.ui.icons import AcademicCap, Plus

def Home():
    return (
        <View className="flex flex-col gap-3 p-6">
            <Card>
                <CardTitle>ELUI</CardTitle>
                <Button onPress=lambda: print("ok")>
                    <Plus size={16} />
                    <Text>Nouveau</Text>
                </Button>
                <AcademicCap variant="solid" />
            </Card>
        </View>
    )
```

Les icônes acceptent `size`, `variant`, `color`, `strokeWidth`, `className`, les props SVG
(`fill`, `aria-label`...) et les props de motion Ruo, transmises à l'hôte `Image` :

```jsx
<Heart
    initial={{"scale": 0.8, "opacity": 0}}
    animate={{"scale": 1, "opacity": 1}}
    whileHover={{"scale": 1.1}}
    transition={{"duration": 0.2}}
/>
```

Variantes : `outline` partout ; `solid`, `mini` et `micro` utilisent la géométrie native Heroicons
quand elle existe. Sinon `solid` remplit le tracé avec un contour fin (pour ne pas perdre les traits
ouverts) et `mini`/`micro` rendent l'icône en 20/16 px. Aucune variante ne casse le dessin ; une
variante inconnue lève une `ValueError`.

Les utilitaires Tailwind utilisés par les composants sont générés par `utils/tailwind.py` :
ajoutez `tailwindCss()` à la feuille de styles de votre application, comme dans
`examples/showcase` du dépôt Ruo.

## Développement

```bash
uv run pytest packages/elui
uv run ruff check packages/elui
uv run ruff format --check packages/elui
uv run mypy packages/elui
```

Les modèles sont dans `src/elui/templates/*.pyt` (JSX Ruo, copiés en `.py`) et le registre dans
`src/elui/registry.py`. Pour ajouter une icône : complétez `ICON_NODES` dans `icon.pyt`.

## Licence

MIT.
