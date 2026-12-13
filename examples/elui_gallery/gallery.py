"""ELUI gallery: every component with its variants, in one page."""

from __future__ import annotations

import os
from typing import Any

from ruo import Element, Text, View, useState
from ruo.svg import Svg, SvgCircle, SvgPath

from component.ui.alert import Alert, AlertDescription, AlertTitle
from component.ui.alert_dialog import (
    AlertDialog,
    AlertDialogAction,
    AlertDialogCancel,
    AlertDialogDescription,
    AlertDialogFooter,
    AlertDialogHeader,
    AlertDialogTitle,
)
from component.ui.aspect_ratio import AspectRatio
from component.ui.autocomplete import Autocomplete
from component.ui.avatar import Avatar, AvatarFallback
from component.ui.badge import Badge
from component.ui.button import Button
from component.ui.card import Card, CardContent, CardDescription, CardFooter, CardHeader, CardTitle
from component.ui.chart import BarChart, ChartLegend, LineChart
from component.ui.collapsible import Collapsible
from component.ui.command import Command
from component.ui.context_menu import (
    ContextMenu,
    ContextMenuItem,
    ContextMenuLabel,
    ContextMenuSeparator,
)
from component.ui.drawer import Drawer, DrawerDescription, DrawerHeader, DrawerTitle
from component.ui.dropdown_menu import (
    DropdownMenu,
    DropdownMenuItem,
    DropdownMenuLabel,
    DropdownMenuSeparator,
    DropdownMenuShortcut,
)
from component.ui.empty import Empty, EmptyDescription, EmptyTitle
from component.ui.field import Field, FieldDescription, FieldLabel
from component.ui.frame import Frame, FrameHeader, FramePanel, FrameTitle
from component.ui.group import Group, GroupItem, GroupSeparator, GroupText
from component.ui.hover_card import HoverCard
from component.ui.input import Input
from component.ui.input_group import InputGroup, InputGroupAddon, InputGroupInput
from component.ui.kbd import Kbd, KbdGroup
from component.ui.label import Label
from component.ui.menubar import Menubar, MenubarItem, MenubarMenu, MenubarSeparator
from component.ui.meter import Meter
from component.ui.popover import Popover
from component.ui.progress import Progress
from component.ui.radio_group import RadioGroup
from component.ui.resizable import ResizableHandle, ResizablePanel, ResizablePanelGroup
from component.ui.scroll_area import ScrollArea
from component.ui.segmented_control import SegmentedControl
from component.ui.separator import Separator
from component.ui.skeleton import Skeleton
from component.ui.slider import Slider
from component.ui.switch import Switch
from component.ui.table import Table, TableBody, TableCell, TableHead, TableHeader, TableRow
from component.ui.tabs import Tabs
from component.ui.textarea import Textarea
from component.ui.toggle import Toggle
from component.ui.toggle_group import ToggleGroup
from component.ui.toolbar import Toolbar, ToolbarButton, ToolbarGroup, ToolbarSeparator
from component.ui.tooltip import Tooltip

OPTIONS = [
    {"value": "a", "label": "Option A"},
    {"value": "b", "label": "Option B"},
    {"value": "c", "label": "Option C"},
]

TABS = [
    {"value": "one", "label": "Premier", "content": "Contenu du premier onglet."},
    {"value": "two", "label": "Second", "content": "Contenu du second onglet."},
]

COMMANDS = [
    {"value": "home", "label": "Home", "group": "Navigation"},
    {"value": "search", "label": "Search", "group": "Navigation"},
    {"value": "settings", "label": "Settings", "group": "Actions"},
]

BARS = [
    {"label": "Jan", "value": 12},
    {"label": "Feb", "value": 19},
    {"label": "Mar", "value": 8},
    {"label": "Apr", "value": 23},
]

POINTS = [
    {"value": 3},
    {"value": 9},
    {"value": 5},
    {"value": 14},
    {"value": 11},
]


def Section(title: str, children: Any) -> Element:
    return (
        <View style={{"flexDirection": "column", "gap": 10, "paddingBottom": 28}}>
            <Text style={{"fontSize": 18, "fontWeight": "bold"}}>{title}</Text>
            <View
                style={{
                    "flexDirection": "row",
                    "flexWrap": "wrap",
                    "gap": 12,
                    "alignItems": "center",
                }}
            >
                {children}
            </View>
        </View>
    )


def Stage(children: Any) -> Element:
    """A bounded relative box so absolute overlays stay inside the gallery cell."""
    return (
        <View
            style={{
                "position": "relative",
                "width": 420,
                "height": 320,
                "borderWidth": 1,
                "borderColor": "#E4E4E7",
                "borderRadius": 8,
                "overflow": "hidden",
            }}
        >
            {children}
        </View>
    )


