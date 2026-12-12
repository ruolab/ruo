"""El UI registry: JSX components and icons copied by the Ruo CLI.

Items are namespaced ``elUI/<name>`` and resolved by ``ruo add``, ``ruo remove``
and ``ruo update`` through the ``ruo.registries`` entry point declared in
``pyproject.toml``.
"""

from __future__ import annotations

from pathlib import Path

from ruo.registry import RegistryFile, RegistryItem

__all__ = ["REGISTRY", "TEMPLATES"]

TEMPLATES = Path(__file__).parent / "templates"


def _file(source: str, target: str) -> RegistryFile:
    return RegistryFile(str(TEMPLATES / source), target)


def _component(
    name: str,
    description: str,
    exports: tuple[str, ...],
    *,
    registryDependencies: tuple[str, ...] = ("utils", "elUI/theme"),
) -> RegistryItem:
    return RegistryItem(
        f"elUI/{name}",
        description,
        (_file(f"{name}.pyt", f"component/ui/{name}.py"),),
        registryDependencies=registryDependencies,
        exports=exports,
    )


REGISTRY: dict[str, RegistryItem] = {
    "elUI/theme": RegistryItem(
        "elUI/theme",
        "El UI theme tokens (light + dark) and the Tailwind utility subset.",
        (_file("style.css.t", "style.css"),),
        registryDependencies=("tailwind",),
    ),
    "elUI/icon": RegistryItem(
        "elUI/icon",
        "Icon primitive with 53 lucide/heroicons-style icons.",
        (_file("icon.pyt", "component/ui/icon.py"),),
        exports=("Icon", "iconNames"),
    ),
    "elUI/button": _component(
        "button",
        "Button with shadcn variants + sizes.",
        ("Button", "buttonVariants"),
    ),
    "elUI/badge": _component(
        "badge",
        "Badge with shadcn variants.",
        ("Badge", "badgeVariants"),
    ),
    "elUI/card": _component(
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
    "elUI/input": _component(
        "input",
        "Input primitive.",
        ("Input",),
    ),
    "elUI/label": _component(
        "label",
        "Label primitive.",
        ("Label",),
    ),
    "elUI/alert": _component(
        "alert",
        "Alert + title + description.",
        ("Alert", "AlertTitle", "AlertDescription"),
    ),
    "elUI/avatar": _component(
        "avatar",
        "Avatar + image + fallback.",
        ("Avatar", "AvatarImage", "AvatarFallback"),
    ),
    "elUI/separator": _component(
        "separator",
        "Horizontal or vertical separator.",
        ("Separator",),
    ),
    "elUI/skeleton": _component(
        "skeleton",
        "Loading placeholder.",
        ("Skeleton",),
    ),
}
