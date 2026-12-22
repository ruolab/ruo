"""rs-code editor state and its pure transitions.

Every transition returns a new :class:`EditorState`; the mappings it holds are
replaced by fresh copies, never mutated in place, so a ``Store`` sees a new
value and the previous state stays intact.
"""

from __future__ import annotations

import shlex
from dataclasses import dataclass, field, replace

from workspace import FILES, allPaths, languageOf

HISTORY_LIMIT = 100

Line = tuple[str, ...]
Position = tuple[int, int]  # (line, column)
TerminalLine = tuple[str, str]  # (kind, text)
PROMPT = "~/acme-app $"


@dataclass(frozen=True)
class EditorState:
    """Everything the editor window shows."""

    active: str = ""
    openFiles: tuple[str, ...] = ()
    expanded: frozenset[str] = frozenset()
    contents: dict[str, Line] = field(default_factory=dict)
    saved: dict[str, Line] = field(default_factory=dict)
    cursor: Position = (0, 0)
    anchor: Position | None = None
    # (start, end) of the word a double click selected: a drag then extends
    # the selection word by word instead of character by character.
    wordAnchor: tuple[Position, Position] | None = None
    clipboard: str = ""
    # IME text being composed at the caret, not yet in the buffer.
    composing: str = ""
    # Per-file history of (lines, cursor), most recent last.
    undo: dict[str, tuple[tuple[Line, Position], ...]] = field(default_factory=dict)
    redo: dict[str, tuple[tuple[Line, Position], ...]] = field(default_factory=dict)
    # Tabs closed lately, most recent last (Reopen Closed Editor).
    closedFiles: tuple[str, ...] = ()
    terminalOpen: bool = True
    terminal: tuple[TerminalLine, ...] = ()
    history: tuple[str, ...] = ()
    historyIndex: int = -1
    command: str = ""
    paletteOpen: bool = False
    paletteQuery: str = ""
    paletteIndex: int = 0
    theme: str = "dark"
    activity: str = "explorer"
    sidebarOpen: bool = True
    sidebarWidth: int = 260
    panelHeight: int = 190
    drag: tuple[str, float, int] | None = None  # (panel, start page coordinate, start size)
    menu: str | None = None
    search: str = ""

    @property
    def lines(self) -> Line:
        """The active file's lines."""
        return self.contents.get(self.active, ())

    @property
    def language(self) -> str:
        """The active file's language."""
        return languageOf(self.active) if self.active else "plain"

    def dirty(self, path: str) -> bool:
        """Whether *path* has unsaved changes."""
        return self.contents.get(path) != self.saved.get(path)

    def changedFiles(self) -> tuple[str, ...]:
        """Every file with unsaved changes, in workspace order."""
        return tuple(path for path in self.contents if self.dirty(path))

    @property
    def selection(self) -> tuple[Position, Position] | None:
        """The selected range, normalized, or None without a selection."""
        if self.anchor is None or self.anchor == self.cursor:
            return None
        if self.anchor < self.cursor:
            return (self.anchor, self.cursor)
        return (self.cursor, self.anchor)

    @property
    def selectedText(self) -> str:
        """The selected text, newlines included."""
        selection = self.selection
        if selection is None:
            return ""
        (first, start), (last, stop) = selection
        lines = self.lines
        if first == last:
            return lines[first][start:stop]
        middle = lines[first + 1 : last]
        return "\n".join([lines[first][start:], *middle, lines[last][:stop]])


def initialState() -> EditorState:
    """The state rs-code starts in: Acme open on its dashboard."""
    contents = {path: tuple(text.splitlines()) for path, text in FILES.items()}
    return EditorState(
        active="src/app/index.py",
        openFiles=("src/app/index.py", "src/components/Button.py"),
        expanded=frozenset({"src", "src/app", "src/components"}),
        contents=contents,
        saved=dict(contents),
        terminalOpen=True,
        terminal=(
            ("info", "rs-code 1.0.0 - VS Code, rebuilt with Ruo"),
            ("output", "Type 'help' to list the terminal commands."),
        ),
    )


