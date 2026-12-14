"""Inline date pickers (a real calendar, not a decorative glyph)."""

from __future__ import annotations

import calendar
import re
from collections.abc import Callable
from datetime import date
from typing import Any

from ruo.element import Element, normalizeChildren
from ruo.popover import Popover
from ruo.runtime import useState

__all__ = ["DateField", "DatePicker", "TimeField", "TimePicker"]

_WEEKDAYS = ("Mo", "Tu", "We", "Th", "Fr", "Sa", "Su")


def _parse(value: str | date | None) -> date:
    if isinstance(value, date):
        return value
    if isinstance(value, str):
        try:
            return date.fromisoformat(value[:10])
        except ValueError:
            pass
    return date.today()


def DatePicker(
    value: str | date | None = None,
    onChange: Callable[[str], None] | None = None,
    **_props: Any,
) -> Element:
    """A month calendar; day buttons report ISO dates through *onChange*."""
    selected = _parse(value)
    (year, month), setMonth = useState((selected.year, selected.month))

    def shift(delta: int) -> None:
        newMonth = month + delta
        newYear = year
        if newMonth < 1:
            newYear, newMonth = newYear - 1, 12
        elif newMonth > 12:
            newYear, newMonth = newYear + 1, 1
        setMonth((newYear, newMonth))

    def header() -> Element:
        return Element(
            "View",
            {
                "style": {
                    "flexDirection": "row",
                    "alignItems": "center",
                    "justifyContent": "space-between",
                }
            },
            (
                Element("Button", {"onPress": lambda: shift(-1)}, ("<",)),
                Element("Text", {}, (f"{calendar.month_name[month]} {year}",)),
                Element("Button", {"onPress": lambda: shift(1)}, (">",)),
            ),
        )

    weekdayRow = Element(
        "View",
        {"style": {"flexDirection": "row"}},
        tuple(
            Element("Text", {"key": name, "style": {"flex": 1, "textAlign": "center"}}, (name,))
            for name in _WEEKDAYS
        ),
    )

    firstWeekday = date(year, month, 1).weekday()
    dayCount = calendar.monthrange(year, month)[1]
    cells: list[Element] = [
        Element("View", {"style": {"flex": 1}}, ()) for _ in range(firstWeekday)
    ]
    for day in range(1, dayCount + 1):
        current = date(year, month, day)
        isSelected = current == selected

        def choose(target: date = current) -> None:
            if callable(onChange):
                onChange(target.isoformat())

        cells.append(
            Element(
                "Button",
                {
                    "key": day,
                    "onPress": choose,
                    "style": {
                        "flex": 1,
                        "padding": 6,
                        "backgroundColor": "#7C5CFF" if isSelected else None,
                        "color": "#FFFFFF" if isSelected else None,
                    },
                },
                (str(day),),
            )
        )
    while len(cells) % 7:
        cells.append(Element("View", {"style": {"flex": 1}}, ()))

    weeks = tuple(
        Element(
            "View",
            {"key": index, "style": {"flexDirection": "row"}},
            tuple(cells[index * 7 : index * 7 + 7]),
        )
        for index in range(len(cells) // 7)
    )
    return Element(
        "View",
        {"style": {"flexDirection": "column", "gap": 4}},
        (header(), weekdayRow, *weeks),
    )


def _parseTime(value: str | None) -> tuple[int, int]:
    if isinstance(value, str):
        match = re.fullmatch(r"\s*(\d{1,2}):(\d{2})\s*", value)
        if match is not None:
            return int(match.group(1)) % 24, int(match.group(2)) % 60
    return 0, 0


def TimePicker(
    value: str | None = None,
    onChange: Callable[[str], None] | None = None,
    **_props: Any,
) -> Element:
    """Hour / minute steppers reporting ``HH:MM`` through *onChange*."""
    (hour, minute), setTime = useState(_parseTime(value))

    def adjust(unit: str, delta: int) -> None:
        newHour, newMinute = hour, minute
        if unit == "h":
            newHour = (newHour + delta) % 24
        else:
            newMinute = (newMinute + delta) % 60
        setTime((newHour, newMinute))
        if callable(onChange):
            onChange(f"{newHour:02d}:{newMinute:02d}")

    def stepper(label: str, unit: str) -> Element:
        return Element(
            "View",
            {"style": {"flexDirection": "row", "alignItems": "center", "gap": 4}},
            (
                Element("Button", {"onPress": lambda: adjust(unit, -1)}, ("-",)),
                Element("Text", {}, (label,)),
                Element("Button", {"onPress": lambda: adjust(unit, 1)}, ("+",)),
            ),
        )

    return Element(
        "View",
        {"style": {"flexDirection": "column", "gap": 4}},
        (
            Element("Text", {}, (f"{hour:02d}:{minute:02d}",)),
            stepper("hour", "h"),
            stepper("minute", "m"),
        ),
    )


def DateField(
    value: str | date | None = None,
    onChange: Callable[[str], None] | None = None,
    **_props: Any,
) -> Element:
    """An input-typed date field that opens the calendar in a popover."""
    selected = _parse(value)
    open, setOpen = useState(False)

    def choose(iso: str) -> None:
        setOpen(False)
        if callable(onChange):
            onChange(iso)

    return Element(
        "View",
        {"style": {"position": "relative"}},
        normalizeChildren(
            (
                Element(
                    "Input",
                    {
                        "type": "date",
                        "value": selected.isoformat(),
                        "onPress": lambda: setOpen(not open),
                    },
                    (),
                ),
                Popover(
                    open=open,
                    onClose=lambda: setOpen(False),
                    y=40,
                    children=[DatePicker(value=selected, onChange=choose)],
                ),
            )
        ),
    )


def TimeField(
    value: str | None = None,
    onChange: Callable[[str], None] | None = None,
    **_props: Any,
) -> Element:
    """An input-typed time field that opens the stepper in a popover."""
    hour, minute = _parseTime(value)
    open, setOpen = useState(False)

    def choose(newValue: str) -> None:
        setOpen(False)
        if callable(onChange):
            onChange(newValue)

    return Element(
        "View",
        {"style": {"position": "relative"}},
        normalizeChildren(
            (
                Element(
                    "Input",
                    {
                        "type": "time",
                        "value": f"{hour:02d}:{minute:02d}",
                        "onPress": lambda: setOpen(not open),
                    },
                    (),
                ),
                Popover(
                    open=open,
                    onClose=lambda: setOpen(False),
                    y=40,
                    children=[TimePicker(value=f"{hour:02d}:{minute:02d}", onChange=choose)],
                ),
            )
        ),
    )
