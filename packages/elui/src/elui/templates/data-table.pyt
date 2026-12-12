"""Data table, shadcn-style."""

from collections.abc import Callable
from typing import Any

from ruo import Element, Text, View
from component.ui.icons import ChevronDown, ChevronUp
from component.ui.table import Table, TableBody, TableCell, TableHead, TableHeader, TableRow
from utils.cn import cn


def DataTable(
    columns: list[dict[str, Any]] | None = None,
    rows: list[dict[str, Any]] | None = None,
    sortKey: str = "",
    sortDirection: str = "asc",
    onSortChange: Callable[[str], None] | None = None,
    onRowPress: Callable[[dict[str, Any]], None] | None = None,
    emptyText: str = "No data.",
    className: str = "",
) -> Element:
    """A table with controlled sorting and optional row presses."""
    entries = columns or []
    records = list(rows or [])
    if sortKey:
        records.sort(
            key=lambda row: str(row.get(sortKey, "")),
            reverse=sortDirection == "desc",
        )

    headerCells: list[Element] = []
    for column in entries:
        key = str(column.get("key", ""))
        active = key == sortKey
        marker: list[Element] = []
        if active:
            marker.append(ChevronUp(size=12) if sortDirection == "asc" else ChevronDown(size=12))
        headerCells.append(
            <TableHead key={key}>
                <View
                    onPress={lambda k=key: onSortChange(k) if onSortChange is not None else None}
                    className={cn(
                        "flex flex-row items-center gap-1",
                        onSortChange is not None and "cursor-pointer" or "",
                    )}
                >
                    <Text className="text-xs font-medium text-muted-foreground">
                        {str(column.get("title", key))}
                    </Text>
                    {marker}
                </View>
            </TableHead>
        )

    bodyRows: list[Element] = []
    for index, row in enumerate(records):
        cells: list[Element] = []
        for column in entries:
            key = str(column.get("key", ""))
            cells.append(
                <TableCell key={key}>
                    <Text className="text-sm">{str(row.get(key, ""))}</Text>
                </TableCell>
            )
        bodyRows.append(
            <TableRow
                key={index}
                onPress={lambda r=row: onRowPress(r) if onRowPress is not None else None}
            >
                {cells}
            </TableRow>
        )
    if not bodyRows:
        bodyRows.append(
            <TableRow>
                <TableCell>
                    <Text className="text-sm text-muted-foreground">{emptyText}</Text>
                </TableCell>
            </TableRow>
        )

    return (
        <Table className={cn(className)}>
            <TableHeader>
                <TableRow>{headerCells}</TableRow>
            </TableHeader>
            <TableBody>{bodyRows}</TableBody>
        </Table>
    )