# -- explorer and tabs ------------------------------------------------------


def openFile(state: EditorState, path: str) -> EditorState:
    """Open *path* in a tab (or focus its existing tab)."""
    if path not in state.contents:
        return state
    openFiles = state.openFiles if path in state.openFiles else (*state.openFiles, path)
    return replace(state, active=path, openFiles=openFiles, cursor=(0, 0), anchor=None, menu=None)


def closeFile(state: EditorState, path: str) -> EditorState:
    """Close the tab of *path*, activating a neighbor when it was active."""
    if path not in state.openFiles:
        return state
    closed = (*state.closedFiles, path)[-HISTORY_LIMIT:]
    openFiles = tuple(item for item in state.openFiles if item != path)
    if not openFiles:
        return replace(
            state, openFiles=(), active="", cursor=(0, 0), anchor=None, closedFiles=closed
        )
    if state.active != path:
        return replace(state, openFiles=openFiles, closedFiles=closed)
    index = state.openFiles.index(path)
    active = openFiles[min(index, len(openFiles) - 1)]
    return replace(
        state, openFiles=openFiles, active=active, cursor=(0, 0), anchor=None, closedFiles=closed
    )


def reopenClosedFile(state: EditorState) -> EditorState:
    """Reopen the most recently closed editor (VS Code's Ctrl+Shift+T)."""
    if not state.closedFiles:
        return state
    path = state.closedFiles[-1]
    reopened = openFile(state, path)
    return replace(reopened, closedFiles=state.closedFiles[:-1])


SIDEBAR_MIN, SIDEBAR_MAX = 180, 440
PANEL_MIN, PANEL_MAX = 110, 440


def startDrag(state: EditorState, panel: str, page: float) -> EditorState:
    """Start resizing *panel* ("sidebar" or "panel") at a page coordinate."""
    size = state.sidebarWidth if panel == "sidebar" else state.panelHeight
    return replace(state, drag=(panel, page, size))


def dragTo(state: EditorState, page: float) -> EditorState:
    """Follow the pointer: grow the sidebar rightwards, the panel upwards."""
    if state.drag is None:
        return state
    panel, start, size = state.drag
    delta = page - start
    if panel == "sidebar":
        width = int(max(SIDEBAR_MIN, min(size + delta, SIDEBAR_MAX)))
        return replace(state, sidebarWidth=width) if width != state.sidebarWidth else state
    height = int(max(PANEL_MIN, min(size - delta, PANEL_MAX)))
    return replace(state, panelHeight=height) if height != state.panelHeight else state


def endDrag(state: EditorState) -> EditorState:
    """Stop resizing."""
    return replace(state, drag=None) if state.drag is not None else state


def toggleFolder(state: EditorState, path: str) -> EditorState:
    """Expand or collapse a folder of the explorer."""
    if path in state.expanded:
        return replace(state, expanded=state.expanded - {path})
    return replace(state, expanded=state.expanded | {path})


def setActivity(state: EditorState, activity: str) -> EditorState:
    """Show *activity*; re-selecting the current one collapses the sidebar."""
    if activity == state.activity and activity != "account":
        return replace(state, sidebarOpen=not state.sidebarOpen, menu=None)
    return replace(state, activity=activity, sidebarOpen=True, menu=None)


def showActivity(state: EditorState, activity: str) -> EditorState:
    """Show *activity* and its sidebar, without toggling."""
    return replace(state, activity=activity, sidebarOpen=True, menu=None)


def setSearch(state: EditorState, text: str) -> EditorState:
    """Update the search query of the search view."""
    return replace(state, search=text)


# -- editing ---------------------------------------------------------------


def _clamp(lines: Line, position: Position) -> Position:
    """*position* inside *lines*."""
    if not lines:
        return (0, 0)
    line = max(0, min(position[0], len(lines) - 1))
    return (line, max(0, min(position[1], len(lines[line]))))


