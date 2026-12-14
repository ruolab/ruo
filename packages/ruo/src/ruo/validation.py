"""Native-style form validation for Ruo inputs."""

from __future__ import annotations

import re

__all__ = ["inputModeFor", "validateValue"]

_EMAIL = re.compile(r"^[^@\s]+@[^@\s]+\.[^@\s]+$")
_URL = re.compile(r"^[a-z][a-z0-9+.-]*://\S+$", re.IGNORECASE)
_TEL = re.compile(r"^[+()\d\s.\-]+$")
_DATE = re.compile(r"^\d{4}-\d{2}-\d{2}$")
_TIME = re.compile(r"^\d{2}:\d{2}(:\d{2})?$")

_INPUT_MODES = {
    "email": "email",
    "number": "numeric",
    "range": "numeric",
    "search": "search",
    "tel": "tel",
    "url": "url",
    "date": "text",
    "time": "text",
    "password": "text",
    "color": "text",
}


def inputModeFor(typeName: str | None) -> str:
    """Suggested input mode / virtual keyboard for an input type."""
    return _INPUT_MODES.get((typeName or "text").strip().lower(), "text")


def validateValue(
    typeName: str | None = "text",
    value: str = "",
    *,
    required: bool = False,
    pattern: str | None = None,
    minimum: str | float | None = None,
    maximum: str | float | None = None,
    step: str | float | None = None,
    minLength: int | None = None,
    maxLength: int | None = None,
) -> bool:
    """Whether *value* satisfies the constraints of an HTML-like input."""
    if required and value == "":
        return False
    if value == "":
        return True
    kind = (typeName or "text").strip().lower()
    if kind == "email" and _EMAIL.match(value) is None:
        return False
    if kind == "url" and _URL.match(value) is None:
        return False
    if kind == "tel" and _TEL.match(value) is None:
        return False
    if kind == "date" and _DATE.match(value) is None:
        return False
    if kind == "time" and _TIME.match(value) is None:
        return False
    if kind in ("number", "range"):
        try:
            number = float(value)
        except ValueError:
            return False
        if minimum is not None and number < float(minimum):
            return False
        if maximum is not None and number > float(maximum):
            return False
        if step not in (None, "any"):
            stepValue = float(step)
            base = float(minimum or 0)
            if stepValue > 0:
                steps = (number - base) / stepValue
                if abs(steps - round(steps)) > 1e-6:
                    return False
    if pattern:
        try:
            if re.fullmatch(pattern, value) is None:
                return False
        except re.error:
            pass
    if minLength is not None and len(value) < int(minLength):
        return False
    return not (maxLength is not None and len(value) > int(maxLength))
