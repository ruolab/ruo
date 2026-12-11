"""Card primitives, shadcn-style."""

from __future__ import annotations

from typing import Any

from ruo import Element, View, component


def _classes(*parts: str) -> str:
    return " ".join(part for part in parts if part)


@component
def Card(children: Any, className: str = "") -> Element:
    return <View className={_classes("card", className)}>{children}</View>


@component
def CardHeader(children: Any, className: str = "") -> Element:
    return <View className={_classes("card-header", className)}>{children}</View>


@component
def CardTitle(children: Any, className: str = "") -> Element:
    return <View className={_classes("card-title", className)}>{children}</View>


@component
def CardDescription(children: Any, className: str = "") -> Element:
    return <View className={_classes("card-description", className)}>{children}</View>


@component
def CardContent(children: Any, className: str = "") -> Element:
    return <View className={_classes("card-content", className)}>{children}</View>


@component
def CardFooter(children: Any, className: str = "") -> Element:
    return <View className={_classes("card-footer", className)}>{children}</View>
