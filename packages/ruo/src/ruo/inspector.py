"""Developer tools: a Next.js-style error overlay and a Ruo inspector.

Toggle the inspector in a running app with ``F12`` (or ``Ctrl+Shift+I``).
Rendered errors replace the app with the overlay until dismissed.
"""

from __future__ import annotations

import re
from collections.abc import Iterable
from pathlib import Path
from typing import Any

from ruo.element import Element, HostComponent
from ruo.style import Style

__all__ = ["DevTools", "ErrorOverlay", "codeFrame", "errorLocation", "nodeRows"]

View = HostComponent("View")
Text = HostComponent("Text")

_LOCATION = re.compile(r'File "([^"]+)", line (\d+)')

_MONO = "monospace"
_BACKGROUND = "#09090B"
_CARD = "#18181B"
_BORDER = "#27272A"
_RED = "#F87171"
_DIM = "#A1A1AA"


def errorLocation(details: str) -> tuple[str | None, int | None]:
    """File and line of the deepest frame in a traceback string."""
    matches = _LOCATION.findall(details)
    if not matches:
        return None, None
    path, line = matches[-1]
    return path, int(line)


def codeFrame(path: str | None, line: int | None, context: int = 3) -> list[str]:
    """Numbered source lines around *line*, marked with ``>``."""
    if path is None or line is None:
        return []
    try:
        source = Path(path).read_text(encoding="utf-8").splitlines()
    except OSError:
        return []
    start = max(line - context, 1)
    end = min(line + context, len(source))
    width = len(str(end))
    return [
        f"{'>' if number == line else ' '} {number:>{width}} | {source[number - 1]}"
        for number in range(start, end + 1)
    ]


def nodeRows(node: Any, limit: int = 300) -> list[tuple[int, str, str, Any]]:
    """(depth, kind, summary, node) for every host node, in document order."""
    rows: list[tuple[int, str, str, Any]] = []

    def walk(item: Any, depth: int) -> None:
        if len(rows) >= limit:
            return
        style = item.props.get("style")
        className = item.props.get("className")
        summary = str(className or "")
        if isinstance(style, Style) and not summary:
            summary = " ".join(
                part
                for part in (
                    f"w={style.width}" if style.width is not None else "",
                    f"h={style.height}" if style.height is not None else "",
                    f"bg={style.backgroundColor}" if style.backgroundColor else "",
                )
                if part
            )
        rows.append((depth, str(item.kind), summary, item))
        for child in getattr(item, "children", ()) or ():
            if hasattr(child, "kind"):
                walk(child, depth + 1)

    walk(node, 0)
    return rows


def _card(children: list[Element], *, width: str | None = None) -> Element:
    return View(
        style=Style(
            backgroundColor=_CARD,
            borderWidth=1,
            borderColor=_BORDER,
            borderRadius=12,
            padding=20,
            gap=12,
            width=width,
            maxWidth="100%",
            maxHeight="100%",
            overflow="auto",
        ),
        children=children,
    )


def ErrorOverlay(message: str, details: str = "") -> Element:
    """A Next.js-like unhandled-error card over a dimmed app."""
    path, line = errorLocation(details)
    frame = codeFrame(path, line)
    stack = details.splitlines()[-12:]
    location = f"{Path(path).name}:{line}" if path and line else "unknown source"
    return View(
        style=Style(
            position="absolute",
            inset=0,
            backgroundColor="#000000E6",
            display="flex",
            alignItems="center",
            justifyContent="center",
            padding=24,
            zIndex=9999,
        ),
        children=[
            _card(
                [
                    Text(
                        children=["Runtime Error"],
                        style=Style(color=_RED, fontSize=13, fontWeight="600"),
                    ),
                    Text(
                        children=[message],
                        style=Style(color="#FAFAFA", fontSize=20, fontWeight="bold"),
                    ),
                    Text(
                        children=[location],
                        style=Style(color=_DIM, fontSize=12, fontFamily=_MONO),
                    ),
                    View(
                        style=Style(
                            backgroundColor=_BACKGROUND,
                            borderRadius=8,
                            padding=12,
                            gap=2,
                            borderWidth=1,
                            borderColor=_BORDER,
                        ),
                        children=[
                            Text(
                                children=[row],
                                style=Style(
                                    color=_RED if row.startswith(">") else "#D4D4D8",
                                    fontSize=12,
                                    fontFamily=_MONO,
                                    whiteSpace="pre",
                                ),
                            )
                            for row in frame
                        ]
                        or [Text(children=["(source unavailable)"], style=Style(color=_DIM))],
                    ),
                    View(
                        style=Style(gap=2),
                        children=[
                            Text(
                                children=[row],
                                style=Style(color=_DIM, fontSize=11, fontFamily=_MONO),
                            )
                            for row in stack
                        ],
                    ),
                    Text(
                        children=["Press Esc or click anywhere to dismiss"],
                        style=Style(color="#52525B", fontSize=11),
                    ),
                ]
            )
        ],
    )


def DevTools(node: Any, rows: Iterable[tuple[int, str, str, Any]] | None = None) -> Element:
    """A right-side inspector: the node tree with each node's frame and props."""
    entries = list(rows if rows is not None else nodeRows(node))
    return View(
        style=Style(
            position="absolute",
            top=0,
            right=0,
            bottom=0,
            width=360,
            backgroundColor="#09090BEE",
            borderWidth=1,
            borderColor=_BORDER,
            padding=12,
            gap=6,
            overflow="auto",
            zIndex=9998,
        ),
        children=[
            Text(
                children=[f"Ruo inspector - {len(entries)} nodes (F12 to close)"],
                style=Style(color="#FAFAFA", fontSize=12, fontWeight="600"),
            ),
            *[
                View(
                    style=Style(
                        paddingLeft=8 + depth * 12,
                        paddingTop=2,
                        paddingBottom=2,
                        flexDirection="row",
                        gap=8,
                    ),
                    children=[
                        Text(
                            children=[kind],
                            style=Style(
                                color="#7C5CFF" if item.props.get("onPress") else "#FAFAFA",
                                fontSize=11,
                                fontFamily=_MONO,
                            ),
                        ),
                        Text(
                            children=[summary],
                            style=Style(color=_DIM, fontSize=11, fontFamily=_MONO),
                        ),
                    ],
                )
                for depth, kind, summary, item in entries
            ],
        ],
    )
