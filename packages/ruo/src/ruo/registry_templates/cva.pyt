"""Small `class-variance-authority`-style helper for Ruo shadcn components."""

from __future__ import annotations

from collections.abc import Mapping
from typing import Any

from utils.cn import ClassValue, cn

__all__ = ["cva"]


def _enabled(value: Any) -> bool:
    return value is not None and value is not False


def _asList(value: Any) -> list[Any]:
    if value is None or value is False:
        return []
    if isinstance(value, (list, tuple)):
        return list(value)
    return [value]


def cva(
    base: ClassValue = "",
    config: Mapping[str, Any] | None = None,
) -> Any:
    """Build a shadcn-style variant class function."""
    settings = dict(config or {})
    variants: Mapping[str, Mapping[str, ClassValue]] = settings.get("variants", {})
    defaultVariants: Mapping[str, Any] = settings.get("defaultVariants", {})
    compoundVariants: list[Mapping[str, Any]] = settings.get("compoundVariants", [])

    def render(**props: Any) -> str:
        selected: list[Any] = [base]
        extraClass = props.pop("className", props.pop("class", None))
        for name, options in variants.items():
            value = props.pop(name, defaultVariants.get(name))
            if value is None or value is False:
                continue
            valueKey = "true" if value is True else str(value)
            selected.append(options.get(valueKey, options.get(str(value))))
        for rule in compoundVariants:
            rule = dict(rule)
            classValue = rule.pop("className", rule.pop("class", None))
            matches = True
            for key, expected in rule.items():
                actual = props.get(key, defaultVariants.get(key))
                if isinstance(expected, list):
                    matches = matches and actual in expected
                elif isinstance(expected, bool):
                    matches = matches and bool(actual) is expected
                else:
                    matches = matches and actual == expected
            if matches:
                selected.append(classValue)
        selected.append(extraClass)
        selected.extend(_asList(props.pop("class", None)))
        return cn(*selected)

    return render


def _unused(value: ClassValue) -> bool:
    return _enabled(value)