def setCursor(
    state: EditorState, line: int, column: int | None = None, extend: bool = False
) -> EditorState:
    """Place the caret, extending the selection with *extend*."""
    if not state.active or not state.lines:
        return state
    column = state.cursor[1] if column is None else column
    position = _clamp(state.lines, (line, column))
    if extend:
        anchor = state.cursor if state.anchor is None else state.anchor
    else:
        anchor = None
    return replace(state, cursor=position, anchor=anchor)


def moveCursor(
    state: EditorState, lineDelta: int = 0, columnDelta: int = 0, extend: bool = False
) -> EditorState:
    """Move the caret one step, crossing line boundaries."""
    if not state.active or not state.lines:
        return state
    if not extend:
        state = replace(state, wordAnchor=None)
    line, column = state.cursor
    if lineDelta:
        line = max(0, min(line + lineDelta, len(state.lines) - 1))
        column = min(column, len(state.lines[line]))
    else:
        column += columnDelta
        if column < 0 and line > 0:
            line, column = line - 1, len(state.lines[line - 1])
        elif column > len(state.lines[line]) and line < len(state.lines) - 1:
            line, column = line + 1, 0
        column = max(0, column)
    return setCursor(state, line, column, extend)


WORD_CHARS = frozenset("abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ0123456789_")


def _wordBounds(line: str, column: int) -> tuple[int, int]:
    """The word (or run of identical non-word characters) around *column*."""
    if not line:
        return (0, 0)
    column = max(0, min(column, len(line) - 1))
    char = line[column]
    isWord = char in WORD_CHARS
    start = column
    while start > 0 and (line[start - 1] in WORD_CHARS) == isWord:
        start -= 1
    end = column + 1
    while end < len(line) and (line[end] in WORD_CHARS) == isWord:
        end += 1
    return (start, end)


def selectWord(state: EditorState, line: int, column: int) -> EditorState:
    """Double click: select the word around the caret."""
    if not state.active or not state.lines:
        return state
    line = max(0, min(line, len(state.lines) - 1))
    start, end = _wordBounds(state.lines[line], column)
    return replace(
        state,
        cursor=(line, end),
        anchor=(line, start),
        wordAnchor=((line, start), (line, end)),
    )


def dragStart(state: EditorState, line: int, column: int) -> EditorState:
    """Pointer down: place the caret and anchor a possible drag."""
    placed = setCursor(state, line, column)
    return replace(placed, anchor=placed.cursor, wordAnchor=None)


def dragExtend(state: EditorState, line: int, column: int, pressed: bool) -> EditorState:
    """Pointer move: extend the selection while the button is held."""
    if not pressed or state.anchor is None:
        return state
    if state.wordAnchor is not None:
        return _extendByWord(state, line, column)
    return setCursor(state, line, column, extend=True)


def _extendByWord(state: EditorState, line: int, column: int) -> EditorState:
    """Extend a double-click selection to whole words."""
    wordStart, wordEnd = state.wordAnchor
    line = max(0, min(line, len(state.lines) - 1))
    start, end = _wordBounds(state.lines[line], column)
    if (line, column) < wordStart:
        return replace(state, anchor=wordEnd, cursor=(line, start))
    return replace(state, anchor=wordStart, cursor=(line, end))


def selectAll(state: EditorState) -> EditorState:
    """Select the whole file."""
    if not state.lines:
        return state
    return replace(
        state,
        anchor=(0, 0),
        cursor=(len(state.lines) - 1, len(state.lines[-1])),
        wordAnchor=None,
    )


def clearSelection(state: EditorState) -> EditorState:
    """Drop the selection, keeping the caret."""
    if state.anchor is None and state.wordAnchor is None:
        return state
    return replace(state, anchor=None, wordAnchor=None)


def _record(state: EditorState) -> EditorState:
    """Snapshot the active file before an edit; a new edit clears its redo."""
    entry = (state.lines, state.cursor)
    stack = (*state.undo.get(state.active, ()), entry)[-HISTORY_LIMIT:]
    return replace(state, undo={**state.undo, state.active: stack}, redo={})


