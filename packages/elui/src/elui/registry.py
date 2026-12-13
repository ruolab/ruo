"""ELUI registry: JSX components and icons copied by the Ruo CLI.

Items are namespaced ``elui/<name>`` and resolved by ``ruo add``, ``ruo remove``
and ``ruo update`` through the ``ruo.registries`` entry point declared in
``pyproject.toml``.
"""

from __future__ import annotations

from pathlib import Path

from ruo.registry import RegistryFile, RegistryItem

__all__ = ["REGISTRY", "TEMPLATES"]

TEMPLATES = Path(__file__).parent / "templates"

_ICON_TEMPLATES = TEMPLATES / "icons"

#: One JSX module per icon family (``icons/user.py`` holds ``User``, ``Users``...).
ICON_FILES: tuple[RegistryFile, ...] = tuple(
    RegistryFile(str(path), f"component/ui/icons/{path.stem}.py")
    for path in sorted(_ICON_TEMPLATES.glob("*.pyt"))
)


def _file(source: str, target: str) -> RegistryFile:
    return RegistryFile(str(TEMPLATES / source), target)


def _component(
    name: str,
    description: str,
    exports: tuple[str, ...],
    *,
    registryDependencies: tuple[str, ...] = ("utils", "elui/theme"),
) -> RegistryItem:
    return RegistryItem(
        f"elui/{name}",
        description,
        (_file(f"{name}.pyt", f"component/ui/{name.replace('-', '_')}.py"),),
        registryDependencies=registryDependencies,
        exports=exports,
    )


