"""Pure transitions of the editor state: no rendering needed."""

from __future__ import annotations

from store import (
    PALETTE_ROWS,
    PANEL_MIN,
    SIDEBAR_MAX,
    SIDEBAR_MIN,
    clearSelection,
    closeFile,
    compositionEnd,
    compositionStart,
    compositionUpdate,
    copyEvent,
    copySelection,
    cutEvent,
    cutSelection,
    deleteBackward,
    deleteForward,
    dragExtend,
    dragStart,
    dragTo,
    endDrag,
    execute,
    filteredCommands,
    historyStep,
    initialState,
    insertText,
    menuAction,
    moveCursor,
    movePalette,
    openFile,
    paletteWindow,
    pasteClipboard,
    pasteEvent,
    redo,
    reopenClosedFile,
    runPalette,
    runTerminal,
    saveActive,
    selectAll,
    selectWord,
    setActivity,
    setCommand,
    setCursor,
    setMenu,
    setPalette,
    setPaletteQuery,
    setSearch,
    shortcut,
    splitLine,
    startDrag,
    toggleFolder,
    toggleTerminal,
    undo,
)


def test_initial_state_opens_the_dashboard():
    state = initialState()
    assert state.active == "src/app/index.py"
    assert state.openFiles == ("src/app/index.py", "src/components/Button.py")
    assert state.lines
    assert not state.dirty("src/app/index.py")


def test_open_file_focuses_an_existing_tab():
    state = openFile(initialState(), "README.md")
    assert state.active == "README.md"
    assert state.openFiles[-1] == "README.md"
    again = openFile(state, "README.md")
    assert again.openFiles == state.openFiles
    assert again.active == "README.md"


def test_open_unknown_file_is_ignored():
    state = initialState()
    assert openFile(state, "nope.py") is state


def test_close_file_activates_a_neighbor():
    state = initialState()
    closed = closeFile(state, "src/app/index.py")
    assert "src/app/index.py" not in closed.openFiles
    assert closed.active == "src/components/Button.py"
    empty = closeFile(closeFile(closed, "src/components/Button.py"), "README.md")
    assert empty.openFiles == ()
    assert empty.active == ""


def test_toggle_folder_expands_and_collapses():
    state = toggleFolder(initialState(), "src/hooks")
    assert "src/hooks" in state.expanded
    assert "src/hooks" not in toggleFolder(state, "src/hooks").expanded


def test_typing_inserts_and_marks_the_file_dirty():
    state = setCursor(initialState(), 0, 0)
    state = insertText(state, "# edited")
    assert state.lines[0].startswith("# edited")
    assert state.cursor == (0, len("# edited"))
    assert state.dirty("src/app/index.py")
    state = saveActive(state)
    assert not state.dirty("src/app/index.py")


def test_set_cursor_clamps():
    state = setCursor(initialState(), 10_000, 10_000)
    assert state.cursor == (len(state.lines) - 1, len(state.lines[-1]))
    assert setCursor(initialState(), -3, -3).cursor == (0, 0)


def test_enter_splits_a_line_and_backspace_joins_it():
    state = setCursor(initialState(), 2, 4)
    original = state.lines[2]
    state = splitLine(state)
    assert state.lines[2] == original[:4]
    assert state.lines[3] == original[4:]
    assert state.cursor == (3, 0)
    state = deleteBackward(state)
    assert state.lines[2] == original
    assert state.cursor == (2, 4)


def test_delete_forward_joins_the_next_line():
    state = setCursor(initialState(), 0, len(initialState().lines[0]))
    joined = deleteForward(state)
    assert joined.lines[0] == initialState().lines[0] + initialState().lines[1]
    assert len(joined.lines) == len(initialState().lines) - 1


def test_shift_arrows_extend_the_selection():
    state = setCursor(initialState(), 0, 0)
    state = moveCursor(state, columnDelta=1, extend=True)
    state = moveCursor(state, columnDelta=1, extend=True)
    assert state.selection == ((0, 0), (0, 2))
    assert state.selectedText == initialState().lines[0][:2]
    plain = moveCursor(state, columnDelta=1)
    assert plain.selection is None
    assert clearSelection(state).anchor is None