def undo(state: EditorState) -> EditorState:
    """Restore the previous snapshot of the active file."""
    stack = state.undo.get(state.active, ())
    if not stack:
        return state
    lines, cursor = stack[-1]
    redoStack = (*state.redo.get(state.active, ()), (state.lines, state.cursor))[-HISTORY_LIMIT:]
    return replace(
        state,
        contents={**state.contents, state.active: lines},
        cursor=cursor,
        anchor=None,
        undo={**state.undo, state.active: stack[:-1]},
        redo={**state.redo, state.active: redoStack},
    )


def redo(state: EditorState) -> EditorState:
    """Re-apply the last undone edit of the active file."""
    stack = state.redo.get(state.active, ())
    if not stack:
        return state
    lines, cursor = stack[-1]
    undoStack = (*state.undo.get(state.active, ()), (state.lines, state.cursor))[-HISTORY_LIMIT:]
    return replace(
        state,
        contents={**state.contents, state.active: lines},
        cursor=cursor,
        anchor=None,
        undo={**state.undo, state.active: undoStack},
        redo={**state.redo, state.active: stack[:-1]},
    )


def _deleteSelection(state: EditorState) -> EditorState:
    """Remove the selected range and leave the caret at its start."""
    selection = state.selection
    if selection is None:
        return state
    (first, start), (last, stop) = selection
    lines = list(state.lines)
    merged = lines[first][:start] + lines[last][stop:]
    lines[first : last + 1] = [merged]
    return replace(
        state,
        contents={**state.contents, state.active: tuple(lines)},
        cursor=(first, start),
        anchor=None,
        wordAnchor=None,
    )


def insertText(state: EditorState, text: str) -> EditorState:
    """Insert *text* at the caret (replacing the selection), newlines included."""
    if not state.active or not state.lines:
        return state
    state = _record(_deleteSelection(state))
    lines = list(state.lines)
    line, column = state.cursor
    parts = text.split("\n")
    before, after = lines[line][:column], lines[line][column:]
    if len(parts) == 1:
        lines[line] = before + text + after
        cursor = (line, column + len(text))
    else:
        lines[line : line + 1] = [before + parts[0], *parts[1:-1], parts[-1] + after]
        cursor = (line + len(parts) - 1, len(parts[-1]))
    return replace(
        state,
        contents={**state.contents, state.active: tuple(lines)},
        cursor=cursor,
        anchor=None,
    )


def splitLine(state: EditorState) -> EditorState:
    """Enter: break the line at the caret."""
    return insertText(state, "\n")


def deleteBackward(state: EditorState) -> EditorState:
    """Backspace: delete the selection, or the character before the caret."""
    if state.selection is not None:
        return _record(_deleteSelection(state))
    line, column = state.cursor
    if column > 0:
        return _deleteSelection(replace(state, anchor=(line, column - 1)))
    if line > 0:
        joined = replace(state, anchor=(line - 1, len(state.lines[line - 1])))
        return _record(_deleteSelection(joined))
    return state


def deleteForward(state: EditorState) -> EditorState:
    """Delete: remove the selection, or the character after the caret."""
    if state.selection is not None:
        return _record(_deleteSelection(state))
    line, column = state.cursor
    if column < len(state.lines[line]):
        return _deleteSelection(replace(state, anchor=(line, column + 1)))
    if line < len(state.lines) - 1:
        joined = replace(state, anchor=(line + 1, 0))
        return _record(_deleteSelection(joined))
    return state


def copySelection(state: EditorState) -> EditorState:
    """Copy the selection into the editor's clipboard."""
    text = state.selectedText
    return replace(state, clipboard=text) if text else state


def cutSelection(state: EditorState) -> EditorState:
    """Copy the selection, then delete it."""
    if state.selection is None:
        return state
    return _record(_deleteSelection(replace(state, clipboard=state.selectedText)))


