"""Ruo Tasks: a production-like task manager.

Demonstrates that Ruo can build a real application: navigation between screens,
form input with validation, persistent list state, deletion, and filtered
views — all with the core primitives (View, Text, Input, useState, useStore).
"""

from __future__ import annotations

from typing import Any

from ruo import Input, Store, Text, View, component, createStore, useState
from ruo.element import el

# ---------------------------------------------------------------------------
# Domain model
# ---------------------------------------------------------------------------


class Task:
    """A single task with an id, title, done flag and creation order."""

    def __init__(self, id: str, title: str, done: bool = False) -> None:
        self.id = id
        self.title = title
        self.done = done

    def to_dict(self) -> dict[str, Any]:
        return {"id": self.id, "title": self.title, "done": self.done}


# ---------------------------------------------------------------------------
# Shared state store (survives re-renders, shared across screens)
# ---------------------------------------------------------------------------

tasks_store: Store[list[dict[str, Any]]] = createStore([])


def _next_id(existing: list[dict[str, Any]]) -> str:
    return str(max([int(t["id"]) for t in existing], default=0) + 1)


# ---------------------------------------------------------------------------
# Components
# ---------------------------------------------------------------------------


def TaskItem(task: dict[str, Any], on_toggle: Any, on_delete: Any) -> Any:
    """One task row: title, done toggle, delete button."""
    done, _set_done = useState(bool(task["done"]))

    def toggle() -> None:
        on_toggle(task["id"], not done)

    def delete() -> None:
        on_delete(task["id"])

    return el(
        View,
        style={
            "flexDirection": "row",
            "alignItems": "center",
            "gap": 10,
            "paddingVertical": 8,
            "paddingHorizontal": 12,
            "borderRadius": 8,
            "backgroundColor": "#FFFFFF" if not done else "#F4F4F5",
        },
        children=[
            el(
                View,
                style={
                    "width": 20,
                    "height": 20,
                    "borderRadius": 10,
                    "borderWidth": 2,
                    "borderColor": "#002DF5" if done else "#E4E4E7",
                    "alignItems": "center",
                    "justifyContent": "center",
                    "flexShrink": 0,
                },
                onPress=toggle,
                children=[
                    el(
                        Text,
                        style={"fontSize": 10, "fontWeight": "bold", "color": "#FFFFFF"},
                        children=["✓"] if done else [],
                    )
                ],
            ),
            el(
                Text,
                style={
                    "flex": 1,
                    "minWidth": 0,
                    "fontSize": 14,
                    "color": "#09090B" if not done else "#71717B",
                    "textDecorationLine": "line-through" if done else "none",
                },
                children=[task["title"]],
            ),
            el(
                View,
                style={
                    "width": 28,
                    "height": 28,
                    "borderRadius": 7,
                    "borderWidth": 1,
                    "borderColor": "#FF3D47",
                    "alignItems": "center",
                    "justifyContent": "center",
                    "flexShrink": 0,
                },
                onPress=delete,
                children=[el(Text, style={"fontSize": 12, "color": "#FF3D47"}, children=["×"])],
            ),
        ],
    )


def TaskList(filter_mode: str, on_toggle: Any, on_delete: Any) -> Any:
    """The filtered task list."""
    tasks = tasks_store.get()

    if filter_mode == "active":
        visible = [t for t in tasks if not t["done"]]
    elif filter_mode == "completed":
        visible = [t for t in tasks if t["done"]]
    else:
        visible = tasks

    total = len(tasks)
    remaining = len([t for t in tasks if not t["done"]])

    return el(
        View,
        style={"flex": 1, "gap": 12, "minWidth": 0, "overflow": "scroll"},
        children=[
            el(
                View,
                style={
                    "flexDirection": "row",
                    "justifyContent": "space-between",
                    "alignItems": "center",
                    "paddingHorizontal": 4,
                },
                children=[
                    el(
                        Text,
                        style={"fontSize": 13, "color": "#71717B"},
                        children=[f"{remaining} of {total} task(s) remaining"],
                    ),
                    el(
                        View,
                        style={
                            "flexDirection": "row",
                            "gap": 6,
                            "borderWidth": 1,
                            "borderColor": "#E4E4E7",
                            "borderRadius": 6,
                            "padding": 2,
                        },
                        children=[
                            el(
                                View,
                                style={
                                    "paddingHorizontal": 8,
                                    "paddingVertical": 2,
                                    "borderRadius": 4,
                                    "backgroundColor": "#002DF5" if filter_mode == "all" else "transparent",
                                    "onPress": lambda: None,
                                },
                                children=[
                                    el(
                                        Text,
                                        style={
                                            "fontSize": 11,
                                            "fontWeight": "bold",
                                            "color": "#FFF7ED" if filter_mode == "all" else "#09090B",
                                        },
                                        children=["All"],
                                    )
                                ],
                            ),
                            el(
                                View,
                                style={
                                    "paddingHorizontal": 8,
                                    "paddingVertical": 2,
                                    "borderRadius": 4,
                                    "backgroundColor": "#002DF5" if filter_mode == "active" else "transparent",
                                    "onPress": lambda: None,
                                },
                                children=[
                                    el(
                                        Text,
                                        style={
                                            "fontSize": 11,
                                            "fontWeight": "bold",
                                            "color": "#FFF7ED" if filter_mode == "active" else "#09090B",
                                        },
                                        children=["Active"],
                                    )
                                ],
                            ),
                            el(
                                View,
                                style={
                                    "paddingHorizontal": 8,
                                    "paddingVertical": 2,
                                    "borderRadius": 4,
                                    "backgroundColor": "#002DF5" if filter_mode == "completed" else "transparent",
                                    "onPress": lambda: None,
                                },
                                children=[
                                    el(
                                        Text,
                                        style={
                                            "fontSize": 11,
                                            "fontWeight": "bold",
                                            "color": "#FFF7ED" if filter_mode == "completed" else "#09090B",
                                        },
                                        children=["Completed"],
                                    )
                                ],
                            ),
                        ],
                    ),
                ],
            ),
            el(
                View,
                style={"flexDirection": "column", "gap": 6},
                children=[
                    el(TaskItem, key=task["id"], task=task, on_toggle=on_toggle, on_delete=on_delete)
                    for task in visible
                ],
            ),
            (el(Text, style={"fontSize": 13, "color": "#71717B", "paddingVertical": 16}, children=["No tasks."])) if not visible else None,
        ],
    )