def SampleIcon() -> Element:
    return (
        <Svg
            width={24}
            height={24}
            viewBox="0 0 24 24"
            fill="none"
            stroke="#18181B"
            strokeWidth={1.5}
            strokeLinecap="round"
            strokeLinejoin="round"
        >
            <SvgPath d="M3 10.5 12 3l9 7.5" />
            <SvgPath d="M5 9.5V21h14V9.5" />
            <SvgCircle cx={12} cy={15} r={2} />
        </Svg>
    )


def Gallery() -> Element:
    clicks, setClicks = useState(0)
    inputValue, setInputValue = useState("")
    textValue, setTextValue = useState("")
    radioValue, setRadioValue = useState("a")
    sliderValue, setSliderValue = useState(40)
    switchOn, setSwitchOn = useState(True)
    toggleOn, setToggleOn = useState(True)
    toggleGroupValue, setToggleGroupValue = useState("a")
    segmentValue, setSegmentValue = useState("b")
    tabValue, setTabValue = useState("one")
    collapsibleOpen, setCollapsibleOpen = useState(False)
    commandQuery, setCommandQuery = useState("")
    autocompleteValue, setAutocompleteValue = useState("")
    dark, setDark = useState(os.environ.get("ELUI_THEME", "") == "dark")
    buttons = Section(
        "Button",
        [
            <Button onPress={lambda: setClicks(clicks + 1)}>{f"Default ({clicks})"}</Button>,
            <Button variant="secondary">Secondary</Button>,
            <Button variant="outline">Outline</Button>,
            <Button variant="ghost">Ghost</Button>,
            <Button variant="destructive">Destructive</Button>,
            <Button variant="link">Link</Button>,
            <Button size="sm">Small</Button>,
            <Button size="lg">Large</Button>,
            <Button size="icon">+</Button>,
            <Button disabled>Disabled</Button>,
        ],
    )

    basics = Section(
        "Badge, Kbd, Avatar, Separator, Skeleton",
        [
            <Badge>Default</Badge>,
            <Badge variant="secondary">Secondary</Badge>,
            <Badge variant="outline">Outline</Badge>,
            <Badge variant="destructive">Destructive</Badge>,
            <Kbd>K</Kbd>,
            <Kbd variant="outline">Esc</Kbd>,
            <KbdGroup>
                <Kbd>Ctrl</Kbd>
                <Kbd>S</Kbd>
            </KbdGroup>,
            <Avatar>
                <AvatarFallback>EL</AvatarFallback>
            </Avatar>,
            <Avatar variant="outline" size="lg">
                <AvatarFallback>UI</AvatarFallback>
            </Avatar>,
            <Separator orientation="vertical" className="h-8" />,
            <Skeleton className="h-8 w-32" />,
        ],
    )

    cards = Section(
        "Card",
        [
            <Card className="w-72">
                <CardHeader>
                    <CardTitle>Carte par défaut</CardTitle>
                    <CardDescription>Une surface qui regroupe du contenu.</CardDescription>
                </CardHeader>
                <CardContent>
                    <Text>Contenu de la carte.</Text>
                </CardContent>
                <CardFooter>
                    <Button size="sm">Action</Button>
                </CardFooter>
            </Card>,
            <Card variant="outline" className="w-72">
                <CardHeader>
                    <CardTitle>Outline</CardTitle>
                </CardHeader>
            </Card>,
            <Card variant="elevated" className="w-72">
                <CardHeader>
                    <CardTitle>Elevated</CardTitle>
                </CardHeader>
            </Card>,
        ],
    )

    frames = Section(
        "Frame, Group",
        [
            <Frame className="w-80">
                <FrameHeader>
                    <FrameTitle>Frame</FrameTitle>
                </FrameHeader>
                <FramePanel>
                    <Text>Panneau de contenu.</Text>
                </FramePanel>
            </Frame>,
            <Group>
                <GroupItem>
                    <Text>A</Text>
                </GroupItem>
                <GroupSeparator />
                <GroupText>
                    <Text>B</Text>
                </GroupText>
            </Group>,
        ],
    )

    inputs = Section(
        "Input, Textarea, Label, Field, InputGroup",
        [
            <Input value={inputValue} onChange={setInputValue} placeholder="Input par défaut" className="w-56" />,
            <Input variant="filled" placeholder="Filled" className="w-56" />,
            <Input size="lg" placeholder="Large" className="w-56" />,
            <Textarea value={textValue} onChange={setTextValue} placeholder="Textarea multiligne" className="w-56" />,
            <View style={{"flexDirection": "column", "gap": 6, "width": 240}}>
                <Label>Label</Label>
                <Field variant="card">
                    <FieldLabel>Field</FieldLabel>
                    <FieldDescription>Aide sous le champ.</FieldDescription>
                </Field>
            </View>,
            <InputGroup className="w-64">
                <InputGroupAddon>
                    <Text>#</Text>
                </InputGroupAddon>
                <InputGroupInput placeholder="input-group" />
            </InputGroup>,
        ],
    )

    controls = Section(
        "Radio, Slider, Switch, Segmented, Toggle",
        [
            <RadioGroup items={OPTIONS} value={radioValue} onChange={setRadioValue} />,
            <View style={{"width": 200}}>
                <Slider value={sliderValue} onChange={setSliderValue} />
            </View>,
            <Switch checked={switchOn} onCheckedChange={setSwitchOn} />,
            <Switch checked={False} />,
            <SegmentedControl items={OPTIONS} value={segmentValue} onChange={setSegmentValue} />,
            <SegmentedControl items={OPTIONS} value="a" variant="pills" />,
            <Toggle pressed={toggleOn} onPressedChange={setToggleOn}>Toggle</Toggle>,
            
            <ToggleGroup items={OPTIONS} value={toggleGroupValue} onChange={setToggleGroupValue} />,
        ],
    )

    disclosure = Section(
        "Tabs, Collapsible",
        [
            <View style={{"width": 360}}>
                <Tabs items={TABS} value={tabValue} onChange={setTabValue} />
            </View>,
            <View style={{"width": 240}}>
                <Collapsible trigger={<Text>Ouvrir</Text>} open={collapsibleOpen} onOpenChange={setCollapsibleOpen}>
                    <Text>Contenu repliable.</Text>
                </Collapsible>
            </View>,
        ],
    )

    palettes = Section(
        "Command, Autocomplete",
        [
            <Command items={COMMANDS} query={commandQuery} onQueryChange={setCommandQuery} className="w-72" />,
            <Autocomplete items={OPTIONS} value={autocompleteValue} open={True} onValueChange={setAutocompleteValue} className="w-72" />,
        ],
    )

    feedback = Section(
        "Alert, Progress, Meter, Empty",
        [
            <Alert className="w-72">
                <AlertTitle>Information</AlertTitle>
                <AlertDescription>Message d'alerte.</AlertDescription>
            </Alert>,
            <Alert variant="destructive" className="w-72">
                <AlertTitle>Erreur</AlertTitle>
                <AlertDescription>Message destructive.</AlertDescription>
            </Alert>,
            <View style={{"width": 200, "flexDirection": "column", "gap": 8}}>
                <Progress value={40} />
                <Progress value={70} variant="success" />
                <Progress value={90} variant="warning" />
                <Meter value={55} label="Mémoire" />
            </View>,
            <Empty variant="bordered" className="w-64">
                <EmptyTitle>Vide</EmptyTitle>
                <EmptyDescription>Aucun élément.</EmptyDescription>
            </Empty>,
        ],
    )

    bubbles = Section(
        "Tooltip, Popover, HoverCard",
        [
            <Tooltip open={True} content="Aide" children="Tooltip" />,
            <Popover
                open={True}
                content={<Text>Contenu du popover</Text>}
                children={<Button variant="outline">Popover</Button>}
            />,
            <HoverCard
                open={True}
                content={<Text>Aperçu riche</Text>}
                children={<Button variant="outline">HoverCard</Button>}
            />,
        ],
    )

    menus = Section(
        "DropdownMenu, ContextMenu, Menubar",
        [
            <View style={{"position": "relative", "height": 220, "width": 220}}>
                <DropdownMenu trigger={<Button variant="outline">Dropdown</Button>} open={True}>
                    <DropdownMenuLabel>Actions</DropdownMenuLabel>
                    <DropdownMenuItem>
                        <Text>Editer</Text>
                        <DropdownMenuShortcut>Ctrl+E</DropdownMenuShortcut>
                    </DropdownMenuItem>
                    <DropdownMenuSeparator />
                    <DropdownMenuItem variant="destructive">Supprimer</DropdownMenuItem>
                </DropdownMenu>
            </View>,
            <View style={{"position": "relative", "height": 220, "width": 220}}>
                <ContextMenu trigger={<Text>Clic droit</Text>} open={True} x={12} y={30}>
                    <ContextMenuLabel>Menu</ContextMenuLabel>
                    <ContextMenuItem>Copier</ContextMenuItem>
                    <ContextMenuSeparator />
                    <ContextMenuItem variant="destructive">Supprimer</ContextMenuItem>
                </ContextMenu>
            </View>,
            <View style={{"position": "relative", "height": 220, "width": 240}}>
                <Menubar>
                    <MenubarMenu trigger="Fichier" open={True}>
                        <MenubarItem>Nouveau</MenubarItem>
                        <MenubarSeparator />
                        <MenubarItem variant="destructive">Fermer</MenubarItem>
                    </MenubarMenu>
                </Menubar>
            </View>,
        ],
    )

    overlays = Section(
        "Drawer, AlertDialog",
        [
            <Stage>
                <Drawer open={True} variant="inset">
                    <DrawerHeader>
                        <DrawerTitle>Drawer</DrawerTitle>
                        <DrawerDescription>Panneau bas.</DrawerDescription>
                    </DrawerHeader>
                </Drawer>
            </Stage>,
            <Stage>
                <AlertDialog open={True} variant="destructive">
                    <AlertDialogHeader>
                        <AlertDialogTitle>Supprimer ?</AlertDialogTitle>
                        <AlertDialogDescription>Action irréversible.</AlertDialogDescription>
                    </AlertDialogHeader>
                    <AlertDialogFooter>
                        <AlertDialogCancel />
                        <AlertDialogAction />
                    </AlertDialogFooter>
                </AlertDialog>
            </Stage>,
        ],
    )

    data = Section(
        "Table",
        [
            <Table className="w-96">
                <TableHeader>
                    <TableRow>
                        <TableHead>Nom</TableHead>
                        <TableHead>Statut</TableHead>
                    </TableRow>
                </TableHeader>
                <TableBody>
                    <TableRow>
                        <TableCell>Ruo</TableCell>
                        <TableCell variant="muted">Actif</TableCell>
                    </TableRow>
                    <TableRow variant="muted">
                        <TableCell>ELUI</TableCell>
                        <TableCell variant="muted">Actif</TableCell>
                    </TableRow>
                </TableBody>
            </Table>,
        ],
    )

    charts = Section(
        "Chart",
        [
            <BarChart data={BARS} height={100} className="w-64" />,
            <View style={{"flexDirection": "column", "gap": 8}}>
                <LineChart data={POINTS} showGrid={True} showAxis={True} variant="success" />
                <ChartLegend items={["Points"]} />
            </View>,
        ],
    )

    icons = Section(
        "Icons",
        [
            <View style={{"flexDirection": "row", "gap": 8, "alignItems": "center"}}>
                <SampleIcon />
                <Text className="text-[11px]">elui/icon : 2 725 icônes en composants PascalCase.</Text>
            </View>,
        ],
    )

    layout = Section(
        "Resizable, AspectRatio, ScrollArea",
        [
            <ResizablePanelGroup direction="horizontal" className="h-24 w-96">
                <ResizablePanel size={1}>
                    <Text>Gauche</Text>
                </ResizablePanel>
                <ResizableHandle withHandle={True} />
                <ResizablePanel size={2}>
                    <Text>Droite</Text>
                </ResizablePanel>
            </ResizablePanelGroup>,
            <AspectRatio ratio={16 / 9} variant="muted" className="w-48" />,
            <ScrollArea variant="bordered" className="h-24 w-56">
                <Text>Ligne 1</Text>
                <Text>Ligne 2</Text>
                <Text>Ligne 3</Text>
                <Text>Ligne 4</Text>
            </ScrollArea>,
        ],
    )

    themeToggle = Toggle(
        pressed=dark,
        onPressedChange=setDark,
        children="Thème sombre",
    )
    return (
        <View
            key={dark and "dark" or "light"}
            className={dark and "dark" or ""}
            style={{
                "flex": 1,
                "backgroundColor": dark and "#09090B" or "#FFFFFF",
                "color": dark and "#FAFAFA" or "#18181B",
            }}
        >
        <ScrollArea orientation="vertical" className="h-full">
            <View style={{"flexDirection": "column", "padding": 24}}>
                <Text style={{"fontSize": 28, "fontWeight": "bold"}}>ELUI Gallery</Text>
                <Text style={{"color": "#71717A", "paddingBottom": 24}}>
                    Tous les composants du registre et leurs variantes.
                </Text>
                {buttons}
                {basics}
                {cards}
                {frames}
                {inputs}
                {controls}
                {disclosure}
                {palettes}
                {feedback}
                {bubbles}
                {menus}
                {overlays}
                {data}
                {charts}
                {icons}
                {layout}
                {themeToggle}
            </View>
        </ScrollArea>
        </View>
    )