def pasteClipboard(state: EditorState) -> EditorState:
    """Insert the internal clipboard at the caret."""
    return insertText(state, state.clipboard) if state.clipboard else state


def compositionStart(state: EditorState) -> EditorState:
    """IME: a composition begins, nothing is in the buffer yet."""
    return replace(state, composing="")


def compositionUpdate(state: EditorState, text: str) -> EditorState:
    """IME: show the text being composed at the caret."""
    return replace(state, composing=text)


def compositionEnd(state: EditorState, text: str) -> EditorState:
    """IME: commit the composed text (an empty one cancels)."""
    cleared = replace(state, composing="")
    return insertText(cleared, text) if text else cleared


def copyEvent(state: EditorState, data: str) -> EditorState:
    """Copy event: the system clipboard text wins over the selection."""
    text = data or state.selectedText
    return replace(state, clipboard=text) if text else state


def cutEvent(state: EditorState, data: str) -> EditorState:
    """Cut event: copy, then delete the selection."""
    copied = copyEvent(state, data)
    if copied.selection is None:
        return copied
    return _record(_deleteSelection(copied))


def pasteEvent(state: EditorState, data: str) -> EditorState:
    """Paste event: insert the system clipboard, else the internal one."""
    text = data or state.clipboard
    return insertText(state, text) if text else state


def saveActive(state: EditorState) -> EditorState:
    """Mark the active file as saved."""
    lines = state.contents.get(state.active)
    if lines is None:
        return state
    return replace(state, saved={**state.saved, state.active: lines})


# -- terminal --------------------------------------------------------------


def toggleTerminal(state: EditorState) -> EditorState:
    """Show or hide the bottom panel."""
    return replace(state, terminalOpen=not state.terminalOpen, menu=None)


def setCommand(state: EditorState, text: str) -> EditorState:
    """Update the terminal input."""
    return replace(state, command=text)


def historyStep(state: EditorState, direction: str) -> EditorState:
    """Recall a previous command (ArrowUp) or go back (ArrowDown)."""
    if not state.history:
        return state
    last = len(state.history) - 1
    index = state.historyIndex
    if direction == "up":
        index = last if index < 0 else max(index - 1, 0)
    else:
        index = -1 if index < 0 or index >= last else index + 1
    return replace(state, historyIndex=index, command="" if index < 0 else state.history[index])


def runTerminal(state: EditorState) -> EditorState:
    """Run the typed command and print its output."""
    command = state.command.strip()
    lines = list(state.terminal)
    lines.append(("prompt", f"{PROMPT} {command}"))
    history = state.history
    if command:
        history = (*history, command)
        lines.extend(shellOutput(state, command))
    nextState = replace(state, terminal=tuple(lines), history=history, historyIndex=-1, command="")
    return shellEffect(nextState, command)


def clearTerminal(state: EditorState) -> EditorState:
    """Empty the terminal."""
    return replace(state, terminal=())


def notify(state: EditorState, text: str) -> EditorState:
    """Print a message in the terminal and reveal it."""
    return replace(
        state,
        terminalOpen=True,
        terminal=(*state.terminal, ("info", text)),
    )