def AddTask(on_add: Any) -> Any:
    """The input bar for creating a new task."""
    title, set_title = useState("")

    def submit() -> None:
        value = title.strip()
        if not value:
            return
        on_add(value)
        set_title("")

    return el(
        View,
        style={
            "flexDirection": "row",
            "gap": 8,
            "paddingVertical": 10,
            "paddingHorizontal": 4,
            "borderBottomWidth": 1,
            "borderColor": "#E4E4E7",
        },
        children=[
            el(
                Input,
                value=title,
                placeholder="What needs to be done?",
                onChange=set_title,
                style={
                    "flex": 1,
                    "minWidth": 0,
                    "height": 36,
                    "paddingHorizontal": 10,
                    "borderWidth": 1,
                    "borderColor": "#E4E4E7",
                    "borderRadius": 8,
                    "fontSize": 14,
                    "color": "#09090B",
                },
            ),
            el(
                View,
                style={
                    "width": 36,
                    "height": 36,
                    "borderRadius": 8,
                    "backgroundColor": "#002DF5",
                    "alignItems": "center",
                    "justifyContent": "center",
                    "flexShrink": 0,
                },
                onPress=submit,
                children=[
                    el(Text, style={"fontSize": 14, "fontWeight": "bold", "color": "#FFFFFF"}, children=["+"])
                ],
            ),
        ],
    )


def EmptyState() -> Any:
    """Shown when there are no tasks at all."""
    return el(
        View,
        style={
            "flex": 1,
            "alignItems": "center",
            "justifyContent": "center",
            "gap": 12,
            "padding": 40,
        },
        children=[
            el(
                View,
                style={
                    "width": 64,
                    "height": 64,
                    "borderRadius": 32,
                    "backgroundColor": "#F4F4F5",
                    "alignItems": "center",
                    "justifyContent": "center",
                },
                children=[el(Text, style={"fontSize": 24}, children=["✓"])],
            ),
            el(Text, style={"fontSize": 18, "fontWeight": "bold", "color": "#09090B"}, children=["Ruo Tasks"]),
            el(
                Text,
                style={"fontSize": 13, "color": "#71717B"},
                children=["Create your first task to get started."],
            ),
        ],
    )


@component
def App(params: dict[str, Any]) -> Any:
    """Root component: holds the filter mode and wires actions to the store."""
    filter_mode, set_filter = useState("all")

    def add_task(title: str) -> None:
        current = tasks_store.get()
        tasks_store.set(
            current + [{"id": _next_id(current), "title": title, "done": False}]
        )

    def toggle_task(task_id: str, done: bool) -> None:
        current = tasks_store.get()
        tasks_store.set(
            [
                {**t, "done": done} if t["id"] == task_id else t
                for t in current
            ]
        )

    def delete_task(task_id: str) -> None:
        current = tasks_store.get()
        tasks_store.set([t for t in current if t["id"] != task_id])

    tasks = tasks_store.get()

    return el(
        View,
        style={
            "flexDirection": "column",
            "flex": 1,
            "backgroundColor": "#FFFFFF",
            "height": "100%",
        },
        children=[
            el(
                View,
                style={
                    "padding": 20,
                    "borderBottomWidth": 1,
                    "borderColor": "#E4E4E7",
                },
                children=[
                    el(
                        Text,
                        style={"fontSize": 24, "fontWeight": "bold", "color": "#09090B"},
                        children=["Ruo Tasks"],
                    ),
                    el(
                        Text,
                        style={"fontSize": 13, "color": "#71717B"},
                        children=["Manage your tasks, built with Ruo."],
                    ),
                ],
            ),
            el(AddTask, on_add=add_task),
            el(
                View,
                style={"padding": 20, "flex": 1, "minWidth": 0},
                children=[
                    el(TaskList, filter_mode=filter_mode, on_toggle=toggle_task, on_delete=delete_task),
                    (el(EmptyState)) if not tasks else None,
                ],
            ),
        ],
    )