def test_select_all_copy_cut_and_paste():
    state = selectAll(initialState())
    assert state.selectedText == "\n".join(initialState().lines)
    copied = copySelection(state)
    assert copied.clipboard == state.selectedText
    cut = cutSelection(state)
    assert cut.lines == ("",) and cut.clipboard == state.selectedText
    # Cut everything, paste it back: the file is restored.
    assert pasteClipboard(cut).lines == state.lines
    # A selection is replaced by what is pasted over it.
    replaced = pasteClipboard(setCursor(copied, 0, 0))
    assert replaced.lines[0].startswith(copied.lines[0])


def test_typing_replaces_the_selection():
    state = setCursor(initialState(), 0, 0)
    state = moveCursor(state, columnDelta=6, extend=True)
    replaced = insertText(state, "X")
    assert replaced.lines[0] == "X" + initialState().lines[0][6:]
    assert replaced.selection is None


def test_terminal_runs_commands_and_recalls_history():
    state = runTerminal(setCommand(initialState(), "help"))
    texts = [text for _kind, text in state.terminal]
    assert "Available commands:" in texts
    assert state.command == ""
    assert state.history[-1] == "help"
    recalled = historyStep(state, "up")
    assert recalled.command == "help"
    assert historyStep(recalled, "down").command == ""


def test_terminal_open_command_opens_a_file():
    state = runTerminal(setCommand(initialState(), "open README.md"))
    assert state.active == "README.md"


def test_terminal_cat_prints_a_file():
    state = runTerminal(setCommand(initialState(), "cat ruoconfig.py"))
    texts = [text for _kind, text in state.terminal]
    assert any("backend" in text for text in texts)


def test_terminal_theme_command_switches_theme():
    state = runTerminal(setCommand(initialState(), "theme light"))
    assert state.theme == "light"


def test_terminal_unknown_command_is_an_error():
    state = runTerminal(setCommand(initialState(), "nope"))
    assert state.terminal[-1] == ("error", "zsh: command not found: nope")


def test_palette_filters_and_runs_the_first_match():
    state = setPalette(initialState(), True)
    assert state.paletteOpen
    state = setPaletteQuery(state, "toggle term")
    labels = [command.label for command in filteredCommands(state)]
    assert labels and all("Terminal" in label for label in labels)
    state = runPalette(state)
    assert not state.paletteOpen
    assert not state.terminalOpen


def test_palette_lists_files():
    state = setPaletteQuery(setPalette(initialState(), True), "about.py")
    commands = filteredCommands(state)
    assert commands[0].action == "open:src/app/about.py"


def test_menu_actions_close_the_menu_and_run():
    state = setMenu(initialState(), "View")
    assert state.menu == "View"
    state = menuAction(state, "toggleTheme")
    assert state.menu is None
    assert state.theme == "light"
    assert setMenu(state, "View").menu == "View"
    assert menuAction(setMenu(state, "View"), "palette").paletteOpen


def test_execute_reload_keeps_the_theme():
    state = execute(initialState(), "theme:light")
    reloaded = execute(state, "reload")
    assert reloaded.theme == "light"
    assert reloaded.active == "src/app/index.py"


def test_activity_and_search():
    state = setActivity(initialState(), "search")
    assert state.activity == "search"
    state = setSearch(state, "Dashboard")
    assert state.search == "Dashboard"


def test_toggle_terminal():
    state = toggleTerminal(initialState())
    assert not state.terminalOpen
    assert toggleTerminal(state).terminalOpen


def test_palette_arrows_move_the_selection():
    state = setPalette(initialState(), True)
    assert filteredCommands(state)[1].action == "toggleTheme"
    state = movePalette(state, 1)
    assert state.paletteIndex == 1
    state = runPalette(state)
    assert state.theme == "light"
    assert not state.paletteOpen
    assert movePalette(setPalette(initialState(), True), -5).paletteIndex == 0