def shellOutput(state: EditorState, command: str) -> list[TerminalLine]:
    """The printed lines of *command* (effects are applied by shellEffect)."""
    try:
        parts = shlex.split(command)
    except ValueError:
        return [("error", f"zsh: parse error in: {command}")]
    if not parts:
        return []
    name, args = parts[0], parts[1:]
    if name == "help":
        return [
            ("output", "Available commands:"),
            ("muted", "  help              this list"),
            ("muted", "  ls [dir]          list the workspace"),
            ("muted", "  cat <file>        print a file"),
            ("muted", "  open <file>       open a file in the editor"),
            ("muted", "  git status        working tree status"),
            ("muted", "  theme [dark|light]  read or change the theme"),
            ("muted", "  ruo start         run the dev server"),
            ("muted", "  python app.py     run the app module"),
            ("muted", "  clear             empty the terminal"),
        ]
    if name == "ls":
        prefix = args[0].rstrip("/") + "/" if args else ""
        entries = [
            path[len(prefix) :].split("/")[0]
            for path in allPaths()
            if path.startswith(prefix) and path != prefix
        ]
        seen = sorted(set(entries))
        if not seen:
            return [("error", f"ls: {args[0]}: no such directory")]
        return [("info", "  ".join(seen))]
    if name == "cat":
        if not args:
            return [("error", "cat: missing file operand")]
        path = args[0]
        lines = state.contents.get(path)
        if lines is None:
            return [("error", f"cat: {path}: no such file")]
        return [("output", line) for line in lines]
    if name == "open":
        if not args:
            return [("error", "open: missing file operand")]
        if args[0] in state.contents:
            return [("success", f"Opened {args[0]}")]
        return [("error", f"open: {args[0]}: no such file")]
    if name == "pwd":
        return [("output", "/home/dev/acme-app")]
    if name == "whoami":
        return [("output", "dev")]
    if name == "echo":
        return [("output", " ".join(args))]
    if name == "git":
        return _gitStatus(state) if args[:1] == ["status"] else [("error", "git: unknown command")]
    if name == "ruo":
        return [
            ("success", "[ruo] dev server on http://localhost:8000"),
            ("muted", "[ruo] watching src/ for changes - press r to reload"),
        ]
    if name == "python":
        return [
            ("error", "Traceback (most recent call last):"),
            ("error", '  File "app.py", line 3, in <module>'),
            ("error", "    from components.NavBar import NavBar"),
            ("error", "ModuleNotFoundError: No module named 'components.NavBar'"),
        ]
    if name == "theme":
        if args[:1] and args[0] in ("dark", "light"):
            return [("success", f"Theme set to {args[0]}.")]
        return [("output", f"Current theme: {state.theme}")]
    if name == "clear":
        return []
    return [("error", f"zsh: command not found: {name}")]


def shellEffect(state: EditorState, command: str) -> EditorState:
    """Apply the editor effects of a terminal command (open, theme, clear)."""
    parts = command.split()
    if not parts:
        return state
    if parts[0] == "clear":
        return clearTerminal(state)
    if parts[0] == "open" and len(parts) > 1 and parts[1] in state.contents:
        return openFile(state, parts[1])
    if parts[0] == "theme" and len(parts) > 1 and parts[1] in ("dark", "light"):
        return replace(state, theme=parts[1])
    return state


def _gitStatus(state: EditorState) -> list[TerminalLine]:
    lines: list[TerminalLine] = [("output", "On branch main"), ("output", "")]
    changed = state.changedFiles()
    if changed:
        lines.append(("output", "Changes not staged for commit:"))
        lines.append(("muted", '  (use "git add <file>..." to update what will be committed)'))
        lines.extend(("error", f"        modified:   {path}") for path in changed)
    else:
        lines.append(("success", "nothing to commit, working tree clean"))
    return lines


# -- command palette -------------------------------------------------------


@dataclass(frozen=True)
class Command:
    """One entry of the palette: a label and the action it runs."""

    action: str
    label: str
    hint: str = ""


def commands(state: EditorState) -> tuple[Command, ...]:
    """Every palette entry: editor commands first, then files."""
    fixed = (
        Command("toggleTerminal", "View: Toggle Terminal"),
        Command("toggleTheme", f"Preferences: Color Theme ({state.theme})"),
        Command("save", "File: Save"),
        Command("undo", "Edit: Undo"),
        Command("reopen", "File: Reopen Closed Editor"),
        Command("redo", "Edit: Redo"),
        Command("closeEditor", "File: Close Editor"),
        Command("format", "Format Document"),
        Command("clearTerminal", "Terminal: Clear"),
        Command("activity:search", "View: Show Search"),
        Command("activity:source", "View: Show Source Control"),
        Command("activity:extensions", "View: Show Extensions"),
        Command("reload", "Developer: Reload Window"),
    )
    files = tuple(Command(f"open:{path}", path, "file") for path in allPaths())
    return fixed + files


