"""Calendar primitive, shadcn-style."""

from __future__ import annotations

import calendar as _calendar
from collections.abc import Callable
from datetime import date, timedelta

from ruo import Element, Text, View
from component.ui.icons import ChevronLeft, ChevronRight
from utils.cn import cn

_WEEKDAYS = ("Mo", "Tu", "We", "Th", "Fr", "Sa", "Su")


def Calendar(
    value: str = "",
    month: str = "",
    onSelect: Callable[[str], None] | None = None,
    onChangeMonth: Callable[[str], None] | None = None,
    className: str = "",
) -> Element:
    """A controlled month grid.

    *value* is an ISO date (``YYYY-MM-DD``), *month* an ISO month (``YYYY-MM``).
    """
    today = date.today()
    selected = date.fromisoformat(value) if value else None
    if month:
        base = date.fromisoformat(f"{month}-01")
    elif selected is not None:
        base = selected.replace(day=1)
    else:
        base = today.replace(day=1)

    def shift(offset: int) -> None:
        if onChangeMonth is None:
            return
        target = (base + timedelta(days=32 * offset)).replace(day=1)
        onChangeMonth(f"{target.year:04d}-{target.month:02d}")

    def select(day: date) -> None:
        if onSelect is not None:
            onSelect(day.isoformat())

    header: list[Element] = []
    for label in _WEEKDAYS:
        header.append(
            <View className="flex h-8 w-8 items-center justify-center">
                <Text className="text-xs text-muted-foreground">{label}</Text>
            </View>
        )

    rows: list[Element] = []
    weeks = _calendar.Calendar(firstweekday=0).monthdatescalendar(base.year, base.month)
    for week in weeks:
        cells: list[Element] = []
        for day in week:
            inMonth = day.month == base.month
            isSelected = selected == day
            isToday = day == today
            cells.append(
                <View
                    key={day.isoformat()}
                    onPress={lambda d=day: select(d)}
                    className={cn(
                        "flex h-8 w-8 items-center justify-center rounded-md",
                        not inMonth and "opacity-40",
                        isToday and "border border-border",
                        isSelected and "bg-primary text-primary-foreground",
                    )}
                >
                    <Text>{day.day}</Text>
                </View>
            )
        rows.append(
            <View key={week[0].isoformat()} className="flex flex-row">
                {cells}
            </View>
        )

    return (
        <View
            className={cn(
                "flex w-fit flex-col gap-1 rounded-md border border-border p-3",
                className,
            )}
        >
            <View className="flex flex-row items-center justify-between pb-2">
                <View onPress={lambda: shift(-1)} className="p-1">
                    <ChevronLeft size={16} />
                </View>
                <Text className="text-sm font-medium">{f"{base.year}-{base.month:02d}"}</Text>
                <View onPress={lambda: shift(1)} className="p-1">
                    <ChevronRight size={16} />
                </View>
            </View>
            <View className="flex flex-row">{header}</View>
            {rows}
        </View>
    )