def test_palette_query_resets_the_selection():
    state = movePalette(setPalette(initialState(), True), 2)
    assert setPaletteQuery(state, "term").paletteIndex == 0


def test_shortcut_keys():
    state = insertText(setCursor(initialState(), 0, 0), "# edited")
    assert state.dirty("src/app/index.py")
    assert not shortcut(state, "ctrl+s").dirty("src/app/index.py")
    assert shortcut(state, "ctrl+p").paletteOpen
    assert shortcut(state, "ctrl+shift+p").paletteOpen
    assert not shortcut(state, "ctrl+`").terminalOpen
    assert shortcut(state, "F1").paletteOpen
    assert shortcut(state, "x") is None


def test_reselecting_an_activity_collapses_the_sidebar():
    state = setActivity(initialState(), "explorer")
    assert not state.sidebarOpen
    assert setActivity(state, "explorer").sidebarOpen
    other = setActivity(state, "search")
    assert other.activity == "search" and other.sidebarOpen


def test_format_document_trims_trailing_whitespace():
    first = initialState().lines[0]
    state = insertText(setCursor(initialState(), 0, len(first)), "   ")
    assert state.lines[0] == first + "   "
    formatted = execute(state, "format")
    assert formatted.lines[0] == first
    # The formatted file matches what was saved: it is no longer modified.
    assert not formatted.dirty("src/app/index.py")
    assert formatted.terminal[-1][0] == "info"
    assert execute(formatted, "format").terminal[-1][1] == "Document already formatted."


def test_reload_keeps_the_open_tabs():
    state = openFile(initialState(), "README.md")
    state = insertText(setCursor(state, 0, 0), "# changed")
    reloaded = execute(state, "reload")
    assert reloaded.openFiles == state.openFiles
    assert reloaded.active == "README.md"
    assert not reloaded.dirty("README.md")


def test_palette_window_follows_the_selection():
    state = setPalette(initialState(), True)
    for _ in range(15):
        state = movePalette(state, 1)
    start, rows = paletteWindow(state)
    assert len(rows) == PALETTE_ROWS
    # The selected entry stays inside the visible window.
    assert 0 <= state.paletteIndex - start < PALETTE_ROWS


def test_dragging_resizes_and_clamps():
    state = startDrag(initialState(), "sidebar", 100.0)
    assert state.drag == ("sidebar", 100.0, 260)
    assert dragTo(state, 160.0).sidebarWidth == 320
    assert dragTo(state, 0.0).sidebarWidth == SIDEBAR_MIN
    assert dragTo(state, 10_000.0).sidebarWidth == SIDEBAR_MAX
    assert endDrag(dragTo(state, 160.0)).drag is None
    # Dragging the panel handle up grows the panel.
    panel = startDrag(initialState(), "panel", 500.0)
    assert dragTo(panel, 400.0).panelHeight == 290
    assert dragTo(panel, 10_000.0).panelHeight == PANEL_MIN


def test_mouse_drag_selects_across_lines():
    state = dragStart(initialState(), 2, 4)
    assert state.selection is None  # a click: the anchor equals the caret
    state = dragExtend(state, 4, 6, pressed=True)
    assert state.selection == ((2, 4), (4, 6))
    # Without the button held, moving does not extend.
    assert dragExtend(state, 6, 0, pressed=False).selection == ((2, 4), (4, 6))


def test_undo_and_redo_an_edit():
    state = insertText(setCursor(initialState(), 0, 0), "X")
    assert state.lines[0].startswith("X")
    undone = undo(state)
    assert undone.lines == initialState().lines
    redone = redo(undone)
    assert redone.lines == state.lines
    # Undo twice: the second undo has nothing left and is a no-op.
    once = undo(state)
    twice = undo(once)
    assert twice.lines == initialState().lines
    assert undo(twice) == twice


def test_a_new_edit_clears_redo():
    state = insertText(setCursor(initialState(), 0, 0), "X")
    undone = undo(state)
    typed = insertText(undone, "Y")
    assert redo(typed) == typed