def filteredCommands(state: EditorState) -> tuple[Command, ...]:
    """The palette entries matching the query, in display order."""
    query = state.paletteQuery.strip().casefold()
    if not query:
        return commands(state)
    return tuple(item for item in commands(state) if query in item.label.casefold())


def setPalette(state: EditorState, open: bool) -> EditorState:
    """Open (with a fresh query) or close the palette."""
    return replace(
        state,
        paletteOpen=open,
        paletteQuery="" if open else state.paletteQuery,
        paletteIndex=0,
        menu=None,
    )


def setPaletteQuery(state: EditorState, query: str) -> EditorState:
    """Filter the palette and select its first match."""
    return replace(state, paletteQuery=query, paletteIndex=0)


PALETTE_ROWS = 9


def paletteWindow(state: EditorState) -> tuple[int, tuple[Command, ...]]:
    """The visible slice of the matches and its offset.

    The window centers on the selection, so the arrows keep the selected
    entry on screen without a scroll view.
    """
    matches = filteredCommands(state)
    start = max(0, min(state.paletteIndex - PALETTE_ROWS // 2, len(matches) - PALETTE_ROWS))
    return start, matches[start : start + PALETTE_ROWS]


def movePalette(state: EditorState, delta: int) -> EditorState:
    """Move the palette selection by *delta*, clamped to the matches."""
    matches = filteredCommands(state)
    if not matches:
        return state
    index = max(0, min(state.paletteIndex + delta, len(matches) - 1))
    return replace(state, paletteIndex=index)


def runPalette(state: EditorState, action: str | None = None) -> EditorState:
    """Run *action*, or the selected matching entry when None."""
    if action is None:
        matches = filteredCommands(state)
        if not matches:
            return state
        action = matches[min(state.paletteIndex, len(matches) - 1)].action
    return execute(state, action)


def execute(state: EditorState, action: str) -> EditorState:
    """Run a named action shared by the palette, the menus and the UI."""
    if action.startswith("open:"):
        return openFile(replace(state, paletteOpen=False), action.split(":", 1)[1])
    nextState = replace(state, paletteOpen=False, menu=None)
    if action == "toggleTerminal":
        return toggleTerminal(nextState)
    if action == "toggleTheme":
        return replace(nextState, theme="light" if nextState.theme == "dark" else "dark")
    if action in ("theme:dark", "theme:light"):
        return replace(nextState, theme=action.split(":", 1)[1])
    if action == "save":
        return saveActive(nextState)
    if action == "closeEditor":
        return closeFile(nextState, nextState.active) if nextState.active else nextState
    if action == "undo":
        return undo(nextState)
    if action == "reopen":
        return reopenClosedFile(nextState)
    if action == "redo":
        return redo(nextState)
    if action == "format":
        lines = nextState.contents.get(nextState.active)
        if lines is None:
            return notify(nextState, "There is no open editor to format.")
        trimmed = tuple(line.rstrip() for line in lines)
        removed = sum(len(line) - len(clean) for line, clean in zip(lines, trimmed, strict=True))
        if removed == 0:
            return notify(nextState, "Document already formatted.")
        recorded = _record(nextState)
        return notify(
            replace(recorded, contents={**recorded.contents, recorded.active: trimmed}),
            f"Formatted {nextState.active}: removed {removed} trailing characters.",
        )
    if action == "clearTerminal":
        return clearTerminal(nextState)
    if action == "reload":
        # Like a window reload: the tabs stay, their buffers come back clean.
        fresh = initialState()
        openFiles = tuple(path for path in nextState.openFiles if path in fresh.contents)
        return replace(
            fresh,
            theme=nextState.theme,
            activity=nextState.activity,
            openFiles=openFiles or fresh.openFiles,
            active=nextState.active if nextState.active in fresh.contents else fresh.active,
        )
    if action.startswith("activity:"):
        return showActivity(nextState, action.split(":", 1)[1])
    if action == "debug":
        return notify(nextState, "Debug session started on port 5678.")
    if action == "about":
        return openFile(nextState, "README.md")
    if action == "shortcuts":
        return notify(nextState, "Keyboard: Enter runs, Escape closes, arrows recall.")
    return notify(nextState, f"Action: {action}")


# -- menus -----------------------------------------------------------------

MenuEntry = tuple[str, str, str]  # (label, action, shortcut hint)

MENUS: tuple[tuple[str, tuple[MenuEntry, ...]], ...] = (
    (
        "File",
        (
            ("Open File...", "palette", "Ctrl+O"),
            ("Reopen Closed Editor", "reopen", "Ctrl+Shift+T"),
            ("Save", "save", "Ctrl+S"),
            ("Close Editor", "closeEditor", "Ctrl+W"),
        ),
    ),
    (
        "Edit",
        (
            ("Undo", "undo", "Ctrl+Z"),
            ("Redo", "redo", "Ctrl+Y"),
            ("-", "", ""),
            ("Find", "activity:search", "Ctrl+F"),
            ("Format Document", "format", "Shift+Alt+F"),
        ),
    ),
    (
        "View",
        (
            ("Explorer", "activity:explorer", "Ctrl+Shift+E"),
            ("Search", "activity:search", "Ctrl+Shift+F"),
            ("Source Control", "activity:source", "Ctrl+Shift+G"),
            ("Run", "activity:run", "Ctrl+Shift+D"),
            ("Extensions", "activity:extensions", "Ctrl+Shift+X"),
            ("-", "", ""),
            ("Toggle Terminal", "toggleTerminal", "Ctrl+`"),
            ("Toggle Theme", "toggleTheme", ""),
            ("Command Palette...", "palette", "Ctrl+Shift+P"),
        ),
    ),
    (
        "Go",
        (("Go to File...", "palette", "Ctrl+P"),),
    ),
    (
        "Run",
        (("Start Debugging", "debug", "F5"),),
    ),
    (
        "Terminal",
        (
            ("Clear Terminal", "clearTerminal", "Ctrl+Shift+`"),
            ("Toggle Terminal", "toggleTerminal", "Ctrl+`"),
        ),
    ),
    (
        "Help",
        (
            ("About rs-code", "about", ""),
            ("Keyboard Shortcuts", "shortcuts", "Ctrl+K Ctrl+S"),
        ),
    ),
)


def shortcut(state: EditorState, key: str) -> EditorState | None:
    """The global shortcut of *key* (with modifiers), if any.

    Backends that only report the key name send plain keys, so these
    shortcuts fire where the modifier information exists (the web backend
    today); the menus and buttons do the same actions everywhere.
    """
    normalized = key.replace("meta", "ctrl").lower() if "+" in key else key
    if normalized == "ctrl+s":
        return saveActive(state)
    if normalized == "ctrl+w":
        return closeFile(state, state.active) if state.active else state
    if normalized in ("ctrl+p", "ctrl+shift+p"):
        return setPalette(state, True)
    if normalized in ("ctrl+`", "ctrl+\\"):
        return toggleTerminal(state)
    if normalized in ("ctrl+f", "ctrl+shift+f"):
        return setActivity(state, "search")
    if normalized == "ctrl+z":
        return undo(state)
    if normalized in ("ctrl+y", "ctrl+shift+z"):
        return redo(state)
    if normalized == "ctrl+shift+t":
        return reopenClosedFile(state)
    if key in ("F1", "f1"):
        return setPalette(state, True)
    return None


def setMenu(state: EditorState, menu: str | None) -> EditorState:
    """Open or close a menu of the menu bar."""
    return replace(state, menu=None if state.menu == menu else menu)


def menuAction(state: EditorState, action: str) -> EditorState:
    """Run a menu entry."""
    if action == "palette":
        return setPalette(replace(state, menu=None), True)
    return execute(state, action)
