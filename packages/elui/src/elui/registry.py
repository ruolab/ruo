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
        (_file(f"{name}.pyt", f"component/ui/{name}.py"),),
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
}