def test_undo_is_per_file():
    state = insertText(setCursor(initialState(), 0, 0), "X")
    other = openFile(state, "README.md")
    assert undo(other) is other
    assert undo(openFile(undo(state), "src/app/index.py")).lines == initialState().lines


def test_clipboard_events_prefer_the_system_text():
    state = dragStart(initialState(), 0, 0)
    state = dragExtend(state, 0, 3, pressed=True)
    assert state.selectedText
    # A copy event without system data keeps the selection.
    assert copyEvent(state, "").clipboard == state.selectedText
    # The system clipboard text wins when the backend provides it.
    assert copyEvent(state, "system").clipboard == "system"
    # Paste: system data first, the internal clipboard otherwise.
    external = copyEvent(state, "external")
    assert pasteEvent(setCursor(external, 0, 0), "typed").lines[0].startswith("typed")
    assert pasteEvent(setCursor(external, 0, 0), "").lines[0].startswith("external")
    # Cut deletes the selection and fills the clipboard.
    cut = cutEvent(state, "")
    assert cut.clipboard == state.selectedText
    assert cut.selection is None


def test_double_click_selects_the_word():
    state = initialState()
    line = state.lines[0]  # """The dashboard screen of Acme, a Ruo app."""
    state = selectWord(state, 0, line.index("dashboard") + 2)
    assert state.selection == ((0, line.index("dashboard")), (0, line.index("dashboard") + 9))
    assert state.selectedText == "dashboard"
    # On whitespace, the run of spaces is selected.
    spaces = selectWord(initialState(), 0, line.index("screen") - 1)
    assert spaces.selectedText == " "
    # Out of bounds clamps to the last character.
    last = selectWord(initialState(), 999, 999)
    assert last.cursor[0] == len(initialState().lines) - 1


def test_double_click_drag_extends_by_words():
    line = initialState().lines[0]  # """The dashboard screen of Acme, a Ruo app."""
    state = selectWord(initialState(), 0, line.index("dashboard") + 2)
    assert state.selectedText == "dashboard"
    # Dragging right grows to whole words.
    right = dragExtend(state, 0, line.index("screen") + 2, pressed=True)
    assert right.selectedText == "dashboard screen"
    # Dragging left of the original word extends the other way.
    left = dragExtend(state, 0, line.index("The") + 1, pressed=True)
    assert left.selectedText == "The dashboard"
    # A plain click leaves word mode: the next drag is character based.
    clicked = dragStart(state, 0, line.index("The"))
    assert clicked.wordAnchor is None
    assert dragExtend(clicked, 0, line.index("The") + 2, pressed=True).wordAnchor is None


def test_reopen_restores_the_last_closed_editor():
    state = closeFile(initialState(), "src/components/Button.py")
    assert state.closedFiles == ("src/components/Button.py",)
    reopened = reopenClosedFile(state)
    assert "src/components/Button.py" in reopened.openFiles
    assert reopened.closedFiles == ()
    assert reopenClosedFile(reopened) is reopened
    # The shortcut uses the same path, and Ctrl+Shift+Z redoes.
    assert "src/components/Button.py" in shortcut(state, "ctrl+shift+t").openFiles
    typed = insertText(setCursor(initialState(), 0, 0), "X")
    assert shortcut(undo(typed), "ctrl+shift+z").lines == typed.lines


def test_ime_composition_is_committed_at_the_caret():
    state = setCursor(initialState(), 0, 0)
    state = compositionUpdate(compositionStart(state), "e")
    state = compositionUpdate(state, "é")
    assert state.composing == "é"
    # Nothing reaches the buffer before the composition ends.
    assert state.lines == initialState().lines
    committed = compositionEnd(state, "é")
    assert committed.composing == ""
    assert committed.lines[0] == "é" + initialState().lines[0]
    # A cancelled composition (empty data) changes nothing.
    cancelled = compositionEnd(compositionStart(committed), "")
    assert cancelled.lines == committed.lines