REGISTRY: dict[str, RegistryItem] = {
    "elui/theme": RegistryItem(
        "elui/theme",
        "ELUI theme tokens (light + dark) and the Tailwind utility subset.",
        (_file("style.css.t", "style.css"),),
        registryDependencies=("tailwind",),
    ),
    "elui/icon": RegistryItem(
        "elui/icon",
        "Icon components grouped by family, with Heroicons variants.",
        ICON_FILES,
        exports=("*",),
        module="icons",
    ),
    "elui/button": _component(
        "button",
        "Button with shadcn variants + sizes.",
        ("Button", "buttonVariants"),
    ),
    "elui/badge": _component(
        "badge",
        "Badge with shadcn variants.",
        ("Badge", "badgeVariants"),
    ),
    "elui/card": _component(
        "card",
        "Card + header + title + description + content + footer + action.",
        (
            "Card",
            "CardHeader",
            "CardTitle",
            "CardDescription",
            "CardContent",
            "CardFooter",
            "CardAction",
        ),
    ),
    "elui/input": _component(
        "input",
        "Input primitive.",
        ("Input",),
    ),
    "elui/label": _component(
        "label",
        "Label primitive.",
        ("Label",),
    ),
    "elui/alert": _component(
        "alert",
        "Alert + title + description.",
        ("Alert", "AlertTitle", "AlertDescription"),
    ),
    "elui/avatar": _component(
        "avatar",
        "Avatar + image + fallback.",
        ("Avatar", "AvatarImage", "AvatarFallback"),
    ),
    "elui/separator": _component(
        "separator",
        "Horizontal or vertical separator.",
        ("Separator",),
    ),
    "elui/skeleton": _component(
        "skeleton",
        "Loading placeholder.",
        ("Skeleton",),
    ),
    "elui/kbd": _component(
        "kbd",
        "Keyboard key + key group.",
        ("Kbd", "KbdGroup"),
    ),
    "elui/spinner": _component(
        "spinner",
        "Loading spinner built on the loader icon.",
        ("Spinner",),
        registryDependencies=("utils", "elui/theme", "elui/icon"),
    ),
    "elui/progress": _component(
        "progress",
        "Progress bar with a 0-100 value.",
        ("Progress",),
    ),
    "elui/empty": _component(
        "empty",
        "Empty state + header + media + title + description + content.",
        (
            "Empty",
            "EmptyHeader",
            "EmptyMedia",
            "EmptyTitle",
            "EmptyDescription",
            "EmptyContent",
        ),
    ),
    "elui/field": _component(
        "field",
        "Form field + label + description + error.",
        ("Field", "FieldLabel", "FieldDescription", "FieldError"),
        registryDependencies=("utils", "elui/theme", "elui/label"),
    ),
    "elui/input-group": _component(
        "input-group",
        "Input grouped with addons and buttons.",
        ("InputGroup", "InputGroupAddon", "InputGroupInput"),
        registryDependencies=("utils", "elui/theme", "elui/input"),
    ),
    "elui/toggle": _component(
        "toggle",
        "Two-state toggle button.",
        ("Toggle",),
    ),
    "elui/toggle-group": _component(
        "toggle-group",
        "Row of toggles sharing a value.",
        ("ToggleGroup",),
        registryDependencies=("utils", "elui/theme", "elui/toggle"),
    ),
    "elui/checkbox": _component(
        "checkbox",
        "Controlled checkbox.",
        ("Checkbox",),
        registryDependencies=("utils", "elui/theme", "elui/icon"),
    ),
    "elui/switch": _component(
        "switch",
        "Controlled switch.",
        ("Switch",),
    ),
    "elui/tabs": _component(
        "tabs",
        "Tabs with an optional controlled value.",
        ("Tabs",),
    ),
    "elui/breadcrumb": _component(
        "breadcrumb",
        "Breadcrumb + list + item + link + page + separator.",
        (
            "Breadcrumb",
            "BreadcrumbList",
            "BreadcrumbItem",
            "BreadcrumbLink",
            "BreadcrumbPage",
            "BreadcrumbSeparator",
        ),
        registryDependencies=("utils", "elui/theme", "elui/icon"),
    ),
    "elui/pagination": _component(
        "pagination",
        "Pagination + links + previous + next + ellipsis.",
        (
            "Pagination",
            "PaginationLink",
            "PaginationPrevious",
            "PaginationNext",
            "PaginationEllipsis",
        ),
        registryDependencies=("utils", "elui/theme", "elui/icon"),
    ),
    "elui/dialog": _component(
        "dialog",
        "Dialog + header + title + description + footer + close.",
        (
            "Dialog",
            "DialogHeader",
            "DialogTitle",
            "DialogDescription",
            "DialogFooter",
            "DialogClose",
        ),
        registryDependencies=("utils", "elui/theme", "elui/button", "elui/icon"),
    ),
    "elui/native-select": _component(
        "native-select",
        "Native-looking select on Ruo's accessible Select.",
        ("NativeSelect",),
    ),
    "elui/button-group": _component(
        "button-group",
        "Group of buttons + text + separator.",
        ("ButtonGroup", "ButtonGroupText", "ButtonGroupSeparator"),
    ),
    "elui/item": _component(
        "item",
        "List item + group + media + content + title + description + actions.",
        (
            "Item",
            "ItemGroup",
            "ItemSeparator",
            "ItemMedia",
            "ItemContent",
            "ItemTitle",
            "ItemDescription",
            "ItemActions",
            "ItemHeader",
            "ItemFooter",
        ),
    ),
    "elui/select": _component(
        "select",
        "Controlled select with a dropdown list.",
        ("Select",),
        registryDependencies=("utils", "elui/theme", "elui/icon"),
    ),
    "elui/table": _component(
        "table",
        "Table + header + body + footer + row + head + cell + caption.",
        (
            "Table",
            "TableHeader",
            "TableBody",
            "TableFooter",
            "TableRow",
            "TableHead",
            "TableCell",
            "TableCaption",
        ),
    ),
    "elui/tooltip": _component(
        "tooltip",
        "Controlled tooltip bubble.",
        ("Tooltip",),
    ),
    "elui/popover": _component(
        "popover",
        "Controlled popover panel.",
        ("Popover",),
    ),
    "elui/toast": _component(
        "toast",
        "Toast + title + description + action.",
        ("Toast", "ToastTitle", "ToastDescription", "ToastAction"),
        registryDependencies=("utils", "elui/theme", "elui/icon"),
    ),
    "elui/accordion": _component(
        "accordion",
        "Controlled accordion with one open item.",
        ("Accordion",),
        registryDependencies=("utils", "elui/theme", "elui/icon"),
    ),
    "elui/calendar": _component(
        "calendar",
        "Controlled month grid with date selection.",
        ("Calendar",),
        registryDependencies=("utils", "elui/theme", "elui/icon"),
    ),
    "elui/radio-group": _component(
        "radio-group",
        "Controlled radio group.",
        ("RadioGroup",),
    ),
    "elui/slider": _component(
        "slider",
        "Pressable segmented slider.",
        ("Slider",),
    ),
    "elui/textarea": _component(
        "textarea",
        "Multiline text field.",
        ("Textarea",),
        registryDependencies=("utils", "elui/theme", "elui/input"),
    ),
    "elui/input-otp": _component(
        "input-otp",
        "One-time-password slots.",
        ("InputOTP",),
        registryDependencies=("utils", "elui/theme", "elui/input"),
    ),
    "elui/combobox": _component(
        "combobox",
        "Searchable select driven by a query prop.",
        ("Combobox",),
        registryDependencies=("utils", "elui/theme", "elui/input", "elui/icon"),
    ),
    "elui/command": _component(
        "command",
        "Command palette with grouped results.",
        ("Command",),
        registryDependencies=("utils", "elui/theme", "elui/input"),
    ),
    "elui/dropdown-menu": _component(
        "dropdown-menu",
        "Dropdown menu + item + label + separator + shortcut.",
        (
            "DropdownMenu",
            "DropdownMenuItem",
            "DropdownMenuLabel",
            "DropdownMenuSeparator",
            "DropdownMenuShortcut",
        ),
    ),
    "elui/sheet": _component(
        "sheet",
        "Edge panel + header + title + description + footer.",
        ("Sheet", "SheetHeader", "SheetTitle", "SheetDescription", "SheetFooter"),
        registryDependencies=("utils", "elui/theme", "elui/button", "elui/icon"),
    ),
    "elui/drawer": _component(
        "drawer",
        "Bottom sheet + header + title + description + footer.",
        ("Drawer", "DrawerHeader", "DrawerTitle", "DrawerDescription", "DrawerFooter"),
    ),
    "elui/alert-dialog": _component(
        "alert-dialog",
        "Alert dialog + header + title + description + footer + action + cancel.",
        (
            "AlertDialog",
            "AlertDialogHeader",
            "AlertDialogTitle",
            "AlertDialogDescription",
            "AlertDialogFooter",
            "AlertDialogAction",
            "AlertDialogCancel",
        ),
        registryDependencies=("utils", "elui/theme", "elui/button"),
    ),
    "elui/sonner": _component(
        "sonner",
        "Controlled toast stack with positions.",
        ("Sonner",),
        registryDependencies=("utils", "elui/theme", "elui/toast"),
    ),
    "elui/collapsible": _component(
        "collapsible",
        "Controlled collapsible panel.",
        ("Collapsible",),
    ),
    "elui/scroll-area": _component(
        "scroll-area",
        "Scroll container + visual scrollbar.",
        ("ScrollArea", "ScrollBar"),
    ),
    "elui/aspect-ratio": _component(
        "aspect-ratio",
        "Container keeping a width / height ratio.",
        ("AspectRatio",),
    ),
    "elui/hover-card": _component(
        "hover-card",
        "Controlled rich preview card.",
        ("HoverCard",),
    ),
    "elui/menubar": _component(
        "menubar",
        "Menubar + menu + item + label + separator + shortcut.",
        (
            "Menubar",
            "MenubarMenu",
            "MenubarItem",
            "MenubarLabel",
            "MenubarSeparator",
            "MenubarShortcut",
        ),
    ),
    "elui/navigation-menu": _component(
        "navigation-menu",
        "Navigation menu + list + item + trigger + content + link.",
        (
            "NavigationMenu",
            "NavigationMenuList",
            "NavigationMenuItem",
            "NavigationMenuTrigger",
            "NavigationMenuContent",
            "NavigationMenuLink",
        ),
        registryDependencies=("utils", "elui/theme", "elui/icon"),
    ),
    "elui/context-menu": _component(
        "context-menu",
        "Context menu + item + label + separator + shortcut.",
        (
            "ContextMenu",
            "ContextMenuItem",
            "ContextMenuLabel",
            "ContextMenuSeparator",
            "ContextMenuShortcut",
        ),
    ),
    "elui/toolbar": _component(
        "toolbar",
        "Toolbar + group + button + toggle group + separator + link.",
        (
            "Toolbar",
            "ToolbarGroup",
            "ToolbarButton",
            "ToolbarToggleGroup",
            "ToolbarSeparator",
            "ToolbarLink",
        ),
    ),
    "elui/resizable": _component(
        "resizable",
        "Resizable panel group + panel + handle.",
        ("ResizablePanelGroup", "ResizablePanel", "ResizableHandle"),
    ),
    "elui/sidebar": _component(
        "sidebar",
        "Sidebar + header + content + footer + group + item.",
        (
            "Sidebar",
            "SidebarHeader",
            "SidebarContent",
            "SidebarFooter",
            "SidebarGroup",
            "SidebarGroupLabel",
            "SidebarItem",
        ),
        registryDependencies=("utils", "elui/theme", "elui/icon"),
    ),
    "elui/chart": _component(
        "chart",
        "Chart container + bar chart + line chart + legend.",
        ("ChartContainer", "BarChart", "LineChart", "ChartLegend"),
    ),
    "elui/carousel": _component(
        "carousel",
        "Controlled carousel with controls and dots.",
        ("Carousel",),
        registryDependencies=("utils", "elui/theme", "elui/button", "elui/icon"),
    ),
    "elui/data-table": _component(
        "data-table",
        "Table with controlled sorting and row presses.",
        ("DataTable",),
        registryDependencies=(
            "utils",
            "elui/theme",
            "elui/table",
            "elui/pagination",
            "elui/icon",
        ),
    ),
    "elui/form": _component(
        "form",
        "Form + field + item + label + control + description + message + submit.",
        (
            "Form",
            "FormField",
            "FormItem",
            "FormLabel",
            "FormControl",
            "FormDescription",
            "FormMessage",
            "FormSubmit",
        ),
        registryDependencies=("utils", "elui/theme", "elui/button"),
    ),
    "elui/date-picker": _component(
        "date-picker",
        "Date field backed by the calendar.",
        ("DatePicker",),
        registryDependencies=(
            "utils",
            "elui/theme",
            "elui/button",
            "elui/calendar",
            "elui/icon",
        ),
    ),
    "elui/number-field": _component(
        "number-field",
        "Numeric input with steppers.",
        ("NumberField",),
        registryDependencies=("utils", "elui/theme", "elui/button", "elui/input", "elui/icon"),
    ),
    "elui/segmented-control": _component(
        "segmented-control",
        "Row of mutually exclusive options.",
        ("SegmentedControl",),
    ),
    "elui/meter": _component(
        "meter",
        "Labeled gauge for a bounded value.",
        ("Meter",),
    ),
    "elui/autocomplete": _component(
        "autocomplete",
        "Free-text input with filtered suggestions.",
        ("Autocomplete",),
        registryDependencies=("utils", "elui/theme", "elui/input"),
    ),
    "elui/checkbox-group": _component(
        "checkbox-group",
        "Group of checkboxes sharing one value list.",
        ("CheckboxGroup",),
        registryDependencies=("utils", "elui/theme", "elui/checkbox"),
    ),
    "elui/composer": _component(
        "composer",
        "Chat composer with attach and send actions.",
        ("Composer",),
        registryDependencies=(
            "utils",
            "elui/theme",
            "elui/textarea",
            "elui/button",
            "elui/icon",
        ),
    ),
    "elui/fieldset": _component(
        "fieldset",
        "Fieldset + legend + description.",
        ("Fieldset", "FieldsetLegend", "FieldsetDescription"),
    ),
    "elui/frame": _component(
        "frame",
        "Frame + header + title + description + panel + footer.",
        (
            "Frame",
            "FrameHeader",
            "FrameTitle",
            "FrameDescription",
            "FramePanel",
            "FrameFooter",
        ),
    ),
    "elui/group": _component(
        "group",
        "Group + item + text + separator.",
        ("Group", "GroupItem", "GroupText", "GroupSeparator"),
    ),
}
